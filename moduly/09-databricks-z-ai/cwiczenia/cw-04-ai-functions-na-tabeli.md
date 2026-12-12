# Ćwiczenie 4: AI Functions na tabeli i ocena próbki

| | |
| --- | --- |
| Moduł | [09. Databricks z AI](../README.md) |
| Czas | 40 min |
| Forma | indywidualnie |
| Sprawdza cel | 5: użyć funkcji AI w SQL na tabeli i ocenić jakość na próbce |
| Potrzebne | tabela z syntetycznymi tekstami, budżet na zużycie |

## Instrukcja dla uczestnika

1. Na tabeli z tekstami (np. syntetyczne zgłoszenia) użyj funkcji AI w SQL do klasyfikacji i ekstrakcji.
2. Wylosuj 30 wierszy i oceń ręcznie. Policz trafność.
3. Oszacuj koszt dla pełnej tabeli.

## Kryteria sukcesu

- [ ] Masz trafność na próbce i szacunek kosztu
- [ ] Wiesz, czy wynik nadaje się do użycia

## Przebieg dla trenera

- **Przygotowanie:** Tabela z syntetycznymi tekstami (np. zgłoszenia), klucz poprawnych etykiet dla próbki, budżet na zużycie.
- **Na start:** „Model w SQL na milionie wierszy to milion zapytań. Najpierw próbka i koszt.”
- **W trakcie:** Pilnuj, żeby uruchamiać na próbce, nie na całej tabeli.
- **Omówienie:** Trafność na próbce i szacunek kosztu. Decyzja: używamy czy nie?

## Pomiar

Trafność i koszt na 1000 wierszy, zapisane dla kolejnych edycji.

## Plan B

Limit budżetu: 100 wierszy zamiast pełnej tabeli.

## Pytania otwarte

- [ ] Materiały z pola „Potrzebne” przygotowane i sprawdzone na aktualnej wersji narzędzia
