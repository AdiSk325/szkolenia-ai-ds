#!/usr/bin/env python3
"""Kontaktówka i kontrola obrazu talii HTML: patrzy na wyrenderowane slajdy, nie na plan.

1. Renderuje każdy slajd do PNG (render.js, Playwright) i mierzy go.
2. Składa kontaktówkę: wszystkie slajdy w siatce z numerami (kontaktowka.jpg).
3. Pisze raport kontrola-obrazu.md z identyfikatorami kryteriów:
   S2  tekst główny < 40 px, oznaczenia < 24 px, coś wychodzi poza slajd
   S8  słowa na slajdzie głównym (30; ćwiczenie 45)
   W2  nachodzące na siebie teksty
   W4  karty z etykietą albo niebieskie dymki na więcej niż trzech slajdach głównych (wzór generatora)
   A5  różnorodność układów zmierzona na obrazie: odcisk układu (siatka 8×6: tekst, obraz,
       tło-zdjęcie, jasny kadr) dwóch kolejnych slajdów głównych nie może być prawie taki sam,
       a w każdych czterech kolejnych muszą być co najmniej trzy różne układy.
   A5  prawie identyczny obraz dwóch slajdów głównych, także niesąsiednich (np. trzy plakaty
       animacji w tym samym kadrze): miniatura 32×18 w skali szarości, średnia różnica < 5 (v9: plakaty 2,6–4,7; różne slajdy tekstowe od 5,8).
   Etykieta aktu pod miniaturą, gdy sekcja ma data-akt (krytyk wizualny widzi granice aktów, W5).
   Wynik maszynowy: uklady.json (czyta go audyt.py dla A5).

Użycie:
  python kontaktowka.py <prezentacja.html> <katalog_wyjścia> [--zrodlo slajdy/vN/zrodlo]
--zrodlo pozwala odróżnić appendix (sekcja deck.json z opisem zaczynającym się od „Appendix”).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
PODOBNE = 0.80  # próg podobieństwa odcisków, powyżej którego dwa slajdy mają „ten sam układ”


def podobienstwo(a, b):
    """Jaccard na polach siatki z tym samym znakiem + zgodność tła i jasności."""
    if a["tlo"] != b["tlo"] or ("kartka" in a["klasy"]) != ("kartka" in b["klasy"]):
        return 0.0
    pa = {(i, c) for i, c in enumerate(a["siatka"]) if c != "."}
    pb = {(i, c) for i, c in enumerate(b["siatka"]) if c != "."}
    if not pa and not pb:
        return 1.0
    return len(pa & pb) / len(pa | pb)


def grupy(uklady, idx):
    """Prosta klasteryzacja: slajd trafia do pierwszej grupy, do której wzorca jest podobny."""
    wzorce, nr = [], {}
    for i in idx:
        for g, w in enumerate(wzorce):
            if podobienstwo(uklady[i], uklady[w]) >= PODOBNE:
                nr[i] = g
                break
        else:
            wzorce.append(i)
            nr[i] = len(wzorce) - 1
    return nr, len(wzorce)


def akty(html_path):
    """id slajdu -> wartość data-akt z sekcji talii (jeśli jest)."""
    txt = Path(html_path).read_text(encoding="utf-8")
    out = {}
    for tag in re.findall(r"<section\b[^>]*>", txt):
        i = re.search(r'\bid="([^"]+)"', tag)
        a = re.search(r'\bdata-akt="([^"]+)"', tag)
        if i and a:
            out[i.group(1)] = a.group(1)
    return out


def odcisk(png):
    im = Image.open(png).convert("L").resize((32, 18))
    return list(im.tobytes())


def prawie_te_same(pngs, glowne, prog=5.0):
    """Pary slajdów głównych o prawie identycznym obrazie (średnia różnica jasności < prog)."""
    od = {i: odcisk(pngs[i]) for i in glowne}
    pary = []
    for x in range(len(glowne)):
        for y in range(x + 1, len(glowne)):
            a, b = od[glowne[x]], od[glowne[y]]
            if sum(abs(p - q) for p, q in zip(a, b)) / len(a) < prog:
                pary.append((glowne[x], glowne[y]))
    return pary


def appendix_od(zrodlo):
    if not zrodlo:
        return None
    d = json.loads((Path(zrodlo) / "deck.json").read_text(encoding="utf-8"))
    for s in d.get("sections", {}).values():
        if s.get("description", "").lower().startswith("appendix"):
            return s["start"]
    return None


def kontaktowka(out, uklady, grupa, akt=None):
    akt = akt or {}
    pngs = sorted(out.glob("[0-9][0-9]-*.png"))
    cols, tw, th = 4, 480, 270
    rows = (len(pngs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (tw + 16) + 16, rows * (th + 52) + 16), "#111")
    dr = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 18)
    except OSError:
        font = ImageFont.load_default()
    for k, p in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((tw, th))
        x, y = 16 + (k % cols) * (tw + 16), 16 + (k // cols) * (th + 52)
        sheet.paste(im, (x, y))
        u = uklady[k]
        g = grupa.get(k)
        etyk = f"{u['nr']}. {u['id']}  ·  {u['slowa']} sł." + (f"  ·  układ {chr(65 + g)}" if g is not None else "  ·  appendix")
        if akt.get(u["id"]):
            etyk += f"  ·  {akt[u['id']]}"
        dr.text((x, y + th + 8), etyk, fill="#ddd", font=font)
    sheet.save(out / "kontaktowka.jpg", quality=85)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("out")
    ap.add_argument("--zrodlo")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for p in out.glob("[0-9][0-9]-*.png"):
        p.unlink()
    subprocess.run(["node", str(HERE / "render.js"), a.html, str(out)], check=True)
    uklady = json.loads((out / "uklady.json").read_text(encoding="utf-8"))
    app = appendix_od(a.zrodlo)
    glowne = []
    for i, u in enumerate(uklady):
        if app and u["id"] == app:
            break
        glowne.append(i)
    grupa, ile = grupy(uklady, glowne)
    for i, u in enumerate(uklady):
        u["uklad"] = chr(65 + grupa[i]) if i in grupa else None
        u["glowny"] = i in grupa
    (out / "uklady.json").write_text(json.dumps(uklady, ensure_ascii=False, indent=1), encoding="utf-8")
    akt = akty(a.html)
    kontaktowka(out, uklady, grupa, akt)

    uw = []
    for i, u in enumerate(uklady):
        lim = 45 if "ćwiczenie" in u["kadr"] or "cwiczenie" in u["kadr"] else 30
        if u["glowny"] and u["slowa"] > lim:
            uw.append(("S8", "uwaga", u, f"{u['slowa']} słów (do {lim})"))
        if u["fontMin"] and u["fontMin"] < 40:
            uw.append(("S2", "uwaga", u, f"najmniejszy tekst {u['fontMin']:.0f} px (tekst główny ≥ 40; etykiety i podpisy klasami .etykieta/.podpis ≥ 24)"))
        if u["poza"]:
            uw.append(("S2", "blokujące", u, "poza slajdem: " + " | ".join(u["poza"][:3])))
        if u["nachodzi"]:
            uw.append(("W2", "blokujące", u, "teksty nachodzą: " + " | ".join(f"„{x}” × „{y}”" for x, y in u["nachodzi"][:2])))
    z_kartami = [uklady[i] for i in glowne if uklady[i].get("karty", 0) >= 2]
    if len(z_kartami) > 3:
        uw.append(("W4", "ważne", z_kartami[0], f"karty z etykietą na {len(z_kartami)} slajdach głównych ("
                   + ", ".join(u["id"] for u in z_kartami[:6]) + "): wzór generatora; użyj innych wzorców kadrów"))
    z_pig = [uklady[i] for i in glowne if uklady[i].get("pigulki", 0) >= 1]
    if len(z_pig) > 3:
        uw.append(("W4", "uwaga", z_pig[0], f"niebieski dymek na {len(z_pig)} slajdach głównych: znak zużywa się po trzecim razie"))
    for k in range(1, len(glowne)):
        a1, a2 = glowne[k - 1], glowne[k]
        if grupa[a1] == grupa[a2]:
            uw.append(("A5", "ważne", uklady[a2], f"ten sam układ co slajd {uklady[a1]['nr']} ({uklady[a1]['id']})"))
    for k in range(len(glowne) - 3):
        okno = glowne[k:k + 4]
        if len({grupa[i] for i in okno}) < 3:
            uw.append(("A5", "ważne", uklady[okno[0]], f"slajdy {uklady[okno[0]]['nr']}–{uklady[okno[-1]]['nr']}: tylko {len({grupa[i] for i in okno})} różne układy na cztery"))

    pngs = sorted(out.glob("[0-9][0-9]-*.png"))
    if len(pngs) == len(uklady):
        for x, y in prawie_te_same(pngs, glowne):
            if y - x > 1:
                uw.append(("A5", "ważne", uklady[y], f"prawie ten sam obraz co slajd {uklady[x]['nr']} ({uklady[x]['id']}); widz pomyśli, że to powtórka"))
    if glowne and not akt:
        uw.append(("W5", "uwaga", uklady[glowne[0]], "sekcje bez data-akt: kontaktówka nie pokazuje granic aktów (kartka najwyżej raz na akt)"))

    L = ["# Kontrola obrazu talii\n",
         f"Źródło: `{a.html}`. Slajdy główne: {len(glowne)}, różnych układów: {ile}"
         f" ({ile / max(1, len(glowne)):.0%}). Kontaktówka: `kontaktowka.jpg`; pomiary: `uklady.json`.\n",
         "Automat mierzy tylko to, co da się policzyć. Kompozycję, hierarchię i spójność obrazów ocenia `krytyk-wizualny` na kontaktówce.\n",
         "| ID | Ocena | Slajd | Co |", "| --- | --- | --- | --- |"]
    L += [f"| {i} | {o} | {u['nr']}. `{u['id']}` | {c} |" for i, o, u, c in uw] or ["| – | – | – | bez uwag |"]
    L += ["\n## Układy slajdów głównych\n", "| Nr | Slajd | Typ kadru (deklarowany) | Układ (zmierzony) | Słowa |", "| --- | --- | --- | --- | --- |"]
    L += [f"| {u['nr']} | `{u['id']}` | {u['kadr'] or '–'} | {u['uklad']} | {u['slowa']} |" for u in uklady if u["glowny"]]
    (out / "kontrola-obrazu.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    blok = sum(1 for x in uw if x[1] == "blokujące")
    print(f"{len(uklady)} slajdów, {ile} układów na {len(glowne)} głównych; uwag: {len(uw)} (blokujących: {blok})")
    print(f"→ {out}/kontaktowka.jpg, {out}/kontrola-obrazu.md")
    sys.exit(1 if blok else 0)


if __name__ == "__main__":
    main()
