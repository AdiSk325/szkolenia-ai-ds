#!/usr/bin/env python3
"""Buduje wiedza/indeks.csv z nagłówków kart źródeł i sprawdza bazę wiedzy.

Użycie:
  python wiedza/skrypty/indeks.py              zbuduj indeks
  python wiedza/skrypty/indeks.py --sprawdz    tylko sprawdź (kod wyjścia 1 przy błędach)
  python wiedza/skrypty/indeks.py --do-sprawdzenia   karty po terminie ponownego sprawdzenia
"""
import argparse
import csv
import datetime as dt
import io
import re
import sys
from pathlib import Path

BAZA = Path(__file__).resolve().parents[1]
POLA = ["id", "tytul", "autor", "data", "link", "rodzaj", "sila", "tematy", "jezyk",
        "dostep", "sprawdzone", "sprawdz_ponownie", "surowka"]
MOZE_BYC_PUSTE = {"surowka"}
RODZAJE = {"badanie", "badanie dostawcy", "raport", "doniesienie", "dokumentacja",
           "własny pomiar", "praktyk", "benchmark", "konkurs"}
SILY = {"mocna", "średnia", "słaba"}


def wczytaj(plik):
    tekst = plik.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", tekst, re.S)
    if not m:
        return {}, tekst
    pola = {}
    for linia in m.group(1).splitlines():
        klucz, _, wartosc = linia.partition(":")
        wartosc = wartosc.strip()
        if len(wartosc) >= 2 and wartosc[0] == wartosc[-1] == '"':
            wartosc = wartosc[1:-1]
        pola[klucz.strip()] = wartosc
    return pola, tekst[m.end():]


def data_iso(wartosc):
    try:
        return dt.date.fromisoformat(wartosc)
    except ValueError:
        return None


def sprawdz(karty):
    bledy, linki = [], {}
    for plik, pola, tresc in karty:
        for pole in POLA:
            if not pola.get(pole) and pole not in MOZE_BYC_PUSTE:
                bledy.append(f"{plik.name}: brak pola „{pole}”")
        if pola.get("id") != plik.stem:
            bledy.append(f"{plik.name}: id różni się od nazwy pliku")
        if pola.get("rodzaj") not in RODZAJE:
            bledy.append(f"{plik.name}: nieznany rodzaj „{pola.get('rodzaj')}”")
        if pola.get("sila") not in SILY:
            bledy.append(f"{plik.name}: nieznana siła „{pola.get('sila')}”")
        for pole in ("sprawdzone", "sprawdz_ponownie"):
            if pola.get(pole) and not data_iso(pola[pole]):
                bledy.append(f"{plik.name}: „{pole}” nie jest datą RRRR-MM-DD")
        for sekcja in ("## Co mówi", "## Czego nie mówi"):
            if sekcja not in tresc:
                bledy.append(f"{plik.name}: brak sekcji „{sekcja}”")
        link = pola.get("link", "").rstrip("/")
        if link and link in linki:
            bledy.append(f"{plik.name}: ten sam link co {linki[link]}")
        linki[link] = plik.name
    znane = {pola.get("id") for _, pola, _ in karty}
    for temat in sorted((BAZA / "tematy").glob("*.md")):
        for ident in re.findall(r"\[([a-z0-9-]+)\]\(\.\./zrodla/", temat.read_text(encoding="utf-8")):
            if ident not in znane:
                bledy.append(f"tematy/{temat.name}: nie ma karty „{ident}”")
    return bledy


def jako_csv(karty):
    bufor = io.StringIO()
    pisarz = csv.DictWriter(bufor, fieldnames=POLA, extrasaction="ignore", lineterminator="\n")
    pisarz.writeheader()
    for _, pola, _ in karty:
        pisarz.writerow(pola)
    return bufor.getvalue()


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sprawdz", action="store_true")
    p.add_argument("--do-sprawdzenia", action="store_true")
    arg = p.parse_args()
    karty = [(f, *wczytaj(f)) for f in sorted((BAZA / "zrodla").glob("*.md"))]
    if arg.do_sprawdzenia:
        dzis = dt.date.today()
        for _, pola, _ in karty:
            termin = data_iso(pola.get("sprawdz_ponownie", ""))
            if termin is None or termin <= dzis:
                print(f"{pola.get('sprawdz_ponownie')}  {pola.get('id')}  {pola.get('link')}")
        return 0
    bledy = sprawdz(karty)
    indeks = BAZA / "indeks.csv"
    nowy = jako_csv(karty)
    if arg.sprawdz:
        if not indeks.exists() or indeks.read_text(encoding="utf-8") != nowy:
            bledy.append("indeks.csv jest nieaktualny: uruchom python wiedza/skrypty/indeks.py")
    elif not bledy:
        indeks.write_text(nowy, encoding="utf-8")
    for b in bledy:
        print("BŁĄD", b)
    print(f"Karty: {len(karty)}, błędy: {len(bledy)}")
    return 1 if bledy else 0


if __name__ == "__main__":
    sys.exit(main())
