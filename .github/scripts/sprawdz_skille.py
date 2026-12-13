#!/usr/bin/env python3
"""Kontrola skilli projektu (uruchamiana w CI i lokalnie).

1. .claude/skills wskazuje na .agents/skills (jedno źródło skilli dla wszystkich narzędzi).
2. Każdy skill: nazwa katalogu = name, opis do 1024 znaków, SKILL.md do 500 linii,
   tylko pola frontmatter ze specyfikacji Agent Skills (walidację robi też `agentskills validate`).
3. Linki względne w SKILL.md i references/ prowadzą do istniejących plików.
4. evals/evals.json jest poprawnym JSON-em z polem skill_name zgodnym z nazwą.

Użycie: python .github/scripts/sprawdz_skille.py   (z katalogu głównego repo)
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / ".agents" / "skills"
ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
errors = []

link = ROOT / ".claude" / "skills"
if not link.is_symlink() or link.resolve() != SKILLS.resolve():
    errors.append(".claude/skills nie jest dowiązaniem do ../.agents/skills (na Windows: git config core.symlinks true)")

for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
    md = d / "SKILL.md"
    if not md.exists():
        errors.append(f"{d.name}: brak SKILL.md")
        continue
    text = md.read_text(encoding="utf-8")
    fm = yaml.safe_load(text.split("---")[1])
    if fm.get("name") != d.name:
        errors.append(f"{d.name}: name „{fm.get('name')}” różni się od katalogu")
    if not 1 <= len(fm.get("description", "")) <= 1024:
        errors.append(f"{d.name}: opis pusty albo dłuższy niż 1024 znaki")
    if extra := set(fm) - ALLOWED:
        errors.append(f"{d.name}: pola spoza specyfikacji: {sorted(extra)}")
    if len(text.splitlines()) > 500:
        errors.append(f"{d.name}: SKILL.md ma ponad 500 linii")
    for f in [md, *sorted((d / "references").glob("*.md"))]:
        for target in LINK.findall(f.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            path = target.split("#")[0]
            if not (f.parent / path).exists():
                errors.append(f"{f.relative_to(ROOT)}: martwy link {target}")
    ev = d / "evals" / "evals.json"
    if ev.exists():
        try:
            if json.loads(ev.read_text(encoding="utf-8")).get("skill_name") != d.name:
                errors.append(f"{d.name}: evals.json ma inne skill_name")
        except json.JSONDecodeError as e:
            errors.append(f"{d.name}: evals.json niepoprawny ({e})")
    else:
        errors.append(f"{d.name}: brak evals/evals.json")

for e in errors:
    print("BŁĄD:", e)
print(f"Sprawdzono skille: {len(list(SKILLS.glob('*/SKILL.md')))}, błędów: {len(errors)}")
sys.exit(1 if errors else 0)
