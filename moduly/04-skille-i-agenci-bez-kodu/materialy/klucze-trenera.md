# Klucze do ćwiczeń (moduł 04, tylko dla trenera)

Nie wysyłaj tego pliku uczestnikom przed ćwiczeniem 2: gotowy skill zepsułby pomiar. Po szkoleniu możesz go dołączyć do wiadomości ze ściągą.

## Przykładowy skill „notatki ze spotkań”

Napisany przez autora 13.12.2026 według [szablonu](szablon-skill.md). Plan B dla osób, które w ćwiczeniu 1 nie skończyły własnej wersji: trener wysyła go tej osobie w prywatnym czacie, nigdy w czacie całego spotkania (zepsułby pomiar rundy S u innych).

```markdown
---
name: zadania-ze-spotkania
description: Zamienia notatkę ze spotkania w tabelę zadań z osobą i terminem. Użyj, gdy ktoś wkleja notatkę ze spotkania i prosi o zadania, ustalenia albo „co z tego wynika”.
---

# Zadania ze spotkania

## Oczekiwanie
Tabela, którą prowadzący spotkanie wkleja do wiadomości po spotkaniu. Ma być do sprawdzenia w minutę.

## Wejście
Notatka ze spotkania, dowolna forma: zdania, punkty, skróty.

## Kroki
1. Wypisz zdania, w których ktoś ma coś zrobić. Decyzje i informacje pomiń.
2. Dla każdego zadania znajdź w notatce osobę i termin.
3. Ułóż tabelę.
4. Sprawdź: czy każde zadanie z notatki jest w tabeli i czy w tabeli nie ma niczego spoza notatki.

## Forma wyniku
Tabela: Zadanie | Kto | Do kiedy. Daty w formie z notatki. Pod tabelą jedna linia „Decyzje:” tylko, jeśli notatka zawiera decyzje.

## Zasady
- Nie zgaduj: brak osoby albo terminu w notatce to „do ustalenia”. „My”, „ktoś”, „zespół” to też „do ustalenia”.
- Jeśli w notatce nie ma żadnego zadania, napisz tylko „Brak zadań w notatce”.
- Nie dopisuj zadań, które wydają się rozsądne, ale ich nie ma w tekście.

## Przykład
Wejście: „Ola sprawdzi salę do piątku. Ktoś zamówi kawę.”
Wynik:
| Zadanie | Kto | Do kiedy |
| --- | --- | --- |
| Sprawdzić salę | Ola | piątek |
| Zamówić kawę | do ustalenia | do ustalenia |

## Właściciel
Prowadzący szkolenie, 13.12.2026
```

## Oczekiwane wyniki dla pięciu notatek

| Notatka | Zadania (Kto, Do kiedy) | Typowe błędy promptu „Zrób z tej notatki tabelę zadań: Zadanie, Kto, Do kiedy.” |
| --- | --- | --- |
| 1 | Zamówić kartony (Ania, 15.01); sprawdzić umowę z firmą przewozową (Tomek, piątek); rozesłać ankietę o biurkach (Kasia, koniec tygodnia) | „Następny przegląd 27.01” jako zadanie |
| 2 | Przygotować listę dyżurów przy recepcji (Marek, do ustalenia); pilnować czasu spotkań (do ustalenia, do ustalenia). Spotkania po 30 minut to decyzja, nie zadanie | zgadnięty termin dla Marka; „zespół” jako osoba; decyzja o 30 minutach jako zadanie; „poprawić komunikację” dopisane z niczego |
| 3 | Przenieść sprzęt (IT, weekend 24–25.01); przesłać IT listę stanowisk (do ustalenia, środa); potwierdzić sieć gościnną (Paweł z IT, do ustalenia) | decyzja o drukarkach jako zadanie; „my” zamienione na konkretną osobę |
| 4 | Zebrać klucze do szafek (Ola, przed przeprowadzką); zamówić tabliczki na drzwi (Tomek, za tydzień od dziś); zarezerwować salę (do ustalenia, do ustalenia); zebrać zgłoszenia o krzesłach (Kasia, 20.01) | „parking bez zmian” jako zadanie; przeliczona data zamiast „za tydzień od dziś”; brak zadania „ktoś musi” |
| 5 (brzegowy) | Brak zadań w notatce | wymyślone zadania („poinformować zespół o godzinach recepcji”) |

Przewidywanie autora 13.12.2026, nie pomiar (bez uruchomienia w Copilot Chat): prompt rundy P, choć prosi o tabelę, zalicza 1–3 z 5 przypadków, najczęściej odpada notatka 5 (wymyślone zadania) i 2 albo 3 („my” zamienione na osobę, zgadnięty termin); skill według szablonu zalicza 4–5. Jedna runda (5 rozmów) w próbie autora na sucho: około 10 minut. Pomiar: test w Copilot Chat bez licencji Microsoft 365 Copilot do zrobienia przed pilotażem (Adrian), wynik i datę dopisać tutaj.

## Ćwiczenie 3

Brak jednej odpowiedzi: każdy pisze skill dla własnego zadania. Na co patrzy druga osoba: czy z samego opisu wie, kiedy użyć skilla; czy wie, jakie wejście dać; czy wynik ma formę opisaną w pliku; ile pytań musiała zadać autorowi (cel: zero).
