#!/usr/bin/env python3
"""Karta grafik modułu (materialy/grafiki.yaml): kontrola, kontaktówka, pobieranie, podpisy.

Polecenia:
  sprawdz  KARTA                 pola, licencje z listy dozwolonych, punkty, daty, pliki lokalne
  kontakt  KARTA [-o PLIK.html]  strona z miniaturami kandydatów do wyboru przez trenera
  pobierz  KARTA [--szerokosc N] pobiera obrazy o statusie „wybrany” do materialy/grafiki/
  podpisy  KARTA                 podpisy krótkie (slajd) i pełne (appendix „Autorzy grafik”)

Kod wyjścia 1: błędy w karcie albo nieudane pobranie.
Przykład: python grafiki.py sprawdz moduly/00-dlaczego-nie-ai/materialy/grafiki.yaml
"""
from __future__ import annotations

import argparse
import hashlib
import html
import io
import re
import sys
import urllib.request
from datetime import date, datetime
from pathlib import Path

import yaml

LICENCJE = {
    # kod: (nazwa, link, podpis wymagany, zmiany dozwolone)
    "PD": ("domena publiczna", "https://creativecommons.org/publicdomain/mark/1.0/", False, True),
    "CC0": ("CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/", False, True),
    "CC-BY": ("CC BY", "https://creativecommons.org/licenses/by/4.0/", True, True),
    "CC-BY-SA": ("CC BY-SA", "https://creativecommons.org/licenses/by-sa/4.0/", True, True),
    "CC-BY-ND": ("CC BY-ND", "https://creativecommons.org/licenses/by-nd/4.0/", True, False),
    "Pexels": ("licencja Pexels", "https://www.pexels.com/license/", False, True),
    "Unsplash": ("licencja Unsplash", "https://unsplash.com/license", False, True),
    "MIT": ("MIT", "https://opensource.org/license/mit", False, True),
    "ISC": ("ISC", "https://opensource.org/license/isc", False, True),
    # wyjątek D7: obraz z generatora pokazany jako wynik pracy z AI, wygenerowany przez trenera, zawsze podpisany
    "generator-trenera": ("obraz z generatora AI (trener)", "../../../docs/kryteria-jakosci.md#d-dowody-i-źródła", True, True),
}
STATUSY = {"kandydat", "wybrany", "pobrany", "odrzucony"}
OSIE = ["prawdziwosc", "apetyt", "czytelnosc", "tekst_paleta", "nie_banal"]
WYMAGANE = ["id", "status", "tytul", "autor", "zrodlo", "strona", "plik", "licencja", "punkty", "dlaczego", "sprawdzone"]
ZAKAZANE = re.compile(r"\bNC\b|non.?commercial|unsplash\+|personal use|editorial", re.I)


def wczytaj(sciezka: Path) -> dict:
    return yaml.safe_load(sciezka.read_text(encoding="utf-8")) or {}


def kandydaci(karta: dict):
    for kadr in karta.get("kadry") or []:
        for k in kadr.get("kandydaci") or []:
            yield kadr, k


def suma(k: dict) -> int:
    p = k.get("punkty") or {}
    return sum(int(p.get(o, 0)) for o in OSIE)


def data_z(s) -> date | None:
    if isinstance(s, date):
        return s
    for f in ("%Y-%m-%d", "%d.%m.%Y"):
        try:
            return datetime.strptime(str(s), f).date()
        except ValueError:
            pass
    return None


