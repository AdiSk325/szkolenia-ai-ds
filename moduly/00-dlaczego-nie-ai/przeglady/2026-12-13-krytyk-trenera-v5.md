# Krytyk trenera: 00. Dlaczego (nie) AI? (2026-12-13, wersja 5)

Werdykt: poprowadzę po poprawkach
Bilans czasu: plan 30 min, próba ok. 30–31 min (bufor bloków poza ćwiczeniem ok. +3,5 min, deficyt ćwiczenia ok. −3 min; netto ok. 0 do −1 min, bez zapasu na spóźnialskich)

Podstawa: pakiet `audyt.py --modul 00 --pakiet trener` (konspekt v5, slajdy v5 z notatkami, plan slajdów, ćwiczenie 1, źródła) oraz pliki, do których linkuje: `materialy/nagranie-v5.md`, `materialy/mail-cwiczeniowy.md`, `materialy/sciaga-00.md`, `szablony/ankieta-przed-po.md`. Czas mówienia liczony z notatek przy 130 słowach na minutę, z odjęciem uwag „dla trenera” (NIE mów, jeśli start się opóźnił itp.).

Ogólnie: notatki są bardzo dobre. Przy każdym slajdzie wiem, co powiedzieć, ile to trwa i jak przejść dalej, a kontrargument, granica i sceptyk od Riemanna są rozpisane. Problem leży w przygotowaniu: kilka rzeczy, które mam mieć wieczorem, nie istnieje (nagranie, linki, plik z tekstami do czatu), a ćwiczenie, czyli sedno modułu, nie było testowane i ma dwa różne zegary.

## Przygotowanie

| Co | Skąd wiem | Brakuje |
| --- | --- | --- |
| Nagranie pokazu (90 s) i trzy zrzuty | `materialy/nagranie-v5.md`, konspekt „Przygotowanie trenera” | Nagrania nie ma w `slajdy/v5/` (pytanie otwarte w konspekcie). Scenariusz zakłada konto Adriana bez licencji M365 Copilot; nie wiem, czy moje konto ma licencję i czy to zmienia wynik. Muszę nagrać sam wieczorem, bez testu, czy próba 3 wyjdzie lepsza |
| Copilot Chat zalogowany w przeglądarce (plan B pokazu) | konspekt, notatki slajdu 2 | Jest. Adres `copilot.cloud.microsoft` tylko w notatkach appendixu (slajd 13), nie w przygotowaniu |
| Dwie ankiety Teams „Próba 1” i „Próba 3” | konspekt, ćwiczenie | Jest, dokładne brzmienie i opcje podane |
| Ankieta „przed” w zaproszeniu | konspekt „Pomiar”, „Przygotowanie trenera” | Brak linku (właściciel: Adrian). „Wersja skrócona, 3 pytania” bez wskazania, które 3 z 5 pytań rdzenia; pytania modułowe są, ale nie wiem, które idą „przed”, a które „po” |
| Ankieta „po” (minuta 0:28) | konspekt, notatki slajdu 8 | Brak linku i brak listy 3 pytań (szablon ma 4 pytania „po”) |
| Link do zapisów na 01 | notatki slajdu 8 | Brak (pytanie otwarte) |
| Jeden plik z tekstami do wklejenia w czacie, w ustalonej kolejności | konspekt „Przygotowanie trenera” | Plik nie istnieje. Muszę go złożyć z 4 plików; „lista prostych zadań” i „cztery części prośby” nie mają gotowego tekstu poza krokami instrukcji ćwiczenia |
| Mail ćwiczeniowy | `materialy/mail-cwiczeniowy.md` | Jest, gotowy do wklejenia |
| Ściąga dla uczestników | `materialy/sciaga-00.md` | Jest jako Markdown z linkami względnymi (`../../../docs/...`); w czacie Teams i w mailu po spotkaniu te linki nie zadziałają. Nie wiem, w jakiej formie ją wysłać (PDF, strona, wiadomość) |
| Współprowadzący powyżej 40 osób | konspekt | Nie wiem, kto nim jest ani ilu osób się spodziewać (otwarte w `docs/pytania-otwarte.md`) |
| Format spotkania Teams (spotkanie czy town hall/webinar) | brak | Przy „bez limitu” osób może to być town hall, gdzie czat i ankiety działają inaczej; materiały zakładają zwykłe spotkanie |
| Fakty o Copilot Chat i statusie Riemanna sprawdzone tydzień przed | konspekt | Opisane, co sprawdzić i gdzie; OK |
| Test ćwiczenia w Copilot Chat (czas trzech prób, różnica 1 a 3 na mailu ćwiczeniowym) | ćwiczenie, „Klucz” | Nie zrobiony; klucz bez testu w narzędziu |

