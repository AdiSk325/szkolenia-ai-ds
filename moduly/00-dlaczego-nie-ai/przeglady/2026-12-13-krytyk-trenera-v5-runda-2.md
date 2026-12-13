# Krytyk trenera: 00. Dlaczego (nie) AI? v5, runda 2 (2026-12-13)

Werdykt: poprowadzę po poprawkach
Bilans czasu: plan 30 min, próba 31–33 min (deficyt 1–3 min, prawie cały w ćwiczeniu; z pokazem na żywo zamiast nagrania jeszcze 1,5–2 min więcej)

Podstawa: pakiet `audyt.py --modul 00 --pakiet trener` oraz pliki, do których linkuje (`materialy/teksty-do-czatu.md`, `materialy/nagranie-v5.md`, `materialy/mail-cwiczeniowy.md`, `materialy/sciaga-00.md`, `slajdy/v5/`). Tempo mówienia: 130 słów na minutę. Notatki czytam jako scenariusz, z którego mówię mniej więcej trzy czwarte.

Ogólnie: scenariusz jest bardzo dobry do prowadzenia. Każdy slajd główny ma minutę, co powiedzieć, przejście i wariant na opóźnienie; zegar ćwiczenia jest ten sam w notatkach i w pliku ćwiczenia; teksty do czatu są gotowe do wklejenia; ryzyka mają konkretne zdania. Brakują rzeczy z przygotowania: nagranie pokazu nie istnieje, ćwiczenie nie było przetestowane w Copilot Chat, a w spisie przygotowania są tylko dwie ankiety z pięciu.

## Przygotowanie

| Co | Skąd wiem | Brakuje |
| --- | --- | --- |
| Nagranie pokazu 90 s (slajd 2) | konspekt „Przygotowanie trenera”, `materialy/nagranie-v5.md` (scenariusz) | Nagrania nie ma w `slajdy/v5/` ani w notatkach slajdu (scenariusz zapowiada tam link). Scenariusz jest dobry, ale mówi „nagrywa trener (Adrian) swoim kontem”; nie mówi, że zastępca może nagrać sam ani jak długo to trwa |
| Trzy zrzuty odpowiedzi (koniec nagrania, plan B ćwiczenia) | `nagranie-v5.md` | Brak plików |
| Copilot Chat zalogowany (plan B pokazu) | konspekt, dzień wcześniej | Nic; jasne |
| Ankieta „przed” (3 pytania) | konspekt „Pomiar”: w zaproszeniu; notatki slajdu 1: link w czacie; `teksty-do-czatu.md` blok 1: ankieta w spotkaniu | Trzy różne miejsca na tę samą ankietę; linku nie ma (pytanie otwarte). Nie ma jej w liście „Dzień wcześniej” |
| Ankiety „Próba 1” i „Próba 3” | konspekt „Dzień wcześniej”, treść odpowiedzi podana | Nic; jasne |
| Ankieta „Po który materiał sięgniesz najpierw?” | notatki slajdu 7: „pięć odpowiedzi plus żaden” | Nie wiem, jakie pięć odpowiedzi: na slajdzie i w czacie jest osiem pozycji w pięciu kategoriach. Nie ma jej w liście „Dzień wcześniej” |
| Ankieta „po” (3 pytania) | konspekt „Pomiar”, treść pytań | Nie ma jej w liście „Dzień wcześniej”; linku nie ma |
| Forma spotkania (zwykłe Teams czy town hall) | pytania otwarte | Nierozstrzygnięte. W town hallu nie ma zwykłego czatu ani ankiet w spotkaniu, więc cały przebieg oparty na wklejaniu do czatu i ankietach musi wyglądać inaczej, a materiały tego wariantu nie opisują |
| Zaproszenie z prośbą o zadanie i ankietą „przed” | konspekt | Kto je wysyła i kanał (intranet, newsletter) nierozstrzygnięte (`docs/pytania-otwarte.md`) |
| Współprowadzący powyżej 40 osób | konspekt | Kto to jest, nie wiadomo; kick-off jest otwarty dla wszystkich, więc 40+ jest realne |
| Link do zapisów na 01 | konspekt, slajd 8 | Brak (pytanie otwarte); obejście opisane: link w wiadomości po spotkaniu |
| Ściąga PDF i wiadomość po spotkaniu | konspekt, `materialy/sciaga-00.pdf` | Nic; jest |
| Teksty do czatu | `materialy/teksty-do-czatu.md` | Nic; gotowe |
| Test ćwiczenia w Copilot Chat | ćwiczenie, „Klucz” | Klucz napisany bez testu w narzędziu (C6) |
| Fakty o Copilot Chat i status Riemanna | konspekt: tydzień przed | Sprawdzone 13.12.2026; jasne, co sprawdzić |

## Próba generalna

