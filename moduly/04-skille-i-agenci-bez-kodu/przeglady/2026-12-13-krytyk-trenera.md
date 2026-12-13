# Krytyk trenera: 04. Skille i agenci bez kodu (2026-12-13)

Werdykt: poprowadzę po poprawkach
Bilans czasu: plan 120 min, próba około 126 min (deficyt około 6 min: bufor około 9 min w pierwszych 28 minutach nie pokrywa deficytu około 15 min w ćwiczeniach 1–3)

Materiał: pakiet trenera (`audyt.py --modul 04 --pakiet trener`) i pliki, do których linkuje: `materialy/teksty-do-czatu.md`, `materialy/klucze-trenera.md`, `materialy/notatki-ze-spotkan.md`, `materialy/szablon-skill.md`, `materialy/sciaga-skill.md`, `slajdy/v1/prezentacja-v1.html`, raport `moduly/12-product-owner-z-ai/przeglady/2026-12-13-krytyk-uczestnika.md` (liczby ze slajdu 3 zgadzają się z raportem: 0 blokujących, 7 ważnych, uwaga o kluczu w pliku uczestnika). Audyt automatyczny: 0 błędów, 4 uwagi (D2, trzy razy P6).

Ogólnie: materiał jest bardzo dobrze rozpisany. Notatki do każdego slajdu mają minutę, co mówię, klik i przejście; każde ćwiczenie ma „na start”, „w trakcie”, „omówienie”, zegar ogłoszeń i plan B; kontrargument i scenariusz „prompt wypadł tak samo” są gotowe. Problemy dotyczą tego, czego trener zastępczy nie zrobi bez autora (prezentacja, role w Teams, ankiety), oraz niesprawdzonego w narzędziu ćwiczenia 2, na którym stoi teza.

## Przygotowanie

| Co | Skąd wiem | Brakuje |
| --- | --- | --- |
| Copilot Chat na koncie firmowym u uczestników | konspekt, „Przygotowanie trenera” (pytanie do organizatora tydzień przed); one-pager | nic; w wieczór przed nie zdążę już zapytać, więc zakładam wariant B |
| Wariant A albo B (Agent Builder) | konspekt, ryzyka; `szablon-skill.md` | nic; B jest domyślny |
| Prezentacja z odsłonami na klik | konspekt: artefakt prywatny Adriana, pptx z eksportu artefaktu; plan B PDF | artefakt i pptx są poza repo i wymagają autora (prośba „dwa dni przed”). W repo są tylko PDF i HTML, w obu wszystkie 12 odsłon widać od razu (`.fragment{opacity:1!important}` w HTML) |
| Pokaz na początku (plik `krytyk-uczestnika/SKILL.md`, raport o module 12) | konspekt, notatki slajdów 2–3 | adres, pod którym otworzę plik w drugiej karcie (repo prywatne? link?) |
| Ankieta „przed” | konspekt: „z zaproszeniem dzień wcześniej”; szablon `szablony/ankieta-przed-po.md` | link (P6); kto ją zakłada: konspekt sugeruje trenera, `teksty-do-czatu.md` mówi „organizator” |
| Ankieta „Wynik ćwiczenia 2” (dwie liczby 0–5, anonimowa) | konspekt, ćw. 2 „Przygotowanie” | link (P6); czy Teams Polls ma pole liczbowe, czy trzeba Forms |
| Ankieta „po” i po 30 dniach | konspekt, Pomiar | link (P6); kto wysyła ankietę po 30 dniach i gdzie zapisuje wynik |
| Pokoje w Teams na pary | konspekt, ćw. 3 | że pokoje może tworzyć tylko organizator spotkania albo wyznaczony menedżer pokojów; kto jest organizatorem spotkania |
| Teksty do czatu w kolejności (bloki 1–7) | `materialy/teksty-do-czatu.md` | nic (poza linkami do ankiet) |
| Pięć notatek, kryteria | `materialy/notatki-ze-spotkan.md`, blok 4 | nic |
| Przykładowy skill i klucz | `materialy/klucze-trenera.md` | klucz to „przewidywanie, nie pomiar”: brak testu w Copilot Chat z datą (C6) |
| Test ćwiczenia 2 w narzędziu | konspekt: „Test w Copilot Chat na koncie bez licencji Microsoft 365 Copilot” | nie zrobiony (pytanie otwarte, właściciel Adrian); nie wiem, skąd wziąć konto bez licencji, jeśli moje ma licencję |
| Zadania kotwice zapasowe | ćw. 3, notatki slajdu 14 | nic |
| Zasada danych | konspekt, blok 1 | nic |
| Ściąga i wiadomość po szkoleniu | konspekt, `sciaga-skill.md` | nic |

