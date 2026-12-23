# Karta materiału 004: od pisania kodu do agentów

Status: **forma wybrana: jedno zadanie, cztery etapy** (Adrian, 2026-12-23). [Scenariusz](scenariusz.md) zaakceptowany, [strona](artefakt/index.html) i [ściąga](artefakt/sciaga.html) gotowe do odbioru

| | |
| --- | --- |
| Pytanie | Mam agenta w VS Code. Jak zlecić mu pierwsze zadanie i nie stracić kontroli nad kodem? |
| Odbiorca | Osoby, które piszą kod (programiści, analitycy, data scientist) i mają GitHub Copilota w VS Code, ale używają go głównie do podpowiedzi albo czatu |
| Po materiale czytelnik | rozpoznaje, na którym z czterech etapów pracuje, buduje z agentem dashboard kursów walut z API NBP i znajduje w wyniku decyzję, której nie zlecił |
| Wiedza | [Strona tematu: agenci kodujący](../../wiedza/tematy/agenci-kodujacy.md) |
| Poza zakresem | Wybór narzędzia (T3 Code, Cursor, Claude Code), budowa skilli, praca wielu agentów |

## Podział dużego tematu

| Część | Pytanie |
| --- | --- |
| **1. Zajawka (ten materiał)** | Co się zmienia i jak bezpiecznie zlecić pierwsze zadanie? |
| 2. Zlecenie | Jak opisać zadanie i plan, żeby agent nie zgadywał? |
| 3. Przegląd | Jak sprawdzić kod, którego nie pisałem? |
| 4. Wielu agentów | Kiedy prowadzić kilka sesji naraz i na co im pozwolić? |
| 5. Rola | Jak nie stracić obrazu projektu i własnych umiejętności? |

Kolejne części powstaną dopiero, gdy trener je wybierze.

## Forma: jedno zadanie, cztery etapy

Strona prowadzi jedno prawdziwe zadanie przez cztery etapy ArjanCodes. Na każdym widać to samo: co robi człowiek, co robi AI i co trzeba sprawdzić.

**Zadanie:** funkcja, która przelicza kwotę w euro na złote po kursie NBP z podanego dnia. Haczyk: dla dnia bez tabeli kursów [API NBP zwraca 404](../../wiedza/zrodla/nbp-api-kursy.md). Wziąć kurs z poprzedniego dnia, z następnego czy zgłosić błąd? Jeśli tego nie napiszesz, agent może zdecydować za Ciebie.

1. Film, po którym widzowie odchodzili z kanału: o co poszło.
2. Cztery etapy na jednym zadaniu.
3. Decyzja ukryta w diffie: znajdź ją, zanim odsłonisz odpowiedź.
4. Pierwsze zlecenie: dashboard kursów walut w jednym pliku HTML, sprawdzony na znanych liczbach. Wybór Adriana, 2026-12-23.
5. Kiedy zostać przy ręcznej edycji.
6. Pytanie do komentarza: „Jaką decyzję podjął za Ciebie agent?”.

**Dlaczego tak:** czytelnik widzi zmianę roli na kodzie, a nie w opowieści o trendach. Przykład jest z finansów, na publicznych danych i sprawdza się w kilka minut.

**Co pokazały próby:** agent nie podstawił po cichu kursu z innego dnia. Zgłosił błąd i napisał o tym w raporcie. Haczyk przesunął się więc z „agent ukrył decyzję” na „nowa reguła tworzy nową lukę”. Zapis: [proby.md](proby.md).

## Odrzucona alternatywa: test „Na którym etapie jesteś?”

Osiem krótkich sytuacji z pracy nad kodem, na końcu wskazany etap i jeden następny krok. Szybszy i dobry do dyskusji w zespole, ale mniej uczy samej pracy z agentem. Wymaga skryptu, więc w Confluence może nie działać.

## Czego jeszcze potrzebujemy

- Powtórzenia zadania w VS Code z Copilotem i z prawdziwym API. Nasze próby zrobił agent Claude na udawanych odpowiedziach NBP.
- Próby na 2–3 osobach, które piszą kod.
