# Ćwiczenie 1: Pierwszy skill w repo

| | |
| --- | --- |
| Moduł | [07. Budowa własnych agentów i zestawów skilli](../README.md) |
| Czas | 40 min |
| Forma | indywidualnie |
| Sprawdza cel | 2: napisać skill (`SKILL.md` + skrypt) i agenta z ograniczonym zestawem narzędzi |
| Potrzebne | repo ćwiczeniowe lub zespołu, dokumentacja skilli |

## Instrukcja dla uczestnika

1. Wybierz procedurę zespołu (np. przygotowanie release notes, przegląd PR, opis zmiany w danych).
2. Utwórz folder skilla z `SKILL.md`: nazwa, opis kiedy użyć, kroki, przykłady.
3. Dodaj skrypt pomocniczy, jeśli krok jest mechaniczny.
4. Sprawdź, czy agent sam wczytuje skill przy pasującym zadaniu.

## Kryteria sukcesu

- [ ] Agent użył skilla bez wskazania go wprost
- [ ] Opis skilla mówi, kiedy go użyć

## Przebieg dla trenera

- **Przygotowanie:** Przykładowy skill (folder z `SKILL.md` i skryptem) w repo ćwiczeniowym; dokumentacja skilli w VS Code.
- **Na start:** „Opis skilla decyduje, czy agent go użyje. Piszemy go jak dla nowego członka zespołu.”
- **W trakcie:** Najczęstszy błąd: za ogólny opis. Test: czy agent sam wczytał skill przy pasującym zadaniu?
- **Omówienie:** Pokaz 2 skilli, które zostały wczytane bez wskazania, i 1, który nie został. Co różni ich opisy?

## Pomiar

Odsetek skilli wczytanych automatycznie przy teście.

## Plan B

Agent nie obsługuje skilli: skill jako plik instrukcji wskazywany ręcznie.

## Pytania otwarte

- [ ] Materiały z pola „Potrzebne” przygotowane i sprawdzone na aktualnej wersji narzędzia
