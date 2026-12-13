#!/usr/bin/env python3
"""Kontrola żywego słownika docs/slownik.md i jego użycia w modułach.

Kontrole:
  J2  brak numerów wersji modeli w słowniku (reguła: uczymy kategorii, nie wersji)
  J1  każde pojęcie ma kolumnę „Moduł” z istniejącymi numerami modułów
  J1  każdy konspekt ma sekcję „Pojęcia ze słownika” z linkami do istniejących sekcji
  J1  pojęcie oznaczone w słowniku modułem NN występuje w konspekcie lub materiałach NN

Tryby:
  python sprawdz_slownik.py                 pełna kontrola
  python sprawdz_slownik.py --gdzie "RAG"   gdzie pojęcie pada w repo (do decyzji, czy dopisać moduł)
Kod wyjścia: 0 bez błędów, 1 są błędy.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

VERSION = re.compile(r"\b(GPT|Gemini|Claude|Llama|Mistral|Qwen|DeepSeek|Phi|Gemma|Bielik|PLLuM|o)[- ]?\d+(\.\d+)?\b")


def root() -> Path:
    for c in [Path.cwd().resolve(), *Path.cwd().resolve().parents, *Path(__file__).resolve().parents]:
        if (c / "docs" / "slownik.md").exists():
            return c
    sys.exit("Nie znaleziono docs/slownik.md")


def gh_slug(h: str) -> str:
    return re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gdzie", help="pokaż, gdzie pojęcie występuje w modułach")
    a = ap.parse_args()
    R = root()
    sl = (R / "docs" / "slownik.md").read_text(encoding="utf-8")
    mods = {p.name[:2]: p for p in (R / "moduly").iterdir() if p.is_dir() and re.match(r"\d\d-", p.name)}

    if a.gdzie:
        pat = re.compile(re.escape(a.gdzie), re.I)
        for p in sorted(R.glob("moduly/*/**/*.md")):
            if "zrodlo" in p.parts:
                continue
            for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                if pat.search(line):
                    print(f"{p.relative_to(R)}:{i}: {line.strip()[:120]}")
        return 0

    out = []
    anchors = {gh_slug(m.group(1)) for m in re.finditer(r"^#{1,6}\s+(.*)$", sl, re.M)}
    section = ""
    for i, line in enumerate(sl.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:]
        if section.startswith(("12.", "11.", "10.")):  # źródła, zasady i decyzje językowe mogą cytować wersje
            continue
        for m in VERSION.finditer(line):
            out.append(("J2", "błąd", f"docs/slownik.md:{i}", f"numer wersji modelu „{m.group(0)}”"))
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) == 3 and cells[0] not in ("Pojęcie", "---") and not set(cells[0]) <= {"-"}:
            nums = re.findall(r"\d\d", cells[2])
            if not nums:
                out.append(("J1", "uwaga", f"docs/slownik.md:{i}", f"„{cells[0]}” bez numeru modułu"))
            for n in nums:
                if n not in mods:
                    out.append(("J1", "błąd", f"docs/slownik.md:{i}", f"„{cells[0]}”: moduł {n} nie istnieje"))
                else:
                    term = re.split(r"[,(]", cells[0])[0].strip()
                    texts = " ".join(p.read_text(encoding="utf-8") for p in mods[n].rglob("*.md") if "zrodlo" not in p.parts)
                    if term and len(term) > 2 and not re.search(re.escape(term), texts, re.I):
                        out.append(("J1", "uwaga", f"docs/slownik.md:{i}", f"„{term}” przypisane do modułu {n}, ale nie pada w jego materiałach"))
    for n, d in sorted(mods.items()):
        md = (d / "README.md").read_text(encoding="utf-8") if (d / "README.md").exists() else ""
        sec = re.search(r"^## Pojęcia ze słownika\n(.*?)(?=^## |\Z)", md, re.M | re.S)
        if not sec:
            out.append(("J1", "błąd", f"{d.relative_to(R)}/README.md", "brak sekcji „Pojęcia ze słownika”"))
            continue
        for frag in re.findall(r"slownik\.md#([^)\s]+)", sec.group(1)):
            if frag.lower() not in anchors:
                out.append(("J1", "błąd", f"{d.relative_to(R)}/README.md", f"link do nieistniejącej sekcji #{frag}"))
    print(f"# Kontrola słownika: {len(out)} uwag\n")
    for k, o, gdzie, opis in out:
        print(f"- [{k}] {o}: `{gdzie}` {opis}")
    return 1 if any(o == "błąd" for _, o, _, _ in out) else 0


if __name__ == "__main__":
    sys.exit(main())