def sprawdz(sciezka: Path) -> int:
    karta, bledy, uwagi = wczytaj(sciezka), [], []
    katalog = sciezka.parent
    for kadr in karta.get("kadry") or []:
        nazwa = kadr.get("kadr", "?")
        if not kadr.get("brief"):
            bledy.append(f"{nazwa}: brak briefu")
        for k in kadr.get("kandydaci") or []:
            kid = f"{nazwa}/{k.get('id', '?')}"
            for pole in WYMAGANE:
                if k.get(pole) in (None, ""):
                    bledy.append(f"{kid}: brak pola {pole}")
            lic = str(k.get("licencja", ""))
            if lic not in LICENCJE:
                bledy.append(f"{kid}: licencja „{lic}” spoza listy dozwolonych (references/licencje.md)")
            elif not LICENCJE[lic][3] and k.get("zmiany"):
                bledy.append(f"{kid}: {lic} nie pozwala na zmiany, a karta podaje „{k['zmiany']}”")
            if ZAKAZANE.search(" ".join(str(k.get(p, "")) for p in ("licencja", "tytul", "strona"))):
                bledy.append(f"{kid}: ślad licencji niekomercyjnej, osobistej albo Unsplash+")
            if lic == "Unsplash" and k.get("status") != "odrzucony":
                if k.get("premium") is not False:
                    bledy.append(f"{kid}: Unsplash bez „premium: false” albo z premium: true (Unsplash+ jest płatny)")
                if not k.get("unsplash_id"):
                    bledy.append(f"{kid}: Unsplash bez unsplash_id (pobieranie tylko przez download_asset konektora)")
            if k.get("status") not in STATUSY:
                bledy.append(f"{kid}: status „{k.get('status')}” spoza {sorted(STATUSY)}")
            p = k.get("punkty") or {}
            if any(o not in p for o in OSIE):
                bledy.append(f"{kid}: punkty muszą mieć osie {OSIE}")
            elif k.get("status") != "odrzucony" and (suma(k) < 7 or 0 in [int(p[o]) for o in OSIE]):
                uwagi.append(f"{kid}: {suma(k)} pkt albo zero na osi; poniżej progu listy dla trenera")
            if k.get("sprawdzone") and not data_z(k["sprawdzone"]):
                bledy.append(f"{kid}: data sprawdzenia „{k['sprawdzone']}” w złym formacie")
            if k.get("status") == "pobrany":
                lok = k.get("plik_lokalny")
                if not lok or not (katalog / lok).exists():
                    bledy.append(f"{kid}: status pobrany, ale brak pliku {lok}")
    for e in bledy:
        print("BŁĄD:", e)
    for u in uwagi:
        print("UWAGA:", u)
    n = sum(1 for _ in kandydaci(karta))
    print(f"Kandydatów: {n}, błędów: {len(bledy)}, uwag: {len(uwagi)}")
    return 1 if bledy else 0


def kontakt(sciezka: Path, wyjscie: Path) -> int:
    karta = wczytaj(sciezka)
    e = html.escape
    czesci = [
        "<!DOCTYPE html><html lang='pl'><meta charset='utf-8'>",
        f"<title>Kontaktówka grafik, moduł {e(str(karta.get('modul', '')))}</title>",
        "<style>body{margin:0;padding:48px;background:#0B1F42;color:#C9D3E6;font:18px/1.45 Inter,system-ui,sans-serif}"
        "h1{color:#fff;font-weight:700}h2{color:#fff;margin-top:56px}.brief{color:#7FB2FF;max-width:900px}"
        ".siatka{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:24px}"
        ".k{background:#13294F;border-radius:12px;overflow:hidden}.k img{width:100%;height:240px;object-fit:cover;background:#1B3766}"
        ".o{padding:16px}.nr{color:#FFB547;font-weight:700}.pkt{color:#3DD9A8}.lic{color:#8493AD;font-size:15px}"
        ".odrz{color:#8493AD;font-size:15px}a{color:#7FB2FF}</style>",
        f"<h1>Kontaktówka grafik, moduł {e(str(karta.get('modul', '')))}</h1>",
        "<p>Miniatury ładują się ze stron źródeł. Wybór: podaj numer kandydata albo zmień jego status na „wybrany” w grafiki.yaml.</p>",
    ]
    for kadr in karta.get("kadry") or []:
        czesci.append(f"<h2>{e(kadr.get('kadr', ''))} <small class='lic'>({e(kadr.get('gdzie', ''))})</small></h2>")
        czesci.append(f"<p class='brief'>{e(kadr.get('brief', ''))}</p><div class='siatka'>")
        for k in kadr.get("kandydaci") or []:
            if k.get("status") == "odrzucony":
                continue
            lic = LICENCJE.get(k.get("licencja"), (k.get("licencja"), "#"))
            czesci.append(
                f"<div class='k'><a href='{e(k.get('strona', ''))}'><img loading='lazy' src='{e(k.get('miniatura') or k.get('plik', ''))}' alt='{e(k.get('tytul', ''))}'></a>"
                f"<div class='o'><span class='nr'>{e(k.get('id', ''))}</span> · <span class='pkt'>{suma(k)}/10</span> · {e(k.get('status', ''))}"
                f"<p>{e(k.get('dlaczego', ''))}</p>"
                f"<p class='lic'>{e(k.get('tytul', ''))}<br>fot. {e(k.get('autor', ''))}, {e(k.get('zrodlo', ''))}, "
                f"<a href='{e(lic[1])}'>{e(lic[0])}</a>, {e(str(k.get('wymiary', '')))}, {e(str(k.get('data', '')))}</p></div></div>"
            )
        czesci.append("</div>")
        odrz = kadr.get("odrzucone") or []
        if odrz:
            czesci.append("<p class='odrz'>Odrzucone: " + "; ".join(
                f"<a href='{e(o.get('strona', ''))}'>{e(o.get('strona', '')[:60])}</a> ({e(o.get('powod', ''))})" for o in odrz) + "</p>")
    wyjscie.write_text("\n".join(czesci), encoding="utf-8")
    print(f"Zapisano {wyjscie}")
    return 0


