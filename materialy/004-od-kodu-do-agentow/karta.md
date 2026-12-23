# Karta materiału 004: od pisania kodu do agentów

Status: **wiedza zebrana, forma do decyzji**

| | |
| --- | --- |
| Pytanie | Mam agenta w VS Code. Jak zlecić mu pierwsze zadanie i nie stracić kontroli nad kodem? |
| Odbiorca | Osoby, które piszą kod (programiści, analitycy, data scientist) i mają GitHub Copilota w VS Code, ale używają go głównie do podpowiedzi albo czatu |
| Po materiale czytelnik | rozpoznaje, na którym z czterech etapów pracuje, zleca agentowi jedno małe zadanie we własnym repo i znajduje w diffie decyzję, której nie zlecił |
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

## Proponowana forma: jedno zadanie, cztery etapy

Strona prowadzi jedno prawdziwe zadanie przez cztery etapy ArjanCodes. Na każdym widać to samo: co robi człowiek, co robi AI i co trzeba sprawdzić.

**Zadanie:** funkcja, która przelicza kwotę w euro na złote po kursie NBP z podanego dnia. Haczyk: dla dnia bez tabeli kursów [API NBP zwraca 404](../../wiedza/zrodla/nbp-api-kursy.md). Wziąć kurs z poprzedniego dnia, z następnego czy zgłosić błąd? Jeśli tego nie napiszesz, agent może zdecydować za Ciebie.

1. Film, po którym widzowie odchodzili z kanału: o co poszło.
2. Cztery etapy na jednym zadaniu.
3. Decyzja ukryta w diffie: znajdź ją, zanim odsłonisz odpowiedź.
4. Pierwsze zlecenie we własnym repo: mały zakres, zapis w Git, ręczne zgody, plan, diff, testy.
5. Kiedy zostać przy ręcznej edycji.
6. Pytanie do komentarza: „Jaką decyzję podjął za Ciebie agent?”.

**Dlaczego tak:** czytelnik widzi zmianę roli na kodzie, a nie w opowieści o trendach. Przykład jest z finansów, na publicznych danych i sprawdza się w kilka minut.

**Ryzyko:** nie wiemy jeszcze, co agent naprawdę zrobi z dniem bez kursu. Przed scenariuszem uruchomimy zadanie kilka razy i pokażemy prawdziwy wynik. Jeśli agent sam zapyta o ten przypadek, haczyk trzeba będzie zmienić.

## Alternatywa: test „Na którym etapie jesteś?”

Osiem krótkich sytuacji z pracy nad kodem, na końcu wskazany etap i jeden następny krok. Szybszy i dobry do dyskusji w zespole, ale mniej uczy samej pracy z agentem. Wymaga skryptu, więc w Confluence może nie działać.

## Czego jeszcze potrzebujemy

- Decyzji o formie.
- Kilku prób zadania z agentem i zapisu wyników.
- Otwarcia na żywo stron VS Code znanych z kopii.
