# Karta materiału 006: zbuduj własny skill do analizy

Status: **forma wybrana: manual, w którym wywiad prowadzi agent** (Adrian, 2026-12-23). [Scenariusz](scenariusz.md) zaakceptowany, [strona](artefakt/index.html) gotowa do testu w VS Code. [Folder z przykładem](folder/) i [próby](proby/README.md) są gotowe. Część [serii o skillach](../cykl-skille.md). Osobny manual, nie dodatek do 003.

| | |
| --- | --- |
| Pytanie | Jak krok po kroku zbudować skill do analizy, którą powtarzam? |
| Odbiorca | Data science i analitycy pracujący w VS Code z Copilotem (przyjęliśmy, że „Code” to VS Code), z przejściem do Databricks |
| Po materiale czytelnik | ma w swoim repozytorium działający skill, sprawdzony na nowych danych |
| Wiedza | [Skille](../../wiedza/tematy/skille.md), [Databricks o skillach](../../wiedza/tematy/skille-databricks.md) |
| Poza zakresem | Czym jest skill (003), porównanie z samym notebookiem (005), stała opieka i testy (007) |

## Droga czytelnika

Startuje z gotowym folderem: dane, zwykły notebook i kilka funkcji. Po każdym kroku ma coś, co działa.

| Krok | Co robi | Co sprawdza, zanim pójdzie dalej |
| --- | --- | --- |
| 1. Bez skilla | Prosi agenta o dostosowanie notebooka do nowych danych | Wypisuje, co agent założył po cichu |
| 2. Podział | Dzieli notebook: co do skryptu, co do instrukcji, co usunąć | Każdy fragment ma jedno miejsce |
| 3. Wywiad | Agent pyta o decyzje, pułapki i znak dobrego wyniku | Są odpowiedzi, których nie było w kodzie |
| 4. Pierwszy SKILL.md | Zakłada skill w VS Code | Widać go po wpisaniu `/` |
| 5. Sztywne kroki | Dodaje skrypty: sprawdzenie kolumn, podział danych, miara | Dwa uruchomienia dają ten sam wynik |
| 6. Swoboda i pytania | Zapisuje, co agent wybiera sam, a kiedy ma przerwać i zapytać | Agent pyta o kolumnę nieznaną w chwili decyzji |
| 7. Nowe dane | Powtarza zadanie z kroku 1 w nowej rozmowie | Porównuje obie listy założeń |
| 8. Databricks | Podłącza ten sam folder w Genie Code | Skill działa po wpisaniu `@` |

## Forma: manual, w którym wywiad prowadzi agent

Statyczna strona HTML z ośmioma krokami, folder do pobrania i jeden plik SKILL.md, który rośnie na oczach czytelnika. Interakcja dzieje się tam, gdzie praca: czytelnik kopiuje polecenie, a agent w VS Code zadaje mu pytania i zapisuje odpowiedzi do pliku. Miejsca na zrzuty ekranu są opisane: co ma być widać i dlaczego.

**Dlaczego tak:** działa w Confluence bez skryptów, uczy pracy z agentem, a skill od razu trafia do repozytorium.

**Ryzyko:** wynik wywiadu zależy od modelu, więc przy każdym kroku podajemy wzorcowy fragment do porównania.

## Alternatywa: kreator w przeglądarce

Formularz z pytaniami, który składa z odpowiedzi SKILL.md i pozwala go pobrać. Bardziej interaktywny i zawsze taki sam, ale wymaga skryptu na stronie, który Confluence może zablokować. Uczy też wypełniania formularza, a nie rozmowy z agentem. Może powstać później jako dodatek.

## Co już wiemy z prób

- Mocny agent sam zauważa typowe pułapki w danych. Skill daje co innego: pytania przed pracą, ten sam pomiar i zapisane decyzje.
- Prosta reguła dorównuje modelowi, więc manual nie obiecuje lepszego wyniku.

## Co zostało

1. Adrian przechodzi drogę w swoim środowisku i zapisuje sześć zrzutów w [artefakt/zrzuty](artefakt/zrzuty/README.md).
2. Poprawki po teście. Kroku z Databricks nie sprawdzimy tutaj, bo nie mamy do niego dostępu.