## Próba generalna

| Czas | Blok | Mówienie (min) | Bufor | Uwaga |
| --- | --- | --- | --- | --- |
| 0:00–0:03 | Otwarcie i pokaz | ok. 1,0 + nagranie 1,5 + pytanie do czatu 0,3 | 0 | Mieści się tylko, jeśli nagranie działa za pierwszym razem. Pokaz na żywo jako plan B zajmie 3–4 min sam w sobie (trzy odpowiedzi Copilota), więc deficyt 1–2 min |
| 0:03–0:05 | Reguła | ok. 0,9 + przełączenie 0,5 | +0,5 | Notatka mówi „sprawdzimy ją za 6 minut”, a pierwsza ankieta wypada ok. 0:13, druga ok. 0:19 |
| 0:05–0:09 | Riemann | ok. 1,4 + pytanie do czatu i odczyt 1,0 | +1,5 | Najdłuższa notatka (233 słowa), ale wyraźnie oddzielone, co mówić, a czego nie. Wersja na opóźnienie gotowa |
| 0:09–0:11 | Granica | ok. 1,1 | +0,5 | Pytanie do czatu „tylko, jeśli jest czas”: dobre. W notatce „trzecie przesłanie mówi »sprawdzaj«”, a na slajdzie 3 i w agendzie „sprawdzaj” jest drugie |
| 0:11–0:23 | Ćwiczenie 1 | 1 + 8 + 3 (prowadzenie zegarem) | −3 | Dwa różne zegary (slajd 6: poprawka w min 3, nowa rozmowa w min 4; plik ćwiczenia: poprawka w min 4, nowa rozmowa w min 5) i trzeci w instrukcji dla uczestnika (2 + 1 + 3 min plus dwie ankiety). Uczestnik musi w tym czasie wybrać zadanie, otworzyć Copilot Chat obok Teams, a próbę 3 w czterech częściach dla własnego zadania napisać w 3 min. Nieprzetestowane. Omówienie (dwie ankiety „obok siebie”, czat, 2–3 odpowiedzi) w 3 min jest ciasne, bo wyniki ankiet Teams pokazuje się osobno |
| 0:23–0:27 | Dalej na własną rękę | ok. 1,4 + wklejenie i ankieta 0,5 | +1,5 | Jasne. Ten blok jest naturalnym zapasem dla ćwiczenia, ale konspekt tego nie mówi (plan B ma tylko opóźnienie startu) |
| 0:27–0:30 | Ten tydzień | ok. 1,0 + ankieta „po” 1,0 | +0,5 | OK, „kończysz punktualnie” i co zrobić z pytaniami bez odpowiedzi: dobrze opisane |

Suma: bufory +4,5 min, deficyty −3 min w ćwiczeniu (i −1 do −2 min w pokazie, jeśli trzeba iść na żywo). Na 30 minut to mieści się na styk; deficyt w jednym bloku, który jest celem modułu, wymaga decyzji, skąd brać czas.

## Trudne momenty

