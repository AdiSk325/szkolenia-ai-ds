#!/usr/bin/env python3
"""Tani podgląd animacji: render 480p, czas każdego beatu i kadry do akceptacji.

Renderuje scenę z katalogu animacji (scena.py + scenariusz.md) z sekcjami
(każde self.beat("ID") to sekcja), porównuje rzeczywisty czas beatów z tabelą
scenariusza i wycina kadr z końca każdego beatu. Kadry składa w jedną planszę
(kadry.png), którą trener ogląda zamiast całego filmu.

Bramki (z sprawdz_scenariusz.py):
  - podgląd: status scenariusza co najmniej „zaakceptowany”;
  - --final (1080p30): status co najmniej „podgląd”, czyli trener widział kadry.
  --bez-bramki tylko wtedy, gdy trener wprost prosi o render przed akceptacją.

Użycie:
  python podglad.py moduly/00-x/animacje/koszt-proby                   # 480p15 + kadry
  python podglad.py moduly/00-x/animacje/koszt-proby --tylko 03-pasek  # jeden beat
  python podglad.py moduly/00-x/animacje/koszt-proby --final           # 1080p30
Wynik: <katalog>/media/podglad/ (media/ jest w .gitignore).
Manim: z PATH albo --manim "/ścieżka/do/venv/bin/manim".
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sprawdz_scenariusz import STATUSY, sprawdz  # noqa: E402


def czas_pliku(p: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", str(p)], capture_output=True, text=True)
    return float(out.stdout.strip() or 0)


def kadr(wideo: Path, cel: Path, od_konca: float | None = None, w: float | None = None):
    pozycja = ["-sseof", f"-{od_konca}"] if od_konca is not None else ["-ss", f"{w:.2f}"]
    subprocess.run(["ffmpeg", "-y", "-v", "error", *pozycja, "-i", str(wideo), "-frames:v", "1",
                    "-update", "1", str(cel)], check=True)


def kadr_kluczowy(wideo: Path, dl: float, cel: Path):
    """Najpełniejszy kadr z ostatnich 4 s beatu (beat często kończy się wygaszeniem)."""
    try:
        from PIL import Image, ImageStat
    except ImportError:
        return kadr(wideo, cel, od_konca=0.07)
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        start = max(dl - 4.0, 0)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{start:.2f}", "-i", str(wideo),
                        "-vf", "fps=4", str(Path(tmp) / "k%03d.png")], check=True)
        pliki = sorted(Path(tmp).glob("k*.png"))
        if not pliki:
            return kadr(wideo, cel, od_konca=0.07)
        # treść = odchylenie jasności; przy remisie wygrywa późniejszy kadr
        ocena = [(round(ImageStat.Stat(Image.open(f).convert("L")).stddev[0], 1), i) for i, f in enumerate(pliki)]
        shutil.copy(pliki[max(ocena)[1]], cel)


def plansza(kadry: list[tuple[Path, str]], cel: Path, kolumny: int = 3):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Brak Pillow: plansza pominięta, kadry są osobno.")
        return
    obrazy = [Image.open(p).convert("RGB") for p, _ in kadry]
    w, h = 640, int(640 * obrazy[0].height / obrazy[0].width)
    pas = 44
    kolumny = min(kolumny, len(obrazy))
    wiersze = (len(obrazy) + kolumny - 1) // kolumny
    out = Image.new("RGB", (kolumny * w + (kolumny + 1) * 12, wiersze * (h + pas) + (wiersze + 1) * 12), "#0B1F42")
    font = None
    for nazwa in ("Inter-Regular.otf", "Inter-Regular.ttf", "Inter.ttf", "DejaVuSans.ttf"):
        try:
            font = ImageFont.truetype(nazwa, 22)
            break
        except OSError:
            continue
    if font is None:
        sciezka = subprocess.run(["fc-match", "-f", "%{file}", "Inter"], capture_output=True, text=True).stdout
        font = ImageFont.truetype(sciezka, 22) if sciezka else ImageFont.load_default()
    d = ImageDraw.Draw(out)
    for i, (img, (_, opis)) in enumerate(zip(obrazy, kadry)):
        x = 12 + (i % kolumny) * (w + 12)
        y = 12 + (i // kolumny) * (h + pas + 12)
        out.paste(img.resize((w, h)), (x, y + pas))
        d.text((x + 4, y + 10), opis, fill="#C9D3E6", font=font)
    out.save(cel)


def klasa_sceny(meta: dict, scena: Path) -> str:
    if meta.get("klasa sceny") and meta["klasa sceny"] not in ("NazwaSceny", "…"):
        return meta["klasa sceny"]
    m = re.search(r"^class\s+(\w+)\(", scena.read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit("Nie znalazłem klasy sceny; podaj --klasa albo pole „Klasa sceny” w scenariuszu.")
    return m.group(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("katalog", type=Path, help="katalog animacji ze scena.py i scenariusz.md")
    ap.add_argument("--klasa", help="klasa sceny (domyślnie z pola „Klasa sceny”)")
    ap.add_argument("--tylko", help="ID beatów po przecinku; reszta liczona bez renderu")
    ap.add_argument("--final", action="store_true", help="render 1920×1080, 30 kl./s")
    ap.add_argument("--kadry", type=int, default=1, choices=[1, 2],
                    help="kadry na beat: 1 = kadr kluczowy (najpełniejszy z ostatnich 4 s), 2 = środek i kadr kluczowy")
    ap.add_argument("--bez-bramki", action="store_true", help="pomiń bramkę statusu (tylko na prośbę trenera)")
    ap.add_argument("--manim", default=os.environ.get("MANIM", ""), help="polecenie manim")
    a = ap.parse_args()

    kat = a.katalog.resolve()
    md, scena = kat / "scenariusz.md", kat / "scena.py"
    for p in (md, scena):
        if not p.exists():
            sys.exit(f"Nie ma pliku {p}")
    bledy, uwagi, raport, cel, meta = sprawdz(md, True, scena)
    status = meta.get("status", "").strip().lower()
    potrzebny = "podgląd" if a.final else "zaakceptowany"
    if status in STATUSY and STATUSY.index(status) >= STATUSY.index("zaakceptowany"):
        bledy = [b for b in bledy if not b.startswith("status")]
    if a.final and (status not in STATUSY or STATUSY.index(status) < STATUSY.index("podgląd")):
        bledy.append(f"status „{status}”: render 1080p dopiero, gdy trener obejrzał kadry podglądu (status „podgląd”)")
    for u in uwagi:
        print("UWAGA:", u)
    if bledy and not a.bez_bramki:
        for b in bledy:
            print("BŁĄD:", b)
        sys.exit(f"Bramka przed renderem nie przeszła (potrzebny status co najmniej „{potrzebny}”).")

    klasa = a.klasa or klasa_sceny(meta, scena)
    manim = shlex.split(a.manim) if a.manim else ([shutil.which("manim")] if shutil.which("manim")
                                                  else [sys.executable, "-m", "manim"])
    jakosc = ["-r", "1920,1080", "--fps", "30"] if a.final else ["-ql"]
    folder = "1080p30" if a.final else "480p15"
    env = dict(os.environ)
    if a.tylko:
        env["ANIMACJA_TYLKO"] = a.tylko
    cmd = [*manim, *jakosc, "--save_sections", "--media_dir", "media", "scena.py", klasa]
    print("$", " ".join(cmd), f"(ANIMACJA_TYLKO={a.tylko})" if a.tylko else "")
    wynik = subprocess.run(cmd, cwd=kat, env=env)
    if wynik.returncode:
        sys.exit("Render nie przeszedł; zobacz log Manima wyżej.")

    wideo_kat = kat / "media" / "videos" / "scena" / folder
    sekcje_json = wideo_kat / "sections" / f"{klasa}.json"
    film = wideo_kat / f"{klasa}.mp4"
    wyj = kat / "media" / "podglad"
    wyj.mkdir(parents=True, exist_ok=True)
    plan = {r[0]: r[3] for r in raport}

    sekcje = json.loads(sekcje_json.read_text()) if sekcje_json.exists() else []
    if not sekcje:
        print("Brak sekcji: scena nie wywołuje self.beat(...); zapisuję tylko film.")
    print(f"\n{'beat':28s} {'plan':>6s} {'jest':>6s} {'różnica':>8s}")
    kadry, suma = [], 0.0
    for s in sekcje:
        dl = float(s["duration"])
        suma += dl
        p = plan.get(s["name"])
        roznica = f"{dl - p:+8.1f}" if p is not None else "   poza tabelą"
        print(f"{s['name']:28s} {p if p is not None else 0:6.1f} {dl:6.1f} {roznica}")
        v = wideo_kat / "sections" / s["video"]
        if a.kadry == 2:
            cel_k = wyj / f"{s['name']}-srodek.png"
            kadr(v, cel_k, w=dl / 2)
            kadry.append((cel_k, f"{s['name']} (środek)"))
        cel_k = wyj / f"{s['name']}.png"
        kadr_kluczowy(v, dl, cel_k)
        opis = f"{s['name']}  plan {p:.0f} s · jest {dl:.1f} s" if p is not None else s["name"]
        kadry.append((cel_k, opis))
    if kadry:
        plansza(kadry, wyj / "kadry.png")
    if film.exists():
        docel = wyj / (f"{klasa}-1080p.mp4" if a.final else f"{klasa}-podglad.mp4")
        shutil.copy(film, docel)
        print(f"\nFilm: {docel} ({czas_pliku(docel):.1f} s; scenariusz {sum(plan.values()):.1f} s, cel {cel:g} s)")
    if kadry:
        print(f"Kadry: {wyj / 'kadry.png'} i {len(kadry)} plików PNG w {wyj}")


if __name__ == "__main__":
    main()
