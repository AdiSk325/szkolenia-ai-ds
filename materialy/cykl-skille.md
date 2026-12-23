# Skille: podział na materiały

Status: **podział zaakceptowany przez Adriana** (23.12.2026). [003](003-czym-jest-skill/karta.md): gotowy. Następny jest manual [006](006-zbuduj-skill-do-analizy/karta.md), o który Adrian poprosił 23.12; 005 powstanie po nim i skorzysta z tego samego folderu. Podstawa: [strona tematu](../wiedza/tematy/skille.md).

Temat dzielimy według pytania, z którym ktoś przychodzi, a nie według budowy skilla. Każdy materiał działa osobno i kończy się czymś do użycia.

| Kolejność | Pytanie | Dla kogo | Czytelnik wychodzi z | Proponowana forma |
| --- | --- | --- | --- | --- |
| 1 (nr 003) | Czym jest skill, skoro mam już prompty, pliki i narzędzia? | Wszyscy, także nietechniczni | Decyzją dla jednego własnego zadania: prompt, stała instrukcja, skrypt czy skill | Strona, na której jeden prawdziwy skill rozkładamy na części, oraz krótko o zmianie roli: AI przechodzi przez kroki, człowiek wnosi wiedzę, decyduje i sprawdza |
| 3 (nr 005) | Mam dobry notebook i moduł z funkcjami. Co mi da skill? | Data science, analitycy | Podziałem własnego notebooka: co do skryptu, co do instrukcji, co usunąć | Porównanie: to samo zadanie z notebookiem w czacie i ze skillem, z naszym pomiarem |
| 2 (nr 006) | Jak krok po kroku zbudować skill do analizy, którą powtarzam? | Data science z VS Code lub Databricks | Działającym skillem we własnym repo | Samouczek z gotowym folderem do pobrania: dane, notebook na start, skrypty, SKILL.md |
| 4 (nr 007) | Skąd wiem, że skill działa, i kto o niego dba? | Autorzy skilli i zespoły | Trzema przypadkami testowymi i zasadami opieki nad skillem | Lista kontrolna z przykładem testu ze skillem i bez niego |

Numer 004 ma osobny materiał o przejściu od pisania kodu do pracy z agentami.

## Wspólny przykład dla 005, 006 i 007

Publiczny zbiór [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) (45 211 rekordów kampanii telefonicznych banku, licencja CC BY 4.0) i pytanie: kto założy lokatę?

Ma prawdziwą pułapkę. Kolumna `duration`, czyli długość rozmowy, świetnie przewiduje wynik, ale przed telefonem nikt jej nie zna. [Opis zbioru](https://rdrr.io/cran/nlpred/man/bank.html) radzi ją usunąć, jeśli model ma być realistyczny. Notebook, w którym ktoś ją po cichu usunął, nie tłumaczy dlaczego. Skill tłumaczy i każe sprawdzić to samo w nowych danych.

Na tym widać podział, o który chodzi:

| Sztywne (skrypt i wymagania) | Swobodne (decyzja agenta i człowieka) |
| --- | --- |
| Sprawdzenie kolumn i typów | Które segmenty warto obejrzeć |
| Podział na zbiór uczący i testowy | Jakie hipotezy postawić |
| Sposób liczenia miary | Jakie cechy zbudować |
| Lista cech niedostępnych w chwili decyzji | Jak opowiedzieć wynik biznesowi |

**Sprawdzone 23.12:** mocny agent sam rozpoznaje pułapki w tym zbiorze ([próby](006-zbuduj-skill-do-analizy/proby/README.md)). Przykład pokazuje więc, kto i kiedy decyduje, a nie że agent bez skilla się pomyli. Materiał 005 powinien z tego wyjść.

## Zmiana roli: wątek całej serii

Notebooki, skrypty i procedury zostają. Człowiek oddaje powtarzalne przechodzenie przez kroki, a sam wnosi wiedzę, odpowiada na pytania agenta i sprawdza wynik (Adrian, 23.12.2026).

- **003:** sama zasada na prostym przykładzie.
- **005:** ta sama analiza rozpisana na trzy role: co robi skrypt, co agent, a przy których decyzjach zatrzymuje się i pyta analityka.
- **006:** te miejsca zatrzymania wpisujemy do budowanego skilla.

## Dlaczego taka kolejność

- Pierwszy materiał usuwa zamieszanie między skillem a narzędziem. Bez niego pozostałe trzeba by zaczynać od definicji.
- Manual idzie drugi, bo daje działający skill i folder z przykładem. Pierwszy krok, praca bez skilla, zapowiada porównanie.
- Porównanie odpowiada na pytanie, które naprawdę pada. Uczciwie powie też, kiedy skill się nie opłaca, a pomiar zrobimy na gotowym folderze.
- Czwarty jest potrzebny, bo badania pokazują, że wiele skilli nic nie daje, a pozostałe się starzeją.

## Inne możliwości

- **Trzy materiały:** test z czwartego trafia do samouczka, a opieka nad skillem do krótkiej ramki. Szybciej, ale samouczek będzie długi, a kierownik zespołu nie znajdzie strony dla siebie.
- **Najpierw data science:** zaczynamy od materiału 005 z krótką definicją na początku. Dobre, jeśli pytania od zespołów są pilne. Osoby nietechniczne poczekają.
