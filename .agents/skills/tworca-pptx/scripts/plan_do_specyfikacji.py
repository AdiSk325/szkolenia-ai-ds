#!/usr/bin/env python3
"""Zamienia plan slajdów modułu (moduly/NN-*/slajdy/README.md) na szkic specyfikacji talii.

Każdy wiersz tabeli planu (# | Akt albo Blok | Myśl slajdu | Typ kadru | Źródło i oznaczenie | Status)
staje się slajdem. Typ slajdu jest zgadywany z kolumny „Kadr” i bloku; to szkic do
redakcji, nie gotowa talia. Notatki zostają puste z dopiskiem TODO: wypełnia je
redaktor-tresci (albo przenosi z notatek prowadzącego).

Użycie:
  python plan_do_specyfikacji.py moduly/01-ai-101/slajdy/README.md -o talia.yaml
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

TAGS = ["badanie dostawcy", "własny pomiar", "badanie", "raport", "doniesienie", "dokumentacja"]


def guess(block: str, kadr: str) -> str:
    b, k = block.lower(), kadr.lower()
    # typy z katalogu kadrów (docs/styl-wizualny.md); stary format planu obsługujemy niżej
    katalog = {"ćwiczenie": "cwiczenie", "liczba": "liczba", "narzędzie": "zrzut",
               "przed i po": "porownanie", "historia": "cytat", "klamra": "zamkniecie",
               "na wynos": "lista", "mapa": "lista"}
    if k.strip() in katalog:
        return katalog[k.strip()]
    if "okładka" in k or (block.lower() == "otwarcie" and "agenda" in k):
        return "okladka"
    if "ćwiczenie" in b and "wynik" not in b and "klucz" not in b:
        return "cwiczenie"
    if "teza" in b or "kadr z tezą" in k:
        return "teza"
    if "zamknięcie" in b:
        return "zamkniecie"
    if "liczb" in k:
        return "liczba"
    if "zrzut" in k or "nagranie" in k:
        return "zrzut"
    if "kolumn" in k or "tabela" in k or "porówna" in k:
        return "porownanie"
    if "cytat" in k:
        return "cytat"
    return "lista" if re.search(r"\d+ (kroki|ikony|przykład)", k) else "teza"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    a = ap.parse_args()
    md = a.plan.read_text(encoding="utf-8")
    title = re.search(r"^#\s+Plan slajdów:\s*(.+)$", md, re.M)
    main_part, _, app = md.partition("## Appendix")
    slides = []
    for part, appendix in ((main_part, False), (app, True)):
        for line in part.splitlines():
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) < 5 or not c[0].isdigit():
                continue
            block, thought, kadr, src = c[1], c[2], c[3], c[4]
            d = {"typ": guess(block, kadr), "sekcja": block, "tytul": thought, "kadr": kadr,
                 "notatki": "TODO: notatki prowadzącego"}
            tag = next((t for t in TAGS if f"[{t}]" in src or src.lower().endswith(t)), None)
            if src:
                d["zrodlo"] = re.sub(r"\s*\[[^\]]+\]\s*", " ", src).strip()
                if tag:
                    d["oznaczenie"] = tag
            if d["typ"] == "liczba":
                num = re.search(r"\d+[\d,.]*\s?%?", thought)
                d["liczba"] = num.group(0) if num else "?"
            if d["typ"] in ("lista", "cwiczenie"):
                d["punkty"] = ["TODO"]
            if d["typ"] == "porownanie":
                d["kolumny"] = [{"naglowek": "TODO", "punkty": ["TODO"]}, {"naglowek": "TODO", "punkty": ["TODO"]}]
            if appendix:
                d["appendix"] = True
            slides.append(d)
    if not slides:
        sys.exit("Nie znaleziono wierszy tabeli planu slajdów.")
    spec = {"tytul": title.group(1).strip() if title else a.plan.parent.parent.name, "wersja": "TODO", "slajdy": slides}
    a.out.write_text(yaml.safe_dump(spec, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
    print(f"Zapisano {a.out}: {len(slides)} slajdów (szkic; uzupełnij TODO).")


if __name__ == "__main__":
    main()
