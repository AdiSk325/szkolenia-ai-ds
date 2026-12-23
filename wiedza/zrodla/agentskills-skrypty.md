---
id: "agentskills-skrypty"
tytul: "Using scripts in skills"
autor: "Agent Skills (otwarty standard)"
data: "bez daty"
link: "https://agentskills.io/skill-creation/using-scripts"
rodzaj: "dokumentacja"
sila: "średnia"
tematy: "skille"
jezyk: "EN"
dostep: "pełny tekst strony"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-01-22"
surowka: ""
---

# Using scripts in skills

## Co mówi

- Skrypt dla agenta nie zadaje pytań w trakcie działania, ma `--help`, jasno mówi, co poszło źle, i zwraca dane w stałym formacie.
- Skrypt Pythona może mieć zależności zapisane w sobie (PEP 723) i działać jednym poleceniem `uv run`.
- Długi wynik lepiej skrócić albo zapisać do pliku, bo agent może dostać go obciętego.

## Czego nie mówi

- Nie mówi o notebookach. Przejście z notebooka do skryptu trzeba pokazać samemu.