| Czas | Blok | Mówienie (min) | Bufor | Uwaga |
| --- | --- | --- | --- | --- |
| 0:00–0:03 | Otwarcie i pokaz | 0,8 + nagranie 1,5 + pytanie 0,3 + przełączenie dźwięku 0,3 = 2,9 | +0,1 | Ciasno, ale się mieści. Bez nagrania pokaz na żywo trzech prób (wklejenie maila, trzy odpowiedzi modelu) to realnie 3–4 min: deficyt 1,5–2 min, a notatki nie mówią, co wtedy skrócić. „Za 11 minut” w notatkach: ćwiczenie zaczyna się w 10. minucie |
| 0:03–0:05 | Reguła | 0,9–1,2 | +0,8 | Jasne: co mówię, teza, przejście |
| 0:05–0:08 | Riemann | 1,6 + pytanie i odczytanie 0,7 = 2,3 | +0,7 | Najdłuższa notatka (253 słowa), ale dobrze podzielona na to, co mówię, i to, czego nie mówię. Wariant skrócony jest |
| 0:08–0:10 | Granica | 1,1 (+0,5 z pytaniem) | +0,4 | Jasne; pytanie oznaczone „tylko jeśli jest czas” |
| 0:10–0:24 | Ćwiczenie 1 | zegar 14 min, realnie 15–17 | −1 do −3 | Próba 1 w 2 min obejmuje wybór zadania, otwarcie copilot.cloud.microsoft i logowanie; próba 3 w 4 min to napisanie od zera prośby w czterech częściach przez osobę nietechniczną plus odpowiedź modelu; każda ankieta to przełączenie z przeglądarki do okna spotkania. Czas nie był sprawdzony w narzędziu (C4, C6). Skróty na przeciągnięcie są opisane (omówienie do wyniku ankiet, pominięcie próby 2) |
| 0:24–0:27 | Dalej na własną rękę | 1,2 + wklejenie 0,2 + ankieta 0,5 + wynik 0,3 = 2,2 | +0,8 | Jasne, poza treścią odpowiedzi w ankiecie |
| 0:27–0:30 | Ten tydzień | 1,0 + ankieta „po” 1,0 + wklejenie 0,3 = 2,3 | +0,7 | Jasne; zakończenie punktualne opisane |
| Razem | | 31–33 | −1 do −3 | Deficyt poniżej progu 5 min na 60, ale skupiony w jednym, nieprzetestowanym bloku |

## Trudne momenty

| Sytuacja | Co mówią materiały | Ocena |
| --- | --- | --- |
| 1. Narzędzie pada w trakcie pokazu | Łańcuch: nagranie, pokaz na żywo, slajd z trzema prośbami i dwa zdania | Dobrze opisane, ale pierwsze ogniwo (nagranie) nie istnieje, więc jutro zaczynam od pokazu na żywo, który miał być planem B |
| 5. Połowa uczestników nie ma Copilot Chat | „Piszą trzy prośby i oceniają odpowiedzi z nagrania; nie głosują” | Nie działa bez nagrania. Nawet z nagraniem nie wiem, jak je pokazać w trakcie ćwiczenia (puścić drugi raz na ekranie? wysłać link?) |
| 4. Wynik inny niż w kluczu | „Opisuj to, co widać”; teza upada, mówimy to na głos; „przegrywa” to też wynik | Dobrze |
| 2. „Badania na starym modelu” / kontrargument | Konspekt ma kontrargument i odpowiedź; slajd 3 mówi „po jednej próbie nie mów, że AI nie działa”; appendix 11–12 mówi zastrzeżenie pierwszy | Wystarczy. Pełna odpowiedź na kontrargument „szkoda mi czasu na trzy próby” jest tylko w konspekcie, nie w notatkach slajdu (drobne) |
| 8. „U nas AI jest zakazane” | Zasada danych na dziś; pytania o zasady firmy na listę pytań otwartych | Brak zdania, które mówię. Kick-off jest otwarty dla wszystkich działów, więc to pytanie padnie; potrzebne jedno zdanie (Copilot Chat jest firmowym narzędziem udostępnionym przez firmę, zasady danych na dziś, decyzje o zakazach nie do mnie) |
| 12. Praca i zwolnienia | Gotowa odpowiedź w „Ryzykach” z linkiem do debaty | Dobrze |