def pobierz(sciezka: Path, szerokosc: int) -> int:
    karta = wczytaj(sciezka)
    katalog = sciezka.parent / "grafiki"
    katalog.mkdir(exist_ok=True)
    bledy = pobrane = 0
    for kadr, k in kandydaci(karta):
        if k.get("status") != "wybrany":
            continue
        try:
            req = urllib.request.Request(k["plik"], headers={"User-Agent": "szkolenia-grafiki/1.0"})
            dane = urllib.request.urlopen(req, timeout=60).read()
        except Exception as exc:  # noqa: BLE001
            bledy += 1
            print(f"BŁĄD: {k['id']}: nie pobrano ({exc}). Pobierz ręcznie ze strony {k['strona']} "
                  f"i zapisz jako {katalog / (k['id'] + '.jpg')}, albo uruchom to polecenie na komputerze z dostępem do hosta.")
            continue
        dane = zmniejsz(dane, szerokosc)
        cel = katalog / f"{k['id']}.jpg"
        cel.write_bytes(dane)
        k["plik_lokalny"] = f"grafiki/{cel.name}"
        k["sha256"] = hashlib.sha256(dane).hexdigest()
        k["status"] = "pobrany"
        pobrane += 1
        print(f"Pobrano {cel} ({len(dane) // 1024} KB)")
    if pobrane:  # zapis gubi komentarze YAML, więc tylko gdy coś się zmieniło
        sciezka.write_text(yaml.safe_dump(karta, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
    return 1 if bledy else 0


def zmniejsz(dane: bytes, szerokosc: int) -> bytes:
    try:
        from PIL import Image
    except ImportError:
        return dane
    img = Image.open(io.BytesIO(dane)).convert("RGB")
    if img.width > szerokosc:
        img = img.resize((szerokosc, round(img.height * szerokosc / img.width)), Image.LANCZOS)
    for q in (88, 82, 76):
        out = io.BytesIO()
        img.save(out, "JPEG", quality=q, progressive=True)
        if out.tell() <= 600 * 1024:
            break
    return out.getvalue()


def podpisy(sciezka: Path) -> int:
    karta = wczytaj(sciezka)
    print("## Autorzy grafik\n")
    for kadr, k in kandydaci(karta):
        if k.get("status") not in ("wybrany", "pobrany"):
            continue
        nazwa, link, wymagany, _ = LICENCJE.get(k["licencja"], (k["licencja"], "", True, True))
        krotki = f"Fot. {k['autor']}, {nazwa}, {k['zrodlo']}" if wymagany else f"Fot. {k['autor']} / {k['zrodlo']}"
        zm = f", {k['zmiany']}" if k.get("zmiany") else ""
        print(f"- **{kadr.get('kadr')}** (na slajdzie{'' if wymagany else ', opcjonalnie'}: „{krotki}”)  \n"
              f"  „{k['tytul']}”, fot. {k['autor']}, {k['zrodlo']}, {nazwa} ({link}){zm}. Strona: {k['strona']}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("polecenie", choices=["sprawdz", "kontakt", "pobierz", "podpisy"])
    ap.add_argument("karta", type=Path)
    ap.add_argument("-o", "--wyjscie", type=Path, default=None)
    ap.add_argument("--szerokosc", type=int, default=1920)
    a = ap.parse_args()
    if not a.karta.exists():
        print(f"BŁĄD: brak pliku {a.karta}")
        return 1
    if a.polecenie == "sprawdz":
        return sprawdz(a.karta)
    if a.polecenie == "kontakt":
        return kontakt(a.karta, a.wyjscie or a.karta.with_name("kontaktowka.html"))
    if a.polecenie == "pobierz":
        return pobierz(a.karta, a.szerokosc)
    return podpisy(a.karta)


if __name__ == "__main__":
    sys.exit(main())
