#!/usr/bin/env python3
"""Liczy słowa i szacowany czas czytania scenariusza filmu, scena po scenie.

Czyta zrodlo/sceny.json (format potoku filmu z modułu 01) albo scenariusz.md
(sceny jako nagłówki ##, tekst lektora w akapitach poza blokami „Obraz:”).
Tempo domyślne 115 słów na minutę: tyle wyszło w pilocie AI 101 (561 słów ≈ 4:50).

Użycie:
  python czas_scenariusza.py moduly/01-ai-101/video/zrodlo/sceny.json
  python czas_scenariusza.py scenariusz.md --tempo 120 --limit 300
Kod wyjścia: 1, jeśli całość przekracza --limit sekund (domyślnie 300 = 5 min).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def scenes_from_json(d):
    items = d.get("sceny", d) if isinstance(d, dict) else d
    for i, s in enumerate(items, 1):
        txt = s.get("narracja") or s.get("tekst") or " ".join(s.get("zdania", []))
        if isinstance(txt, list):
            txt = " ".join(txt)
        yield s.get("id") or s.get("tytul") or f"scena {i}", txt


def scenes_from_md(md):
    for block in re.split(r"^## ", md, flags=re.M)[1:]:
        title, _, body = block.partition("\n")
        lines = [l for l in body.splitlines() if l.strip() and not re.match(r"\s*(\*\*)?(Obraz|Czas|Ekran)", l) and not l.startswith(("|", ">", "#"))]
        yield title.strip(), " ".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plik", type=Path)
    ap.add_argument("--tempo", type=float, default=115.0, help="słowa na minutę")
    ap.add_argument("--limit", type=int, default=300, help="limit długości w sekundach")
    a = ap.parse_args()
    raw = a.plik.read_text(encoding="utf-8")
    scenes = list(scenes_from_json(json.loads(raw)) if a.plik.suffix == ".json" else scenes_from_md(raw))
    total_w = 0
    print("| Scena | Słowa | Czas |\n| --- | --- | --- |")
    for name, txt in scenes:
        w = len(re.findall(r"\w+", txt))
        total_w += w
        s = w / a.tempo * 60
        print(f"| {name} | {w} | {int(s // 60)}:{int(s % 60):02d} |")
    sec = total_w / a.tempo * 60
    print(f"| **Razem** | **{total_w}** | **{int(sec // 60)}:{int(sec % 60):02d}** |")
    if sec > a.limit:
        print(f"\nPrzekroczony limit {a.limit // 60}:{a.limit % 60:02d}: skróć o około {int((sec - a.limit) / 60 * a.tempo)} słów.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
