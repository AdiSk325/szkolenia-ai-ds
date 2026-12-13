#!/usr/bin/env python3
"""Sprawdza plik .pptx względem kryteriów slajdów z docs/kryteria-jakosci.md.

Kontrole (identyfikatory kryteriów w nawiasach):
  - tekst główny co najmniej 20 pt, stopka/oznaczenia co najmniej 12 pt (S2)
  - tytuł-myśl nie dłuższy niż N słów, cały slajd nie dłuższy niż M słów (S1)
  - lista ma najwyżej 4 punkty (S1)
  - każdy slajd ma notatki prowadzącego (S4)
  - slajd ze źródłem ma oznaczenie rodzaju źródła (D1)
  - kształty nie wychodzą poza slajd (S2)
  - pozostawione ramki „do wstawienia” (P6)
  - liczba slajdów głównych względem czasu (S3), jeśli podano --minuty

Użycie:
  python sprawdz_pptx.py prezentacja.pptx [--minuty 90] [--motyw ../assets/motyw.yaml] [--json]
Kod wyjścia: 0 bez błędów, 1 są błędy. Uwagi nie zmieniają kodu wyjścia.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import yaml
    from pptx import Presentation
    from pptx.util import Pt
except ImportError as e:  # pragma: no cover
    sys.exit(f"Brak biblioteki ({e.name}). Zainstaluj: pip install python-pptx pyyaml")

TAGS = ("badanie", "raport", "doniesienie", "dokumentacja", "własny pomiar")
HERE = Path(__file__).resolve().parent


FORMA = [
    r"\b(ćwiczenie|moduł)\s*\d+", r"·\s*\d+\s*min|\b\d+\s*min(ut[ay]?)?\s*·",
    r"\b(za|po tych|przez)\s+(\d+|pół)\s*(min|minut|godzin)", r"\bpół godziny\b",
    r"\b(teza do obalenia|granica tezy|reguła całego cyklu|co właśnie zobaczyliśmy|do następnego spotkania)\b",
    r"\b\d\s+z\s+\d\b", r"\bdziś (nauczysz|zobaczysz|poznasz|dowiesz)", r"\bagenda\b",
]


def words(s: str) -> int:
    return len(re.findall(r"\w+", s))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pptx", type=Path)
    ap.add_argument("--minuty", type=int, help="czas szkolenia; włącza kontrolę budżetu slajdów")
    ap.add_argument("--motyw", type=Path, default=HERE.parent / "assets" / "motyw.yaml")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    pr = yaml.safe_load(a.motyw.read_text(encoding="utf-8"))["progi"]
    prs = Presentation(a.pptx)
    W, H = prs.slide_width, prs.slide_height
    out = []

    def add(n, k, ocena, opis):
        out.append(dict(slajd=n, kryterium=k, ocena=ocena, opis=opis))

    appendix_from = None
    for n, s in enumerate(prs.slides, 1):
        texts, names = [], {}
        for sh in s.shapes:
            if sh.left is not None and (sh.left < 0 or sh.top < 0 or sh.left + sh.width > W + 9525 or sh.top + sh.height > H + 9525):
                add(n, "S2", "błąd", f"kształt „{sh.name}” wychodzi poza slajd")
            if sh.name.startswith("zrzut-do-wstawienia"):
                add(n, "P6", "uwaga", "ramka zrzutu do wstawienia")
            if not sh.has_text_frame:
                continue
            t = sh.text_frame.text.strip()
            if not t:
                continue
            names[sh.name] = t
            footer = any(sh.name.startswith(x) for x in pr["stopka_nazwy"])
            if not footer:
                texts.append(t)
            minimum = pr["min_pt_stopka"] if footer else pr["min_pt_tekst"]
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.size is not None and r.font.size < Pt(minimum) and r.text.strip():
                        add(n, "S2", "błąd", f"„{r.text.strip()[:40]}” ma {r.font.size.pt:.0f} pt (minimum {minimum} pt w „{sh.name}”)")
                        break
        if names.get("tytul", "").lower() == "appendix":
            appendix_from = n
        title = names.get("tytul") or names.get("cytat") or ""
        if words(title) > pr["max_slow_tytul"]:
            add(n, "S1", "uwaga", f"tytuł ma {words(title)} słów (zalecane do {pr['max_slow_tytul']}): „{title[:60]}”")
        total = sum(words(t) for t in texts)
        if total > pr["max_slow_slajd"]:
            add(n, "S1", "uwaga", f"{total} słów na slajdzie (zalecane do {pr['max_slow_slajd']}); przenieś szczegóły do notatek")
        if appendix_from is None:
            for t in texts + [names.get("nadtytul", "")]:
                if any(re.search(w, t, re.I) for w in FORMA):
                    add(n, "S7", "uwaga", f"forma szkolenia na slajdzie: „{t[:50]}”; przenieś do notatek")
                    break
        pts = names.get("punkty")
        if pts and len([x for x in pts.splitlines() if x.strip()]) > pr["max_punktow"]:
            add(n, "S1", "uwaga", f"lista ma więcej niż {pr['max_punktow']} punkty")
        notes = s.notes_slide.notes_text_frame.text.strip() if s.has_notes_slide else ""
        if not notes or notes.upper().startswith("TODO"):
            add(n, "S4", "błąd" if appendix_from is None else "uwaga", "brak notatek prowadzącego")
        src = names.get("zrodlo", "")
        if src and not any(t in src.lower() for t in TAGS):
            add(n, "D1", "błąd", f"źródło bez oznaczenia rodzaju: „{src[:60]}”")
        if re.search(r"\d+\s?%|\d{3,}", " ".join(texts)) and not src:
            add(n, "D1", "uwaga", "liczba na slajdzie bez stopki ze źródłem (jeśli to własny pomiar, oznacz go)")
    main_count = (appendix_from - 1) if appendix_from else len(prs.slides)
    if a.minuty and main_count > a.minuty / 4 + 0.5:
        add(0, "S3", "uwaga", f"{main_count} slajdów głównych na {a.minuty} min (budżet około {a.minuty // 4})")

    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
    else:
        print(f"# Kontrola {a.pptx.name}: {main_count} slajdów głównych, {len(prs.slides)} łącznie\n")
        if not out:
            print("Bez uwag.")
        for x in out:
            print(f"- slajd {x['slajd']}: [{x['kryterium']}] {x['ocena']}: {x['opis']}")
    return 1 if any(x["ocena"] == "błąd" for x in out) else 0


if __name__ == "__main__":
    sys.exit(main())
