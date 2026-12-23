---
id: "mlflow-2026-testowanie-skilli"
tytul: "Testing and Refining Claude Code Skills with MLflow"
autor: "MLflow maintainers"
data: "2026-03-23"
link: "https://www.mlflow.org/blog/evaluating-skills-mlflow"
rodzaj: "praktyk"
sila: "średnia"
tematy: "skille, data-science"
jezyk: "EN"
dostep: "odczyt strony (streszczenie narzędzia, nie pełny tekst)"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-03-23"
surowka: ""
---

# Testing and Refining Claude Code Skills with MLflow

## Co mówi

- Przebieg pracy agenta zapisuje się w MLflow, a potem ocenia sprawdzeniami w kodzie i modelem oceniającym.
- Prawdziwy przykład: agent napisał własną pętlę oceny, zamiast użyć gotowych funkcji. Pomogło dopisanie do skilla, że musi ich użyć.
- Jeśli skill przechodzi testy za pierwszym razem, testy mogą być za słabe. Kilka różnych próśb chroni przed dopasowaniem do jednej.

## Czego nie mówi

- Nie podaje zbiorczych wyników.
- Wymaga klucza do modelu oceniającego, co w firmie może być przeszkodą.
