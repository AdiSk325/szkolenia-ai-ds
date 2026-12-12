# Ćwiczenie 2: Agent z ograniczonymi narzędziami

| | |
| --- | --- |
| Moduł | [07. Budowa własnych agentów i zestawów skilli](../README.md) |
| Czas | 40 min |
| Forma | indywidualnie |
| Sprawdza cel | 2: napisać skill (`SKILL.md` + skrypt) i agenta z ograniczonym zestawem narzędzi |
| Potrzebne | repo z przykładowymi zmianami |

## Instrukcja dla uczestnika

1. Zdefiniuj agenta (np. recenzent) z rolą, instrukcjami i listą dozwolonych narzędzi (tylko odczyt).
2. Uruchom go na 3 PR-ach lub zmianach.
3. Sprawdź, czy próbował czegoś spoza listy narzędzi.

## Kryteria sukcesu

- [ ] Agent działa tylko w zakresie dozwolonych narzędzi
- [ ] Wynik jest zgodny ze standardem zespołu w 2 z 3 przypadków

## Przebieg dla trenera

- **Przygotowanie:** 3 przykładowe PR-y lub zmiany do przeglądu; standard przeglądu zespołu jako plik.
- **Na start:** „Najbezpieczniejszy agent to ten, który ma tylko narzędzia potrzebne do zadania.”
- **W trakcie:** Sprawdzaj w logach, czy agent próbował narzędzi spoza listy.
- **Omówienie:** Porównanie wyników recenzenta-agenta ze standardem. Pytanie: „Czego agent nie widzi, a człowiek tak?”

## Pomiar

Zgodność ze standardem w X z 3 przypadków.

## Plan B

Brak custom agents: rola i ograniczenia w instrukcji, narzędzia wyłączone ręcznie.

## Pytania otwarte

- [ ] Materiały z pola „Potrzebne” przygotowane i sprawdzone na aktualnej wersji narzędzia
