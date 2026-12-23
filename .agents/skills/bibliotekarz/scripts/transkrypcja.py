#!/usr/bin/env python3
"""Zamienia napisy (.vtt, .srt) albo tekst z minutami (.txt) na czytelną transkrypcję.

Wynik: akapity co około minutę, każdy z czasem [H:MM:SS] na początku. Usuwa znaczniki,
numery napisów i powtórzenia, które zostawiają napisy automatyczne.

Użycie:
  python transkrypcja.py napisy.vtt -o rozmowa.txt
  python transkrypcja.py napisy.srt --co 30      akapit co 30 sekund
"""
import argparse
import html
import re
import sys
from pathlib import Path

ZAKRES = re.compile(r"^((?:\d+:)?\d{1,2}:\d{2})[.,]\d{3}\s*-->")
LINIA = re.compile(r"^\[?((?:\d+:)?\d{1,2}:\d{2})(?:[.,]\d+)?\]?\s+(\S.*)$")


def sekundy(czas):
    wynik = 0
    for czesc in czas.split(":"):
        wynik = wynik * 60 + int(czesc)
    return wynik


def zegar(s):
    return f"{s // 3600}:{s // 60 % 60:02d}:{s % 60:02d}"


def bez_powtorzen(poprzednie, nowe):
    """Napisy automatyczne powtarzają koniec poprzedniego fragmentu na początku następnego."""
    for n in range(min(len(poprzednie), len(nowe)), 2, -1):
        if poprzednie[-n:] == nowe[:n]:
            return nowe[n:]
    return nowe


def wczytaj(tekst):
    """Zwraca listę (sekunda, tekst) z napisów albo z tekstu, w którym linia zaczyna się od czasu."""
    napisy = "-->" in tekst
    fragmenty, czas = [], None
    for linia in tekst.splitlines():
        linia = linia.strip()
        if napisy:
            m = ZAKRES.match(linia)
            if m:
                czas = sekundy(m[1])
                continue
            if czas is None or not linia or linia.isdigit():
                continue
        else:
            m = LINIA.match(linia)
            if m:
                czas, linia = sekundy(m[1]), m[2]
            elif czas is None or not linia:
                continue
        linia = html.unescape(re.sub(r"<[^>]+>", "", linia)).strip()
        if linia:
            fragmenty.append((czas, linia))
    return fragmenty


def zloz(fragmenty, co, czysc):
    akapity, slowa, start, ostatnie = [], [], None, []
    for czas, tekst in fragmenty:
        nowe = tekst.split()
        if czysc:
            nowe = bez_powtorzen(ostatnie, nowe)
        if not nowe:
            continue
        if start is None or czas - start >= co:
            if slowa:
                akapity.append((start, " ".join(slowa)))
            slowa, start = [], czas
        slowa += nowe
        ostatnie = (ostatnie + nowe)[-40:]
    if slowa:
        akapity.append((start, " ".join(slowa)))
    return akapity


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("plik", type=Path)
    p.add_argument("-o", "--wynik", type=Path, help="domyślnie na ekran")
    p.add_argument("--co", type=int, default=60, help="co ile sekund nowy akapit (domyślnie 60)")
    a = p.parse_args()
    if not a.plik.exists():
        print(f"BŁĄD: nie ma pliku {a.plik}", file=sys.stderr)
        return 1
    tekst = a.plik.read_text(encoding="utf-8-sig", errors="replace")
    fragmenty = wczytaj(tekst)
    if not fragmenty:
        print("BŁĄD: nie znaleziono czasu w tekście. Potrzebny .vtt, .srt albo linie zaczynające się od MM:SS",
              file=sys.stderr)
        return 1
    akapity = zloz(fragmenty, a.co, "-->" in tekst)
    wynik = "\n\n".join(f"[{zegar(s)}] {t}" for s, t in akapity) + "\n"
    if a.wynik:
        a.wynik.write_text(wynik, encoding="utf-8")
    else:
        print(wynik)
    print(f"Słowa: {len(wynik.split())}, koniec: {zegar(fragmenty[-1][0])}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
