---
id: "agentskills-specyfikacja"
tytul: "Agent Skills: Specification"
autor: "Agent Skills (otwarty standard)"
data: "bez daty"
link: "https://agentskills.io/specification"
rodzaj: "dokumentacja"
sila: "mocna"
tematy: "skille"
jezyk: "EN"
dostep: "pełny tekst strony"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-01-22"
surowka: ""
---

# Agent Skills: Specification

## Co mówi

- Skill to folder. Obowiązkowy jest tylko plik SKILL.md z polami `name` (do 64 znaków, takie samo jak nazwa folderu) i `description` (do 1024 znaków: co robi i kiedy go użyć).
- Trzy foldery opcjonalne: `scripts/` (kod do uruchomienia), `references/` (dokumentacja do doczytania), `assets/` (szablony i dane).
- Zalecana wielkość SKILL.md: poniżej 500 linii i 5000 tokenów.

## Czego nie mówi

- Opisuje format, a nie to, czy i kiedy skill pomaga.
- Pole `allowed-tools` jest eksperymentalne, więc nie jest pewnym zabezpieczeniem.
