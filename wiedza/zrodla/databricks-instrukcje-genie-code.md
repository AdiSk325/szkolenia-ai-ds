---
id: "databricks-instrukcje-genie-code"
tytul: "Customize Genie Code with instructions"
autor: "Databricks"
data: "bez daty"
link: "https://docs.databricks.com/aws/en/genie-code/instructions"
rodzaj: "dokumentacja"
sila: "mocna"
tematy: "skille, data-science"
jezyk: "EN"
dostep: "odczyt strony (streszczenie narzędzia, nie pełny tekst)"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-01-22"
surowka: ""
---

# Customize Genie Code with instructions

## Co mówi

- Stałe zasady użytkownika zapisuje się w `.assistant_instructions.md`, a wspólne w `.assistant_workspace_instructions.md` (tylko administrator). Limit to 20 000 znaków na plik.
- Genie Code sam znajduje też `AGENTS.md` i `CLAUDE.md`: idzie w górę folderów od otwartego notebooka.
- Wspólne zasady mają zwykle pierwszeństwo przed własnymi.

## Czego nie mówi

- Nie porównuje instrukcji ze skillami. Robi to strona o skillach: instrukcje działają zawsze, skille tylko wtedy, gdy pasują.