## Próba generalna

Czas mówienia: notatki mają 41–130 słów na slajd; przy mówieniu pełnymi zdaniami liczę około 1,5 razy więcej niż słów w notatkach, 130 słów na minutę, plus 1–2 minuty na czat i przełączanie okien.

| Czas | Blok | Mówienie (min) | Bufor | Uwaga |
| --- | --- | --- | --- | --- |
| 0:00–0:06 | Pokaz, slajdy 1–3 | 2,5 + 1 czat | +2 | Wiem, co powiedzieć, co pokazać i kiedy klik. Zastrzeżenie do liczby 7 jest w notatkach. |
| 0:06–0:12 | Trzeci raz, teza, slajdy 4–5 | 1,5 + 2 czat | +2 | Dobrze. W notatce do slajdu 5 „Za godzinę” (ćwiczenie 2 zaczyna się po około 43 minutach). |
| 0:12–0:22 | Drabina i „gdzie”, slajdy 6–7 | 3 + 1,5 pytanie | +3 | Slajd 7 ma gęste fakty o licencjach; pytania z sali o „czy u nas działa” odsyłam do appendixu (slajd 24). Bufor zjada się łatwo. |
| 0:22–0:28 | Anatomia, slajd 8 | 1,5 | +2 | Dobrze. |
| 0:28–0:50 | Ćwiczenie 1 | 2 wstęp | −3 | 16 minut pisania wobec 12–15 minut próby autora, który zna zadanie; uczestnik nietechniczny potrzebuje więcej (C4). Odbieram z omówienia. Blok 2 w czacie mówi „18 minut”, ćwiczenie 22 (16 + 4 + 2). |
| 0:50–0:55 | Przerwa | – | −1 | Brak slajdu przerwy; powrót online zwykle minutę później. |
| 0:55–1:25 | Ćwiczenie 2 | 2 wstęp, 5 omówienie | −6 | Dziesięć uruchomień w 20 minut: nowa rozmowa, kopiowanie notatki z jednego dużego bloku w czacie Teams, odpowiedź, ocena trzema kryteriami. Realnie 2,5–3 min na przypadek. Czas niesprawdzony w narzędziu (C6). Plan B „notatki 2, 4, 5” jest, więc da się uratować, ale kosztem porównywalności. |
| 1:25–1:45 | Ćwiczenie 3, pokoje | 2 wstęp | −4 | Otwarcie i zamknięcie pokojów to 1–2 min; 9 minut pisania to mniej niż 10 minut z próby autora („szablon bez przykładu”); 3 minuty na pytania w obie strony to 1,5 min na osobę. |
| 1:45–1:53 | Agent, polecenia, granica, właściciel, slajdy 15–18 | 3 + 2 czat | −1 | Agenda mówi „3 kadry”, slajdy są cztery. Wiem, co mówić; pytanie na slajdzie 17 z czytaniem dwóch odpowiedzi to realnie 2 min. |
| 1:53–2:00 | 30 dni, wędka, klamra, slajdy 19–21 | 3 + 3 ankieta | 0 | Dobrze; kończy się punktualnie tylko, jeśli ankieta „po” trwa naprawdę 3 minuty. |

Suma: bufor +9, deficyt −15, bilans −6 min na 120 (około 3 min na 60, poniżej progu 5). Deficyt siedzi w drugiej godzinie, w ćwiczeniach, i nie ma gdzie go oddać poza skracaniem omówień. Wariant „start opóźniony o 10 minut” (konspekt) oszczędza 10 minut, ale nie pokrywa tego deficytu.

## Trudne momenty

