---
id: "databricks-skille-genie-code"
tytul: "Extend Genie Code with agent skills"
autor: "Databricks"
data: "2026-12-10"
link: "https://docs.databricks.com/aws/en/genie-code/skills"
rodzaj: "dokumentacja"
sila: "mocna"
tematy: "skille, data-science"
jezyk: "EN"
dostep: "odczyt strony (streszczenie narzędzia, nie pełny tekst)"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-01-22"
surowka: ""
---

# Extend Genie Code with agent skills

## Co mówi

- Asystent w Databricks (Genie Code) czyta skille w tym samym otwartym formacie co VS Code. Wczytuje je sam, gdy prośba pasuje do opisu, albo po wpisaniu `@` i nazwy.
- Wspólne skille leżą w `/Workspace/.assistant/skills/` i zakłada je administrator. Własne leżą w `/Users/{username}/.assistant/skills/`. Można też wskazać inny folder, np. z repozytorium Git, bez przenoszenia plików (ustawienie na osobę). Wskazuje się folder nadrzędny, a nie sam folder skilla.
- Skill można opisać w czacie, wgrać z komputera albo założyć ręcznie. Wgranie wspólnego skilla o istniejącej nazwie zastępuje go wszystkim.
- Zalecenia: jeden skill na jedno zadanie, konkretne przykłady, wskazówki w Markdownie, a powtarzalne czynności w skryptach, wersje w Git. Przykład `ml-workflows` z [wersji dla Azure](https://learn.microsoft.com/en-us/azure/databricks/genie-code/skills) ma SKILL.md, opis wzorców treningu i `scripts/model-deploy.py`.
- Zmiana działa dopiero w nowej rozmowie.

## Czego nie mówi

- Nie mówi, czy funkcja jest włączona w danym środowisku firmowym.
- Nie podaje pełnego przykładu SKILL.md do analizy danych.
