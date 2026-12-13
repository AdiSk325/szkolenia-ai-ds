#!/usr/bin/env python3
"""Sprawdza ćwiczenia modułu: kompletność, powiązanie z celami i agendą, czytelność instrukcji.

Uzupełnia audyt.py (który sprawdza tylko obecność sekcji). Tu sprawdzamy:
  C2  „Sprawdza cel” wskazuje cel, który istnieje w sekcji „Cele” konspektu
  C3  kryteria sukcesu to lista do odhaczenia (- [ ]), co najmniej 2 punkty
  C4  czas ćwiczenia zgadza się z blokiem agendy, w którym ćwiczenie występuje
  C6  jest klucz albo zapis testu z datą (ćwiczenie przetestowane w narzędziu)
  C7  plan B nie jest pusty
  C8  pomiar mówi, co zapisujemy
  U3  instrukcja dla uczestnika: najwyżej 7 kroków, krok najwyżej 30 słów (da się wkleić do czatu)

Użycie:
  python sprawdz_cwiczenie.py moduly/01-ai-101            wszystkie ćwiczenia modułu
  python sprawdz_cwiczenie.py moduly/01-ai-101/cwiczenia/cw-01-*.md
Kod wyjścia: 0 bez błędów, 1 są błędy.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def sections(md: str) -> dict:
    out, cur, buf = {}, None, []
    for line in md.splitlines():
        m = re.match(r"^##\s+(.*?)\s*$", line)
        if m and not line.startswith("###"):
            if cur:
                out[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1), []
        elif cur:
            buf.append(line)
    if cur:
        out[cur] = "\n".join(buf).strip()
    return out


def get(secs, prefix):
    return next((v for k, v in secs.items() if k.startswith(prefix)), None)


def table(md):
    return {m.group(1): m.group(2) for m in re.finditer(r"^\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|\s*$", md, re.M)}


def check(ex: Path, konspekt: str) -> list[tuple[str, str, str]]:
    md = ex.read_text(encoding="utf-8")
    secs, hdr, out = sections(md), table(md), []
    k_secs = sections(konspekt)
    cele = get(k_secs, "Cele") or ""
    goal = hdr.get("Sprawdza cel", "")
    m = re.match(r"\s*(\d+)", goal)
    n_goals = len(re.findall(r"^\s*\d+\.", cele, re.M))
    if not goal:
        out.append(("C2", "błąd", "brak „Sprawdza cel” w tabeli"))
    elif m and n_goals and int(m.group(1)) > n_goals:
        out.append(("C2", "błąd", f"cel {m.group(1)} nie istnieje (konspekt ma {n_goals} celów)"))
    crit = get(secs, "Kryteria sukcesu") or ""
    if len(re.findall(r"^- \[[ x]\]\s*\S", crit, re.M)) < 2:
        out.append(("C3", "uwaga", "kryteria sukcesu: mniej niż 2 punkty do odhaczenia"))
    t = re.search(r"(\d+)\s*min", hdr.get("Czas", ""))
    title = re.sub(r"^#\s*Ćwiczenie\s*\d+:\s*", "", md.splitlines()[0]).strip().lower()
    agenda = get(k_secs, "Agenda") or ""
    for a, b, c, d, blok in re.findall(r"^\|\s*(\d+):(\d\d)\s*[–-]\s*(\d+):(\d\d)\s*\|\s*([^|]+)\|", agenda, re.M):
        if title and title[:25] in blok.lower():
            span = (int(c) * 60 + int(d)) - (int(a) * 60 + int(b))
            if t and int(t.group(1)) > span:
                out.append(("C4", "błąd", f"ćwiczenie trwa {t.group(1)} min, a blok agendy {span} min"))
            break
    else:
        if title:
            out.append(("C4", "uwaga", "nie znaleziono bloku agendy z tytułem ćwiczenia (sprawdź ręcznie)"))
    if not re.search(r"(?i)klucz|test(owane|u)?\b.*\d{1,2}\.\d{1,2}\.\d{4}|\d{4}-\d{2}-\d{2}", md):
        out.append(("C6", "uwaga", "brak klucza albo zapisu testu z datą"))
    if len(re.sub(r"\W", "", get(secs, "Plan B") or "")) < 15:
        out.append(("C7", "błąd", "plan B pusty"))
    if len(re.sub(r"\W", "", get(secs, "Pomiar") or "")) < 15:
        out.append(("C8", "uwaga", "pomiar pusty"))
    instr = get(secs, "Instrukcja dla uczestnika") or ""
    steps = re.findall(r"^\s*\d+\.\s+(.*)$", instr, re.M)
    if not steps:
        out.append(("U3", "błąd", "instrukcja bez numerowanych kroków"))
    if len(steps) > 7:
        out.append(("U3", "uwaga", f"{len(steps)} kroków (zalecane najwyżej 7)"))
    for i, s in enumerate(steps, 1):
        if len(re.findall(r"\w+", s)) > 30:
            out.append(("U3", "uwaga", f"krok {i} ma ponad 30 słów"))
    return out


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    target = Path(argv[0])
    files = sorted(target.glob("cwiczenia/cw-*.md")) if target.is_dir() else [Path(x) for x in argv]
    errors = 0
    for ex in files:
        konspekt = (ex.parent.parent / "README.md").read_text(encoding="utf-8")
        res = check(ex, konspekt)
        print(f"\n## {ex}\n" + ("Bez uwag." if not res else ""))
        for k, o, opis in res:
            print(f"- [{k}] {o}: {opis}")
            errors += o == "błąd"
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
