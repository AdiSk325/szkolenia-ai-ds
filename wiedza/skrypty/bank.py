#!/usr/bin/env python3
"""Przeszukuje i sprawdza bank przykładów (wiedza/przyklady/).

Użycie:
  python wiedza/skrypty/bank.py                      lista wszystkich wpisów
  python wiedza/skrypty/bank.py --szukaj "przegląd"  wpisy z tym słowem
  python wiedza/skrypty/bank.py --rodzaj analogia --wolne   analogie jeszcze nieużyte
  python wiedza/skrypty/bank.py --sprawdz            kontrola formatu (kod wyjścia 1 przy błędach)
  python wiedza/skrypty/bank.py --cytaty FOLDER      czy cytaty i minuty zgadzają się z surówką;
                                                     FOLDER to katalog plików projektu
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

BAZA = Path(__file__).resolve().parents[1]
RODZAJE = {"przykład", "analogia", "historia", "spór", "rada", "sformułowanie", "zadanie z badania"}
POLA = ["Rodzaj", "Gdzie", "Co", "Do czego", "Uwaga", "Użyte w"]
MAKS_CYTAT = 25
CZAS = re.compile(r"(?:(\d+):)?(\d{1,2}):(\d{2})")


def wpisy():
    for plik in sorted((BAZA / "przyklady").glob("*.md")):
        if plik.name == "README.md":
            continue
        for blok in re.split(r"(?m)^## ", plik.read_text(encoding="utf-8"))[1:]:
            tytul, _, reszta = blok.partition("\n")
            pola = dict(re.findall(r"(?m)^- \*\*([^*]+):\*\* (.+)$", reszta))
            yield plik, tytul.strip(), pola


def sprawdz():
    bledy, tytuly = [], set()
    for plik in sorted((BAZA / "przyklady").glob("*.md")):
        if plik.name != "README.md" and not (BAZA / "zrodla" / plik.name).exists():
            bledy.append(f"{plik.name}: nie ma karty źródła o tej nazwie")
    for plik, tytul, pola in wpisy():
        gdzie = f"{plik.name}, „{tytul}”"
        for pole in POLA:
            if not pola.get(pole):
                bledy.append(f"{gdzie}: brak pola „{pole}”")
        if pola.get("Rodzaj") and pola["Rodzaj"] not in RODZAJE:
            bledy.append(f"{gdzie}: nieznany rodzaj „{pola['Rodzaj']}”")
        if len(pola.get("Cytat", "").split()) > MAKS_CYTAT:
            bledy.append(f"{gdzie}: cytat ma ponad {MAKS_CYTAT} słów")
        if tytul in tytuly:
            bledy.append(f"{gdzie}: powtórzony tytuł")
        tytuly.add(tytul)
        for nr in re.findall(r"\b\d{3}\b", pola.get("Użyte w", "")):
            if not list((BAZA.parent / "materialy").glob(f"{nr}-*")):
                bledy.append(f"{gdzie}: nie ma materiału {nr}")
    return bledy


def slowa(tekst):
    return re.findall(r"\w+", tekst.lower())


def sekundy(m):
    return int(m[1] or 0) * 3600 + int(m[2]) * 60 + int(m[3])


def tekst_surowki(plik):
    """Tekst transkrypcji albo badania. PDF czyta pdftotext, a słowa dzielone na końcu linii scala."""
    if plik.suffix.lower() != ".pdf":
        return plik.read_text(encoding="utf-8")
    wynik = subprocess.run(["pdftotext", str(plik), "-"], capture_output=True, text=True, check=True)
    return re.sub(r"-\n(?=[a-z])", "", wynik.stdout)


def sprawdz_cytaty(folder):
    """Cytat musi być w źródle słowo w słowo, a w rozmowie najwyżej dwie minuty od podanego czasu."""
    bledy, sprawdzone = [], 0
    for plik, tytul, pola in wpisy():
        cytat = pola.get("Cytat", "").strip("„”\" ")
        if not cytat:
            continue
        karta = (BAZA / "zrodla" / plik.name).read_text(encoding="utf-8")
        surowka = re.search(r'(?m)^surowka: "?([^"\n]*)', karta)
        zrodlo = Path(folder) / surowka[1].strip() if surowka and surowka[1].strip() else None
        gdzie = f"{plik.name}, „{tytul}”"
        if not zrodlo or not zrodlo.is_file():
            bledy.append(f"{gdzie}: brak surówki do porównania")
            continue
        sprawdzone += 1
        # każde słowo dostaje czas ostatniego znacznika przed nim
        ciag, czasy, teraz = [], [], 0
        rozmowa = zrodlo.suffix.lower() != ".pdf"
        for linia in tekst_surowki(zrodlo).splitlines():
            m = rozmowa and re.match(r"\[?" + CZAS.pattern + r"\]?\s*", linia)
            if m:
                teraz, linia = sekundy(m), linia[m.end():]
            for s in slowa(linia):
                ciag.append(s)
                czasy.append(teraz)
        # „[…]” oznacza opuszczenie: każdy fragment sprawdzamy osobno
        podany = CZAS.search(pola.get("Gdzie", ""))
        for fragment in re.split(r"\[…\]|\[\.\.\.\]", cytat):
            f = slowa(fragment)
            miejsca = [i for i in range(len(ciag) - len(f) + 1) if ciag[i:i + len(f)] == f] if f else [0]
            if not miejsca:
                bledy.append(f"{gdzie}: nie ma w źródle: {fragment.strip()}")
            elif not rozmowa:
                continue
            elif not podany:
                bledy.append(f"{gdzie}: brak minuty w polu „Gdzie”")
            elif min(abs(czasy[i] - sekundy(podany)) for i in miejsca) > 120:
                bledy.append(f"{gdzie}: cytat pada w innej minucie, około {czasy[miejsca[0]] // 60}")
    print(f"Cytaty porównane ze źródłem: {sprawdzone}")
    return bledy


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--szukaj")
    p.add_argument("--rodzaj", choices=sorted(RODZAJE))
    p.add_argument("--wolne", action="store_true", help="tylko wpisy nieużyte w żadnym materiale")
    p.add_argument("--sprawdz", action="store_true")
    p.add_argument("--cytaty", metavar="FOLDER")
    a = p.parse_args()
    if a.sprawdz or a.cytaty:
        bledy = sprawdz() + (sprawdz_cytaty(a.cytaty) if a.cytaty else [])
        for b in bledy:
            print("BŁĄD", b)
        print(f"Wpisy: {sum(1 for _ in wpisy())}, błędy: {len(bledy)}")
        return 1 if bledy else 0
    ile = 0
    for plik, tytul, pola in wpisy():
        if a.rodzaj and pola.get("Rodzaj") != a.rodzaj:
            continue
        if a.wolne and pola.get("Użyte w") != "nigdzie":
            continue
        if a.szukaj and a.szukaj.lower() not in (tytul + " ".join(pola.values())).lower():
            continue
        ile += 1
        print(f"[{pola.get('Rodzaj')}] {tytul}  ({plik.stem}, {pola.get('Gdzie')}; użyte: {pola.get('Użyte w')})")
        print(f"    {pola.get('Co')}\n    Do czego: {pola.get('Do czego')}")
    print(f"Znaleziono: {ile}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
