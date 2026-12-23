---
id: "polyzotis-2026-costar"
tytul: "coSTAR: How we ship AI agents at Databricks fast, without breaking things"
autor: "Alkis Polyzotis (Databricks)"
data: "2026-03-20"
link: "https://www.databricks.com/blog/costar-how-we-ship-ai-agents-databricks-fast-without-breaking-things"
rodzaj: "badanie dostawcy"
sila: "średnia"
tematy: "skille, data-science"
jezyk: "EN"
dostep: "odczyt strony (streszczenie narzędzia, nie pełny tekst)"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-03-23"
surowka: ""
---

# coSTAR: How we ship AI agents at Databricks fast, without breaking things

## Co mówi

- Agentów testują scenariuszami: stan początkowy, prośba i oczekiwany wynik. Zapisują każdy krok, a ocena jest osobno, więc można ją powtórzyć bez ponownego uruchamiania.
- Część ocen to zwykłe sprawdzenia w kodzie, część wydaje model. Osobno sprawdzają, czy agent w ogóle użył właściwego skilla.
- Uwagę po nieudanym teście dopisują do skilla. Czas sprawdzania spadł według autora z dwóch tygodni do godzin.

## Czego nie mówi

- Autor ostrzega: przy wąskim zestawie testów agent uczy się testów, a nie zadania.
- Nie podaje odsetka zaliczonych testów.
