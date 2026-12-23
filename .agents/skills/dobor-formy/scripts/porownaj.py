#!/usr/bin/env python3
"""Porównuje pomysł na materiał z poprzednimi na ośmiu osiach z references/osie.md.

Użycie (z katalogu głównego repo):
  python .agents/skills/dobor-formy/scripts/porownaj.py --historia     co było i czego jeszcze nie użyliśmy
  python .agents/skills/dobor-formy/scripts/porownaj.py forma=dwuglos otwarcie=spor ...   sprawdź pomysł
  python .agents/skills/dobor-formy/scripts/porownaj.py --nr 006       sprawdź materiał z rejestru z wcześniejszymi
  python .agents/skills/dobor-formy/scripts/porownaj.py --sprawdz      kontrola rejestru

Kod wyjścia 1: pomysł za podobny, błędna wartość albo błąd w rejestrze.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
REJESTR = ROOT / "materialy" / "rejestr.csv"
OSIE_MD = Path(__file__).resolve().parents[1] / "references" / "osie.md"
OSTATNIE = 3
MIN_ROZNIC = 5
NIE_POD_RZAD = ["forma", "otwarcie", "zadanie", "uklad"]


def osie():
    czesc = OSIE_MD.read_text(encoding="utf-8").split("## Wartości")[1].split("\n## ")[0]
    return {n: [w.strip() for w in lista.split(",")]
            for n, lista in re.findall(r"(?m)^- \*\*([a-z]+)\*\*: (.+)$", czesc)}


def rejestr():
    with REJESTR.open(encoding="utf-8", newline="") as f:
        return sorted(csv.DictReader(f), key=lambda w: w["nr"])


def bledne_wartosci(wiersz, slownik):
    return [f"{os}: nieznana wartość „{wiersz.get(os) or ''}”. Do wyboru: {', '.join(w)}"
            for os, w in slownik.items() if wiersz.get(os) not in w]


def porownaj(nowy, dawne, nazwy):
    uwagi = []
    if not dawne:
        return uwagi
    ostatnie = dawne[-OSTATNIE:]
    for os in NIE_POD_RZAD:
        if nowy[os] == ostatnie[-1][os]:
            uwagi.append(f"{os} jak w poprzednim materiale {ostatnie[-1]['nr']}: {nowy[os]}")
    te_same = [d["nr"] for d in ostatnie if d["swiat"] == nowy["swiat"]]
    if te_same:
        uwagi.append(f"świat przykładu był już w {', '.join(te_same)}: {nowy['swiat']}")
    for d in ostatnie:
        rozne = [o for o in nazwy if nowy[o] != d[o]]
        print(f"wobec {d['nr']}: różni się na {len(rozne)} z {len(nazwy)} osi")
        if len(rozne) < MIN_ROZNIC:
            uwagi.append(f"za blisko materiału {d['nr']}: wspólne {', '.join(o for o in nazwy if o not in rozne)}")
    return uwagi


def historia(dawne, slownik):
    for os, wartosci in slownik.items():
        print(f"\n{os}")
        print("  było:  " + ", ".join(f"{d['nr']} {d[os]}" for d in dawne))
        uzyte = {d[os] for d in dawne}
        print("  wolne: " + (", ".join(w for w in wartosci if w not in uzyte) or "brak"))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pomysl", nargs="*", metavar="oś=wartość")
    p.add_argument("--historia", action="store_true")
    p.add_argument("--nr")
    p.add_argument("--sprawdz", action="store_true")
    a = p.parse_args()
    slownik, dawne = osie(), rejestr()

    if a.sprawdz:
        bledy = [f"{w['nr']}: {b}" for w in dawne for b in bledne_wartosci(w, slownik)]
        w_rejestrze = [w["nr"] for w in dawne]
        bledy += [f"{n}: powtórzony wiersz" for n in sorted(set(w_rejestrze)) if w_rejestrze.count(n) > 1]
        for folder in sorted((ROOT / "materialy").glob("[0-9][0-9][0-9]-*")):
            if folder.name[:3] not in w_rejestrze and (folder / "scenariusz.md").exists():
                bledy.append(f"{folder.name}: ma scenariusz, a nie ma wiersza w rejestrze")
        for b in bledy:
            print("BŁĄD", b)
        print(f"Materiały w rejestrze: {len(dawne)}, błędy: {len(bledy)}")
        return 1 if bledy else 0
    if a.historia:
        historia(dawne, slownik)
        return 0
    if a.nr:
        nowy = next((w for w in dawne if w["nr"] == a.nr), None)
        if not nowy:
            print(f"BŁĄD: nie ma materiału {a.nr} w rejestrze", file=sys.stderr)
            return 1
        dawne = [w for w in dawne if w["nr"] < a.nr]
    elif a.pomysl:
        nowy = dict(x.split("=", 1) for x in a.pomysl if "=" in x)
    else:
        p.print_help()
        return 1

    bledy = bledne_wartosci(nowy, slownik)
    bledy += [f"nieznana oś „{o}”" for o in nowy if o not in slownik and o != "nr"]
    if bledy:
        for b in bledy:
            print("BŁĄD", b)
        return 1
    uwagi = porownaj(nowy, dawne, list(slownik))
    for u in uwagi:
        print("ZA PODOBNE:", u)
    if not uwagi:
        print("Wystarczająco inny od ostatnich materiałów.")
    return 1 if uwagi else 0


if __name__ == "__main__":
    sys.exit(main())