## Uwagi

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| S5 / P3 | blokujące | `slajdy/v5/`, `materialy/nagranie-v5.md`, ćwiczenie „Plan B” | Nagrania pokazu i trzech zrzutów nie ma. Bez nich jedyny pokaz idzie na żywo (zgodnie z S5 to miał być plan B), a plan B ćwiczenia dla osób bez Copilot Chat nie ma na czym pracować. Konspekt sam nazywa to blokującym | Nagrać według scenariusza, zapisać w `slajdy/v5/` z linkiem w notatkach slajdu 2; dopisać, że zastępca może nagrać sam swoim kontem (ok. 20 min) |
| C6 / C4 | blokujące | `cwiczenia/cw-01-trzy-proby.md`, „Klucz” | Ćwiczenie i klucz bez testu w Copilot Chat bez licencji. Nie wiadomo, czy próba 3 w 4 min jest wykonalna ani czy mail ćwiczeniowy daje różnicę między próbą 1 a 3, a od tego zależy teza i jedyny blok, który ma deficyt | Jedno przejście z zegarem w Copilot Chat (najlepiej osoba nietechniczna), czasy i data testu w kluczu; jeśli próba 3 nie mieści się w 4 min, przesunąć minutę z omówienia |
| P3 | ważne | konspekt „Przygotowanie trenera”, „Dzień wcześniej” | Lista przygotowania wymienia dwie ankiety, a w przebiegu jest pięć (przed, próba 1, próba 3, materiał, po). Ankieta „przed” jest w trzech miejscach naraz: zaproszenie, link w czacie, ankieta w spotkaniu | Jedna lista wszystkich ankiet z treścią i momentem uruchomienia; jedno miejsce na ankietę „przed” |
| P3 / C8 | ważne | notatki slajdu 7 | Ankieta celu 3 ma „pięć odpowiedzi plus żaden”, a materiałów jest osiem. Nie wiem, co wpisać | Podać treść odpowiedzi (np. pięć kategorii albo pięć pozycji z kolumny „Na start”) |
| P1 / P5 | ważne | konspekt „Pytania otwarte”, forma spotkania | Zwykłe spotkanie czy town hall nierozstrzygnięte; w town hallu przebieg oparty na czacie i ankietach w spotkaniu nie działa, a wariantu nie ma | Rozstrzygnąć przed edycją albo dopisać wariant town hall (Forms w czacie Q&A, kto wkleja) |
| P5 | ważne | ćwiczenie „Plan B”, konspekt „Ryzyka” | Osoby bez Copilot Chat mają „oceniać odpowiedzi z nagrania”, ale nie wiadomo, jak zobaczą nagranie w trakcie ćwiczenia | Dopisać: trzy zrzuty wklejone do czatu albo link do nagrania w bloku „ćwiczenie” |
| P1 | ważne | konspekt „Ryzyka”, notatki slajdu 2 | Pokaz na żywo zamiast nagrania zajmie 3–4 min zamiast 1,5; nie ma wskazania, co wtedy skrócić | Jedno zdanie: przy pokazie na żywo prośby wklejane ze schowka, Riemann w wersji jednozdaniowej |
| P5 | ważne | konspekt „Ryzyka” | Brak odpowiedzi na „U nas AI jest zakazane” / „nie wolno nam”, a kick-off jest dla wszystkich działów | Jedno zdanie do powiedzenia i odesłanie do `docs/pytania-otwarte.md` |
| P3 | ważne | konspekt „Liczba osób” | Współprowadzący przy 40+ osobach nie jest wskazany; to on uruchamia ankiety i wkleja teksty | Wskazać osobę albo rolę w zaproszeniu; wariant „bez współprowadzącego” (kolejność: najpierw wklejam, potem mówię) |
| P6 | drobne | konspekt, `teksty-do-czatu.md` | Brak linków do ankiet i zapisów na 01 (obejście opisane) | Uzupełnić przed edycją |
| S4 | drobne | notatki slajdu 1 | „Za 11 minut każdy z Was zrobi…”: ćwiczenie zaczyna się w 10. minucie | „Za 10 minut” albo „za chwilę” |
| S4 | drobne | notatki slajdu 10 | Kończą się „Szczegóły Riemanna: appendix.”, a to jest appendix i osobnego slajdu o Riemannie nie ma | Usunąć albo wskazać `materialy/zrodla.md` |
| T5 | drobne | notatki slajdu 3 | Pełna odpowiedź na najsilniejszy kontrargument („masz prawo do tej oceny, ale po trzeciej próbie”) jest tylko w konspekcie | Jedno zdanie do notatek slajdu 3 albo 6 |
| P7 | drobne | konspekt „Pytania otwarte” | Kto zapisuje wynik ankiet do „Historii edycji”, nierozstrzygnięte | Wskazać: prowadzący w dniu edycji |

## Pytania do autora

1. Czy zastępca może sam nagrać pokaz swoim kontem, czy nagranie ma być Twoje?
2. Zwykłe spotkanie Teams czy town hall? Od tego zależy cały mechanizm czatu i ankiet.
3. Jakie pięć odpowiedzi ma ankieta „Po który materiał sięgniesz najpierw?”
4. Ankieta „przed”: w zaproszeniu czy w minucie 0 w spotkaniu?
5. Kto jest współprowadzącym przy dużej grupie i kto wysyła zaproszenie?
6. Co mówię, jeśli ktoś powie, że w jego dziale AI jest zakazane?
