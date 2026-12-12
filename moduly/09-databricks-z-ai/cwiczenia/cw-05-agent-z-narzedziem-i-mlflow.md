# Ćwiczenie 5: Agent z narzędziem i ewaluacja w MLflow

| | |
| --- | --- |
| Moduł | [09. Databricks z AI](../README.md) |
| Czas | 35 min |
| Forma | indywidualnie |
| Sprawdza cel | 6: zbudować prostego agenta z narzędziem (funkcja w Unity Catalog) i ocenić go w MLflow |
| Potrzebne | workspace z Model Serving i MLflow, szablon agenta |

## Instrukcja dla uczestnika

1. Zdefiniuj funkcję w Unity Catalog jako narzędzie (np. zwraca KPI dla regionu).
2. Zbuduj prostego agenta, który z niej korzysta (Agent Bricks lub szablon kodu).
3. Przygotuj 10 pytań z oczekiwanymi odpowiedziami i uruchom ewaluację w MLflow.
4. Obejrzyj ślad (trace) jednej błędnej odpowiedzi i popraw jedną rzecz.

## Kryteria sukcesu

- [ ] Jest wynik ewaluacji przed i po poprawce
- [ ] Umiesz pokazać ślad wywołania narzędzia

## Przebieg dla trenera

- **Przygotowanie:** Szablon agenta, funkcja w Unity Catalog jako narzędzie, 10 pytań z oczekiwanymi odpowiedziami, MLflow z włączonym tracingiem.
- **Na start:** „Ślad wywołania pokazuje, co agent naprawdę zrobił. Ewaluacja mówi, jak często robi to dobrze.”
- **W trakcie:** Pomagaj czytać ślad: które narzędzie, z jakimi argumentami, z jakim wynikiem.
- **Omówienie:** Wynik ewaluacji przed i po poprawce. Pytanie: „Gdzie był błąd: w narzędziu, instrukcji czy danych?”

## Pomiar

Liczba agentów z ewaluacją przed i po.

## Plan B

Agent Bricks niedostępny: szablon kodu z frameworkiem agentowym i MLflow.

## Pytania otwarte

- [ ] Materiały z pola „Potrzebne” przygotowane i sprawdzone na aktualnej wersji narzędzia