| Sytuacja | Co mówią materiały | Ocena |
| --- | --- | --- |
| 1. Narzędzie pada w trakcie pokazu | Nagranie, potem pokaz na żywo, potem opowieść w dwóch zdaniach | Dobra drabina, ale pierwszy szczebel (nagranie) nie istnieje, więc dziś pokaz jest demem na żywo bez nagrania |
| 3. „Czy wolno mi wkleić dane klienta?” | Zasada danych na dziś, mail ćwiczeniowy, decyzja działu bezpieczeństwa w toku | Wystarczy |
| 5. Część osób nie ma dostępu do Copilot Chat | Piszą prośby i oceniają odpowiedzi z nagrania; nie głosują | Zależy od nagrania, którego nie ma. Bez niego ci uczestnicy nie mają nic do oceny |
| 7. Start opóźniony o 10 minut | Plan tylko na 5 min (Riemann w jednym zdaniu, granica jednym przykładem, oszczędza ok. 4 min) | Brak wariantu na 10 min; przy otwartym spotkaniu dla wszystkich to realne |
| 12. „Czy AI zabierze nam pracę?” | Tylko pozycja z debatą w „Dalej na własną rękę” | Brak zdania, które mam powiedzieć. Na kick-offie dla wszystkich pracowników to jedno z najbardziej prawdopodobnych pytań |
| Kontrargument „próbowałem, szkoda czasu” (T5) | Rozpisany w konspekcie, wpleciony w slajd 3 i omówienie ćwiczenia | Bardzo dobrze |
| Ekspert podważa Riemanna | Status, zastrzeżenie, „NIE mów o 250 000 stron” | Bardzo dobrze |
| Cisza na czacie, ośmieszenie wynikiem | Ankiety zamiast pytań otwartych, ankiety anonimowe | Dobrze |

## Uwagi

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| S5 | blokujące | `slajdy/v5/`, konspekt „Pytania otwarte” | Nagrania pokazu nie ma. Bez niego blok otwierający jest demem na żywo bez nagrania jako planu B, a plan B ćwiczenia dla osób bez dostępu („oceniają odpowiedzi z nagrania”) nie działa | Nagrać według `materialy/nagranie-v5.md`, zapisać w `slajdy/v5/` z trzema zrzutami i podać nazwę pliku w notatkach slajdu 2 |
| C6 | ważne | `cwiczenia/cw-01-trzy-proby.md`, „Klucz” | Ćwiczenie i klucz bez testu w Copilot Chat; nie wiadomo, czy trzy próby mieszczą się w 8 min ani czy mail ćwiczeniowy daje różnicę między próbą 1 a 3 (od tego zależy test tezy) | Próbne przejście z zegarem na koncie bez licencji M365 Copilot, wynik i data w kluczu |
| P2 / S4 | ważne | slajd 6 (notatki), ćwiczenie „W trakcie”, „Instrukcja dla uczestnika” | Trzy różne harmonogramy ćwiczenia (min 3/4 kontra 4/5 kontra 2+1+3 min). Nie wiem, który zegar mówić na głos ani czy minuty liczę od startu ćwiczenia czy od końca wprowadzenia | Jeden harmonogram w obu miejscach, z punktem zero („minuty od wklejenia instrukcji”) |
| P2 | ważne | agenda, ćwiczenie | Ćwiczenie realnie zajmie ok. 15 min; nie ma zapisanej decyzji, skąd wziąć czas | Wpisać w plan B: skąd zabieram minuty (np. wędka do 2 min, pytanie z granicy pomijam) albo pierwszą ankietę robię bez czekania na wszystkich |
| P3 / P7 | ważne | konspekt „Pomiar”, `szablony/ankieta-przed-po.md` | Brak linków do ankiet „przed” i „po” i nie wiadomo, które 3 pytania rdzenia wchodzą do wersji skróconej ani gdzie trafiają pytania modułowe | Wypisać pełną treść obu ankiet w konspekcie (albo w osobnym pliku), żeby zastępca mógł je sam założyć w Forms |
| P3 | ważne | konspekt „Przygotowanie trenera” | „Teksty do wklejenia w czacie, w jednym pliku” to zapowiedź pliku, który nie istnieje; składanie go wieczorem z kilku plików grozi pomyłką w kolejności | Dodać gotowy plik `materialy/czat-00.md` z tekstami w kolejności użycia, z adresem Copilot Chat |
| P5 | ważne | konspekt „Ryzyka i plan B” | Brak odpowiedzi na pytanie o pracę i zwolnienia przez AI, prawdopodobne na otwartym kick-offie | Jedno zdanie odpowiedzi bez obietnic i odesłanie do debaty z listy materiałów |
| P5 | ważne | konspekt „Ryzyka i plan B” | Plan na opóźnienie 5 min oszczędza ok. 4 min; brak wariantu na 10 min | Dopisać wariant 10 min (np. Riemann i granica w jednym kadrze po zdaniu, wędka tylko wklejona do czatu) |
| P3 | ważne | `materialy/sciaga-00.md` | Ściąga w Markdown z linkami względnymi; po wysłaniu uczestnikom część linków nie zadziała, a nie wiem, w jakiej formie ją rozesłać | Wskazać format wysyłki (PDF albo wiadomość) i linki bezwzględne |
| P3 | drobne | konspekt „Przygotowanie trenera” | Adres Copilot Chat dla uczestników tylko w appendixie; w instrukcji ćwiczenia go nie ma | Dodać adres do instrukcji ćwiczenia |
| P4 | drobne | ćwiczenie „Omówienie” | „Pokaż obie ankiety obok siebie”: w Teams wyniki ankiet są osobno | Napisać jak: dwa zrzuty wyników albo współprowadzący wkleja liczby do czatu |
| S4 | drobne | slajd 3 (notatki) | „Sprawdzimy ją za 6 minut” – pierwsza ankieta jest ok. 8 min później | „Za kilka minut” albo właściwa liczba |
| S4 | drobne | slajd 5 (notatki) | „trzecie przesłanie mówi »sprawdzaj«”; na slajdzie 3 i w agendzie to drugie | Poprawić numer |
| S4 | drobne | slajd 10 (notatki) | „Szczegóły Riemanna: appendix” na slajdzie, który sam jest w appendixie | Wskazać `materialy/zrodla.md` |
| P1 | drobne | `materialy/zrodla.md`, ostatni wiersz | „ilu liderów uznało, że AI wygrało pierwszą próbę”: pozostałość z v4 (dziś grupa to wszyscy, a ankiety są dwie) | Przepisać na „wygrywa/remis/przegrywa po próbie 1 i 3” |