| Sytuacja | Co mówią materiały | Ocena |
| --- | --- | --- |
| 1. Copilot Chat nie działa w ćwiczeniu 2 | Plan B: „trener pokazuje na swoim ekranie rundę P i S dla notatek 2 i 5” | Słabo: plan B używa tego samego narzędzia. Brak zrzutów albo nagrania rund P i S jako zapasu (S5, C7). |
| 3. „Czy mogę wkleić dane klienta?” (ćw. 3, własne zadanie) | Zasada danych na dziś w konspekcie i bloku 1; „Bez danych klientów i danych osobowych” w ćw. 3 | Dobrze. |
| 4. Prompt wypada tak samo jak skill | Ryzyka, notatki slajdów 12–13, ćw. 2 | Bardzo dobrze: gotowe zdanie na głos. Brakuje tylko rozstrzygnięć spornych przypadków w kluczu (uwaga niżej). |
| 5. Część osób bez Copilot Chat | Ryzyka i ćw. 2: praca w parze, jeden wpis w ankiecie | Dobrze dla ćw. 2; ćw. 3 tego nie ma (partner musi uruchomić skill). |
| 7. Start opóźniony o 10 minut | Ryzyka: bez drugiego kadru pokazu, anatomia skrócona, ćw. 3 do 15 min | Dobrze. |
| Kontrargument „to tylko zapisany prompt” | Konspekt i slajd 13 | Bardzo dobrze. |
| 10. Cisza na czacie (slajdy 2, 4, 17) | brak | Brak zamiennika (pytanie zamknięte, ankieta). |
| 6. Grupa 3–4 osoby | brak (konspekt: 6–16) | Teza „u większości” na trzech osobach i anonimowa ankieta z trzema wpisami nie mają sensu; brak wariantu. |

