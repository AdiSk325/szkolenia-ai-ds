---
id: "databricks-skille-dla-agentow"
tytul: "Agent skills for AI coding assistants"
autor: "Databricks"
data: "bez daty"
link: "https://docs.databricks.com/aws/en/agent-skills/"
rodzaj: "dokumentacja"
sila: "mocna"
tematy: "skille, data-science"
jezyk: "EN"
dostep: "odczyt strony (streszczenie narzędzia, nie pełny tekst)"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-01-22"
surowka: ""
---

# Agent skills for AI coding assistants

## Co mówi

- To druga rzecz o podobnej nazwie: gotowe skille od Databricks dla agentów poza platformą (Claude Code, GitHub Copilot, Cursor i inne). Uczą obsługi Databricks: zadań, potoków, Unity Catalog, MLflow, trenowania modeli.
- Instalacja przez Databricks CLI: `databricks aitools install`, a tylko dla projektu z `--scope project`. Można wybrać pojedyncze skille.
- [Lista w dokumentacji dla programistów](https://developers.databricks.com/docs/tools/ai-tools/agent-skills) ma około 40 pozycji, w tym `databricks-ml-training` i `databricks-mlflow-evaluation`.
- Po zgodzie na automatyczną instalację narzędzie samo instaluje i aktualizuje skille po zmianie wersji CLI.
- Starszy zestaw AI Dev Kit jest wycofywany na rzecz tych skilli.
- Skille nie dają dostępu do danych. Serwery MCP konfiguruje się osobno.

## Czego nie mówi

- Nie podaje pomiaru, czy te skille poprawiają wynik.
- Nie zastępuje skilla z wiedzą o Waszych danych i decyzjach.