## Pytania do autora

1. Czy nagrywasz pokaz sam, czy zastępca ma nagrać swoim kontem? Czy konto z licencją M365 Copilot się nada?
2. Które 3 pytania rdzenia idą do ankiety „przed”, a które do „po”, i gdzie zapisujemy wyniki (arkusz cyklu: jaki link)?
3. Spotkanie czy town hall w Teams? Ile osób się spodziewasz i kto jest współprowadzącym?
4. Gdy ćwiczenie się przeciąga, co wolno skrócić: wędkę, omówienie czy pierwszą ankietę?
5. Co mam odpowiedzieć na „czy AI zabierze nam pracę?” w imieniu firmy, a czego nie mówić?
6. W jakiej formie wysyłamy ściągę po spotkaniu i kto ją wysyła?
7. Kto zapisuje zbiorczy wynik obu ankiet do „Historii edycji”, jeśli prowadzi zastępca?

## Odpowiedź redakcji (2026-12-13)

Poprawione: slajd 4 (Riemann) ma tytuł z myślą, tekst co najmniej 40 px, źródło udziału AI (TechCrunch, notatka autora) i dopisek „jedno źródło” przy liczbie linii; kryteria Lean FRO ujednolicone z weryfikacją z 12.12; jeden zegar ćwiczenia (14 min) w pliku ćwiczenia, notatkach slajdu i agendzie; adres Copilot Chat i przykład trzeciej prośby w instrukcji; plik `materialy/teksty-do-czatu.md`; ściąga z pełnymi adresami i w PDF, z linkami „sprawdź sam” do historii z Riemannem; cel 3 zmieniony na wybór jednego materiału z ankietą; „do ustalenia” zamiast „brak”; warianty na opóźnienie 10 minut, pokaz na żywo, town hall, pytania „czy AI zabierze pracę” i „u nas AI jest zakazane”; pakiet uczestnika w `audyt.py` zawiera teksty do czatu i mail ćwiczeniowy.

Zostaje dla człowieka (w „Pytania otwarte” konspektu): nagranie pokazu i trzy zrzuty, test ćwiczenia w Copilot Chat bez licencji, linki do zapisów na 01, forma spotkania (Teams czy town hall), współprowadzący, zasady danych od działu bezpieczeństwa.