## Uwagi

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| C6 | ważne | `cwiczenia/cw-02-zbuduj-i-przetestuj.md`, `materialy/klucze-trenera.md` | Ćwiczenie sprawdzające tezę nie jest przetestowane w Copilot Chat; klucz mówi wprost „przewidywanie, nie pomiar”. Nie wiem, ile trwa runda ani czy Copilot Chat (Basic) przyjmuje SKILL.md z notatką w jednej wiadomości bez zmiany formy. | Zrobić test na koncie bez licencji przed pierwszą edycją; zapisać czas jednej rundy, wyniki P i S, datę. Do tego czasu oznaczyć ćwiczenie jako niesprawdzone w konspekcie. |
| C4 | ważne | agenda 0:28–1:45; ćw. 1, 2, 3 | Ćwiczenia nie mają zapasu: ćw. 1 krótsze niż próba autora z zapasem, ćw. 2 to 10 uruchomień w 20 minut, ćw. 3 ma 9 minut pisania wobec 10 minut z próby autora i nie liczy czasu na otwarcie pokojów. Bilans próby −6 min, cały w drugiej godzinie. | Podać w notatkach, które omówienie skracam, gdy ćw. 2 się przeciąga; rozważyć stały wariant ćw. 2 na trzech notatkach albo 12 minut pisania w ćw. 3 kosztem bloku 0:12–0:28. |
| C7 | ważne | ćw. 2, „Plan B”; S5 | Plan B na awarię narzędzia to pokaz na ekranie trenera w tym samym narzędziu. Brak zrzutów albo nagrania rund P i S. | Dołączyć zrzuty (albo nagranie 60–90 s) rund P i S dla notatek 2 i 5 z testu i wskazać, gdzie leżą. |
| P3 | ważne | konspekt, „Z czego prezentujesz” | Artefakt jest prywatny dla autora, pptx powstaje z jego eksportu i nie ma go w repo. Trener zastępczy bez autora prowadzi z PDF albo HTML, w których 12 odsłon (m.in. slajdy 2, 13, 21) widać od razu; wskazówka „najpierw zadaj pytanie, potem przełącz slajd” nie pasuje, bo odsłona jest na tym samym slajdzie. | Trzymać w repo pptx z odsłonami (albo HTML z działającymi odsłonami) albo PDF z osobną stroną na każdą odsłonę. |
| P3 | ważne | konspekt, „Przygotowanie trenera”; ćw. 3 | Pokoje w Teams i ankiety w spotkaniu tworzy organizator spotkania (albo wyznaczony menedżer pokojów). Materiały nie mówią, kto zakłada spotkanie ani że trener zastępczy musi dostać tę rolę. | Dopisać do przygotowania: kto jest organizatorem spotkania, przekazanie roli współorganizatora i menedżera pokojów trenerowi. |
| P6 | ważne | `materialy/teksty-do-czatu.md`, wiersze 7, 44, 81; konspekt, „Pomiar” | Trzy linki do ankiet to znaczniki; `teksty-do-czatu.md` mówi, że zakłada je organizator, konspekt („Dzień wcześniej… w spotkaniu dwie ankiety”), że trener. Ankieta „przed” miała iść z zaproszeniem, więc dziś wieczorem jest za późno. Nikt nie jest wskazany do ankiety po 30 dniach (P7). Zapas „liczby w czacie” jest. | Jedno zdanie: kto zakłada każdą ankietę, w jakim narzędziu, kto wysyła ankietę po 30 dniach i gdzie zapisuje wynik. |
| P1 | ważne | notatki slajdu 10; ćw. 1, „Plan B”; `klucze-trenera.md` | Przykładowy skill trafia do głównego czatu na początku ćw. 2, więc widzą go wszyscy, także ci, którzy mają własny plik i mogą go podmienić przed rundą S. Klucze mówią przy tym: „Nie wysyłaj… przed ćwiczeniem 2: gotowy skill zepsułby pomiar”. | Wysyłać przykładowy skill w prywatnej wiadomości tylko osobom, które go potrzebują; ujednolicić zapis w notatkach, ćwiczeniu i kluczu. |
| C6 | ważne | `klucze-trenera.md`, „Oczekiwane wyniki” | Uczestnicy oceniają się sami, bez klucza, a kilka przypadków jest spornych: notatka 4 „klucze do szafek u Oli, oddać przed przeprowadzką” (klucz: Ola oddaje; można czytać: wszyscy oddają Oli), notatka 2 „nie ustaliliśmy, kto pilnuje czasu” (klucz: zadanie; można czytać: informacja), notatka 1 „następny przegląd za dwa tygodnie”. Nie wiem, co odpowiedzieć na „czy to zaliczone?” w trakcie, a różne odpowiedzi zmieniają liczby, na których stoi teza. | Dopisać w kluczu rozstrzygnięcie spornych zdań i jedno zdanie dla trenera na pytanie z sali; albo przeredagować notatki, żeby nie były dwuznaczne. |
| S4 | drobne | `teksty-do-czatu.md`, blok 2 | „Indywidualnie, 18 minut”, a ćwiczenie ma 22 minuty, w tym 16 pisania. | Ujednolicić z ćwiczeniem. |
| P2 | drobne | agenda 1:45–1:53 | „3 kadry”, a slajdy 15–18 to cztery. | Poprawić opis formy. |
| S4 | drobne | notatki slajdu 5 | „Za godzinę każdy sprawdzi”; ćwiczenie 2 zaczyna się po około 43 minutach. | „Po przerwie”. |
| P3 | drobne | notatki slajdu 2, konspekt | „Pełny plik możesz otworzyć w drugiej karcie”: brak adresu i informacji, czy trener zastępczy ma dostęp do repo. | Podać link albo dołączyć plik do materiałów. |
| P5 | drobne | slajdy 2, 4, 17 | Pytania do czatu nie mają zamiennika na wypadek ciszy. | Dla każdego jedno pytanie zamknięte albo szybka ankieta. |
| P5 | drobne | konspekt, „Ryzyka” | Brak wariantu dla grupy 3–4 osób (próg 6). | Jedno zdanie: liczby jawnie w czacie, teza omawiana jako przykład, nie wynik. |
| C7 | drobne | ćw. 3, „Plan B” | Brak planu dla osób bez Copilot Chat (partner ma uruchomić skill). | Partner czyta plik i mówi, co by zrobił, bez uruchamiania. |
| P1 | drobne | bloki 3 i 4 w `teksty-do-czatu.md` | Szablon z `---` i `##` wklejany do czatu Teams może stracić znaczniki przy formatowaniu; w wariancie A nagłówek jest potrzebny w dokładnej formie. | Wskazówka: wkleić jako kod albo dać plik `szablon-skill.md` do pobrania. |
| P3 | drobne | konspekt, „Przygotowanie trenera” | Test ma być na koncie bez licencji Microsoft 365 Copilot; nie wiem, skąd takie konto wziąć, jeśli moje ma licencję. | Wskazać konto testowe albo osobę, która je ma. |

Liczba uwag: 0 blokujących, 8 ważnych, 9 drobnych.

## Pytania do autora

- Kto jest organizatorem spotkania w Teams i czy trener zastępczy dostanie rolę współorganizatora i menedżera pokojów?
- Kto zakłada ankiety „przed”, „Wynik ćwiczenia 2”, „po” i po 30 dniach: organizator czy trener? W jakim narzędziu (Teams Polls czy Forms)?
- Czy w notatce 4 „klucze do szafek u Oli, oddać przed przeprowadzką” zadanie ma Ola, czy wszyscy? Czy „kto pilnuje czasu” w notatce 2 to zadanie?
- Czy jest pptx albo inna wersja z odsłonami, której można użyć bez dostępu do artefaktu?
- Czy jest konto Copilot Chat bez licencji Microsoft 365 Copilot do testu ćwiczenia 2 i czy ktoś zrobi test przed pierwszą edycją?
