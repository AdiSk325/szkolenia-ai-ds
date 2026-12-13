# Krytyk trenera: 00. Dlaczego (nie) AI? (2026-12-13)

Skill `krytyk-trenera`, czysty kontekst. Materiał: pakiet `audyt.py --modul 00 --pakiet trener`, prezentacja v4 (`slajdy/v4/prezentacja-v4.html`), notatki `slajdy/v4/notatki-prowadzacego-v4.md` i pliki, do których linkują: protokół nagrań, notatka ćwiczeniowa, ściąga, karta źródeł, `docs/pytania-otwarte.md`. Wersje v3 i archiwum-v1 pominięte, bo to archiwa.

Uwaga do pakietu: w sekcji „Slajdy z notatkami prowadzącego” wszystkie 29 slajdów ma „Notatki: (brak)”, choć HTML ma 29 bloków `<aside>`. Notatki czytałem z `notatki-prowadzacego-v4.md`. Przyczyna i propozycja są w sekcji „Uwagi do narzędzi” na końcu.

Werdykt: poprowadzę po poprawkach
Bilans czasu: plan 60 min, próba ok. 56 min (bufor ok. 4 min; deficyt 4,5 min w blokach 0:00–0:03, ćwiczenie i zamknięcie, pokryty nadmiarem czasu w blokach 0:38–0:54)

Uzasadnienie werdyktu: struktura, notatki z minutami i przejściami, ćwiczenie z „na start / w trakcie / omówienie” oraz kontrargument są bardzo dobre. Jutro rano nie poprowadzę jednak bez trzech rzeczy: nagrań (albo zgody i scenariusza na pokaz na żywo), arkusza i ankiet do zebrania wyników oraz jednego zdania o tym, co wolno wkleić (dane zielone). Bez nich odpadają pokaz w pierwszej minucie, pomiar tezy i odpowiedź na pytanie „czy mogę wkleić dane klienta?”.

## Przygotowanie

| Co | Skąd wiem | Brakuje |
| --- | --- | --- |
| Konto Copilot Chat bez licencji Microsoft 365 Copilot (widok jak u uczestników) | konspekt „Narzędzia i dostępy”; protokół nagrań „Przygotowanie” | Kto daje konto bez licencji, jeśli trener ma licencję (widok byłby inny) |
| Nagranie 1: notatka po spotkaniu, 90 s | konspekt „Przygotowanie trenera”; protokół nagrań, klip 1 | Nagranie nie istnieje (konspekt „Pytania otwarte”); nie wiadomo, gdzie ma leżeć |
| Nagranie 2: „ta sama prośba, dwa wyniki”, 60 s | jw., klip 2 | jw.; brak zrzutów wyniku A i B |
| Zrzuty z nagrań w appendixie (plan B) | konspekt „Ryzyka i plan B” | W appendixie v4 nie ma slajdów ze zrzutami |
| Link do ankiety „przed” | notatka slajdu 1 („[link]”) | Link; szablon ankiety mówi „najpóźniej dzień przed”, notatka każe wkleić w minucie 0 |
| Ankieta „po” | notatka slajdu 14; szablon `ankieta-przed-po.md` („w ostatnich 3 minutach”) | Link; w agendzie brak 3 minut na wypełnienie; slajd 14 mówi tylko o ankiecie po 30 dniach |
| Arkusz cyklu, zakładka „00” | ćwiczenie 1 „Przygotowanie”, „Pomiar” | Arkusz nie istnieje (`docs/pytania-otwarte.md`, pyt. 3 otwarte) |
| Pakiet startowy (ściąga, arkusz, zapisy na 01, ankieta, opisy ścieżek) | slajd 14, notatka slajdu 12 | Nigdzie w repo nie ma pakietu ani opisów ścieżek; jest tylko ściąga |
| Link do zapisów na 01 | slajd 14, konspekt | Link |
| Notatka ćwiczeniowa do wklejenia | `materialy/notatka-cwiczeniowa.md` | Jest; brak publicznego linku dla uczestników (plik w repo trenera) |
| Tekst instrukcji ćwiczenia do wklejenia | ćwiczenie 1 „Instrukcja dla uczestnika” | Jest |
| Licznik 8 minut | ćwiczenie 1 „Przygotowanie” | Jest |
| Ankieta Teams z jednym pytaniem (wygrywa, remis, przegrywa) | ćwiczenie 1 „Plan B” | Opisana tylko jako plan B; nie ma polecenia, by przygotować ją wcześniej |
| Zasady zielone, żółte, czerwone | slajd 8, ćwiczenie 1 krok 2, slajd 26 | Slajd 26 to niewypełniony szablon; decyzja otwarta (`docs/pytania-otwarte.md`, pyt. 2) |
| Test faktów o Copilot Chat dzień wcześniej | konspekt „Przygotowanie trenera”, notatka slajdu 9 | Jest; fakty sprawdzone 2026-12-13, data edycji nieznana |
| Status Riemanna tydzień przed | notatka slajdu 5 | Jest |
| Data na okładce | slajd 1 „[data]” | Data |
| Ustawienia Teams: kto jest współprowadzącym i czyta czat, czy nagrania mają dźwięk | brak | Nic w materiałach |

## Próba generalna

Mówienie liczyłem z notatek (130 słów na minutę), ale notatki v4 to wskazówki, nie scenariusz: 50–150 słów na slajd daje 0,4–1,2 min. Kolumna „Mówienie” to więc mój realny czas na slajdy razem z rozwinięciem notatek, pytaniami w czacie i przełączaniem okien.

| Czas | Blok | Mówienie (min) | Bufor | Uwaga |
| --- | --- | --- | --- | --- |
| 0:00–0:03 | Pokaz: notatka po spotkaniu (slajdy 1–2) | 3,5 (ankieta 0,5, okładka 0,5, przełączenie na nagranie 0,5, nagranie 1,5, przejście 0,5) | −0,5 | Nagrania nie ma. Plan B (tabela na slajdzie 2) działa; pokaz na żywo nieopisany |
| 0:03–0:06 | Pytanie i reguła (slajdy 3–4) | 3 | 0 | Jasne: co powiedzieć, co pokazać, przejście |
| 0:06–0:10 | Oś czasu (slajd 5) | 4 (notatka 1,2 min czytania, rozwinięcie i pytanie do sali o „nasz Lean”) | 0 | Najgęstsza notatka; dobrze, że mówi, czego NIE mówić („250 000 stron”) |
| 0:10–0:18 | Granica, pomiar, gdzie odpuszczam (slajdy 6–8) | 6,5 | +1,5 | Kontrargument powiedziany pierwszy na slajdzie 7. Pytanie w czacie (cel 2) |
| 0:18–0:24 | Twój Copilot Chat, nagranie 2 (slajdy 9–10) | 5 | +1 | Nagrania brak; slajd 10 pokazuje oba prompty, ale nie wynik |
| 0:24–0:38 | Ćwiczenie 1 (slajd 11) | 17 (wprowadzenie 1,5, wybór 2,5, próba 7, głos i liczenie 1,5, omówienie 4,5) | −3 | 5 minut na pierwszą prośbę z 4 elementami i anonimizacją to za mało (C4); liczenie 40 głosów z czatu w minutę nierealne |
| 0:38–0:46 | Drabina i ścieżki (slajd 12) | 3,5 | +4,5 | 8 minut na jeden slajd, notatki dają ok. 1 min mówienia i jedno pytanie; nie wiem, czym wypełnić resztę |
| 0:46–0:54 | Trzy rozmowy (slajd 13) | 6 | +2 | Dyskusja w czacie 3 min opisana; brak wskazówek, jak ją omówić |
| 0:54–1:00 | Trzy kroki, ankieta, klamra (slajdy 14–15) | 7 (kroki 1,5, linki 0,5, ankieta „po” 3, klamra 1, pytania 1) | −1 | Ankieta „po” nie ma czasu; pytania z czatu wypadają po 60. minucie |
| Razem | | ok. 56 | +4 | Deficyty 4,5 min (próg 5 min na 60 nieprzekroczony), ale bufor leży po ćwiczeniu, w słabo opisanych blokach |

## Trudne momenty

| Sytuacja (references/trudne-sytuacje.md) | Co mówią materiały | Ocena |
| --- | --- | --- |
| 1. Demo nie działa | Nagrania jako podstawa, plan B: tabela na slajdzie 2 i „opowiedz w dwóch zdaniach” | Częściowo: nagrań nie ma, zrzutów w appendixie nie ma; dla slajdu 10 plan B nie pokazuje wyniku |
| 2. „Badanie na innym modelu, nas nie dotyczy” | Konspekt „Najsilniejszy kontrargument”, notatki 6 i 7, slajd 7, appendix 23 i 29 | Dobrze: zdanie mówimy pierwsi, z odpowiedzią |
| 3. „Czy wolno mi wkleić dane klienta?” | Slajd 8: „zasady w appendixie”; slajd 26 to pusty szablon | Brak odpowiedzi; uczestnik dostaje w ćwiczeniu polecenie „dane zielone” bez definicji |
| 5. Połowa sali bez dostępu | Konspekt i ćwiczenie 1 „Plan B”: para z udostępnionym ekranem, notatka ćwiczeniowa, ocena z nagrania | Dobrze, poza tym, że nagrania nie ma |
| 7. Start opóźniony o 10 minut | Nic | Brak: nie wiem, które bloki skrócić |
| 10. Cisza na czacie | Ćwiczenie 1: ankieta z jednym pytaniem | Tylko dla ćwiczenia; dla pytań przy slajdach 3, 5, 8, 12, 13 brak zamiennika |
| 12. Pytanie o zwolnienia | Slajd 13: „Mów o zadaniach, nie o etatach”; notatka 20 | Częściowo; brak gotowej odpowiedzi bez obietnic |

## Uwagi

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| S5 | blokujące | `slajdy/v4`, slajdy 2 i 10; konspekt „Ryzyka i plan B” | Oba nagrania nie istnieją, plan B odsyła do zrzutów w appendixie, których w v4 nie ma. Pokaz na żywo nie jest opisany jako wariant | Nagrać klipy 1 i 2 i wpisać w konspekcie, gdzie leżą; dodać 2 slajdy appendixu ze zrzutami (tabela, wynik A i B). Do tego czasu opisać w notatce slajdu 2 i 10 pokaz na żywo: które konto, który prompt, co zrobić, gdy Copilot nie odpowie |
| P7 | ważne | ćwiczenie 1 „Pomiar”; konspekt „Pomiar”; notatka slajdu 14 | Arkusz cyklu nie istnieje (`docs/pytania-otwarte.md`, pyt. 3), więc wyniku tezy nie ma gdzie zapisać. Ankieta „po” według szablonu w ostatnich 3 minutach, ale agenda nie ma na nią czasu, a slajd 14 wymienia tylko „ankietę po 30 dniach”. Ankieta „przed” według szablonu dzień wcześniej, według notatki w minucie 0 | Ustalić arkusz (choćby tymczasowy) i jedną zasadę dla ankiet: „przed” wysyłana dzień wcześniej, „po” w 0:57–1:00 z linkiem na slajdzie 14 |
| P6 | ważne | slajd 1 „[data]”, slajd 14 „[link]”, notatka slajdu 1 „[link]”; konspekt „Pytania otwarte” | Brak linków: ankieta przed, po, po 30 dniach, pakiet startowy, arkusz, zapisy na 01. „Pakietu startowego” ani „opisów ścieżek” nie ma nigdzie w repo, a notatka slajdu 12 na nie odsyła | Uzupełnić linki; zdefiniować w konspekcie, co jest w pakiecie startowym (ściąga, mapa ścieżek, arkusz, zapisy), albo zastąpić go ściągą i `docs/mapa-programu.md` |
| P3 | ważne | slajd 8, slajd 26, ćwiczenie 1 krok 2 | Ćwiczenie wymaga „danych zielonych”, ale zasady to pusty szablon, a decyzja jest otwarta (`docs/pytania-otwarte.md`, pyt. 2). Na pytanie „czy wolno wkleić dane klienta?” trener nie ma odpowiedzi | Do decyzji działu bezpieczeństwa: jedno zdanie w notatce slajdu 8 i w instrukcji ćwiczenia („w tym ćwiczeniu tylko notatki bez nazwisk, danych klientów i danych osobowych; w razie wątpliwości notatka ćwiczeniowa”) oraz odesłanie do klucza z ćwiczenia 2 modułu 01 jako wersji tymczasowej |
| S4 | ważne | notatka slajdu 2; protokół nagrań, klip 1; `materialy/notatka-cwiczeniowa.md`; ćwiczenie 1 „Klucz” | Notatka slajdu 2 mówi, że w nagraniu jest „ta sama notatka” co ćwiczeniowa, ale protokół każe nagrać inną (release, Ania, „płatności kartą”) z innym promptem („[do ustalenia]” zamiast „brak”, „decyzja lub zadanie”). Slajd 2 pokazuje trzeci wariant. Klucz ćwiczenia pasuje tylko do notatki ćwiczeniowej | Jedna notatka i jeden prompt dla slajdu 2, klipu 1, notatki ćwiczeniowej i klucza; poprawić protokół |
| C6 | ważne | ćwiczenie 1 „Klucz” i „Pytania otwarte” | Klucz nie jest przetestowany w Copilot Chat bez licencji; brak daty testu | Zrobić test na notatce ćwiczeniowej, wpisać datę i wynik, w tym typowy błąd, jeśli wystąpi |
| C4 | ważne | ćwiczenie 1 „Czas”; slajd 11 | 5 minut na pierwszą prośbę z 4 elementami, anonimizację i ocenę to za mało dla osób, które robią to pierwszy raz; 1 minuta na głosy i policzenie ok. 40 wpisów z czatu jest nierealna | Ankieta Teams (wygrywa, remis, przegrywa) przygotowana przed szkoleniem jako sposób podstawowy, nie plan B; próba 7 min kosztem bloku 0:38–0:46 (tam jest bufor) |
| P1 | ważne | notatki slajdów 12 i 13; agenda 0:38–0:54 | 16 minut na dwa slajdy, a notatki dają ok. 2 min mówienia i dwa pytania w czacie. Nie wiem, jak omówić odpowiedzi (np. „liczba osób na C albo D”) ani co powiedzieć, gdy padną pytania o ścieżki | Dopisać przebieg omówienia (co z odpowiedzi czytam, jaki wniosek mówię) albo skrócić blok 0:38–0:46 do 5 min i dać 3 min ćwiczeniu |
| P5 | ważne | konspekt „Ryzyka i plan B” | Brak wariantu na opóźniony start (np. 10 min) i na ciszę w czacie przy pytaniach do sali | Dopisać: przy opóźnieniu skrócić slajd 5 do 2 min, slajdy 6–8 do 6 min, slajd 12 do 4 min, ćwiczenia nie skracać; przy ciszy zamienić pytanie otwarte na ankietę albo „wpisz 1, jeśli…” |
| P1 | drobne | slajd 21, slajd 27, notatki slajdów 7 i 14; konspekt „Pytania otwarte” | Treści autorskie: „mój pierwszy system”, „mój warsztat”, „własny pomiar” i „własny przykład w 60 sekund”. Trener zastępczy nie ma czego opowiedzieć | W notatkach zdanie dla innego prowadzącego: „pomiń albo opowiedz własny przykład według tego samego schematu” |
| S6 | drobne | notatka slajdu 15 | „Potem pytania z czatu” wypada po 60. minucie; nie wiadomo, czy zostać dłużej | Napisać wprost: pytania po zakończeniu przez 5 min dla chętnych albo zebrane w czacie i odesłane mailem |
| S4 | drobne | slajd 13; slajd 14 krok 2; `materialy/sciaga-00.md` | Tytuł „Jedno pytanie do zespołu na każdą obawę”, ale przy „Jawność” nie ma pytania; slajd 14 każe zadać „pytanie z poprzedniego slajdu”. Ściąga ma pytanie „Jak mówimy o pracy zrobionej z AI?” | Wpisać to pytanie na slajd 13 |
| S4 | drobne | slajd 12 i jego notatka; agenda „ścieżki A–D” | Na slajdzie nie ma liter ścieżek ani modułu 10, notatka mówi o ścieżkach C i D i projekcie 10 | Dodać litery ścieżek na slajdzie albo usunąć „A–D” z agendy |
| S4 | drobne | slajd 10 („Szczebel 2”), slajdy 18–19 („szczebel 3/4”) | Pozostałość drabiny z v3; drabina na slajdzie 12 jest teraz w numerach modułów | Usunąć „szczebel” z etykiet albo dopasować do slajdu 12 |
| P3 | drobne | `materialy/claude-docs/nagrania-demo-i-test-hashtagow.md` | Protokół mówi o slajdach „v2” i „v3” i czterech klipach; w v4 potrzebne są dwa (klipy 3 i 4 tylko w appendixie) | Dopisać na górze: „dla v4 obowiązkowe klipy 1 i 2” |
| P3 | drobne | konspekt „Przygotowanie trenera” | Brak ustawień spotkania: współprowadzący do czytania czatu przy 40 osobach, udostępnianie z dźwiękiem, gotowe ankiety Teams | Dopisać 3 punkty do listy przygotowania |
| D3 | drobne | konspekt „Fakty o narzędziach sprawdzone” | Sprawdzone 2026-12-13; data edycji nieznana, więc nie wiem, czy mieści się w 30 dniach | Wpisać datę edycji; przy dacie po 2027-01-12 powtórzyć weryfikację |

## Pytania do autora

- Kiedy jest pierwsza edycja (data na okładkę i do terminu weryfikacji faktów)?
- Czy przy braku nagrań wolno zrobić pokaz na żywo, i na którym koncie (bez licencji)?
- Gdzie jest arkusz cyklu i kto do niego pisze? Kto robi ankiety przed i po oraz wysyła ankietę „przed” dzień wcześniej?
- Co dokładnie jest w „pakiecie startowym” i gdzie leżą opisy ścieżek?
- Jaka jest tymczasowa zasada „co wolno wkleić” do czasu decyzji działu bezpieczeństwa?
- Która notatka i który prompt są obowiązujące dla pokazu: ze slajdu 2, z protokołu nagrań czy notatka ćwiczeniowa?
- Czy szkolenie ma współprowadzącego do czatu, i czy można zostać 5 minut po czasie na pytania?
- Czy inny prowadzący ma pomijać slajdy autorskie (21, 27) i własny przykład z notatki slajdu 14?

## Uwagi do narzędzi

- `audyt.py --pakiet trener` pokazuje „Notatki: (brak)” przy każdym slajdzie, choć HTML ma notatki w `<aside>`. W `deck_text` blok `<aside>…</aside>` jest wyciągany poprawnie, ale potem trafia do `strip_html(a)`, a ta funkcja najpierw usuwa całe `<aside>…</aside>`, więc z notatki zostaje pusty tekst. Wystarczy przed `strip_html` zdjąć same znaczniki `<aside>` i `</aside>`. Do poprawy w osobnym kroku (nie w tym przeglądzie).

## Odpowiedź redakcji (2026-12-13, runda 1)

| Pozycja | Decyzja |
| --- | --- |
| S5 blokujące: brak nagrań i planu B | poprawiam: plan B opisany w notatkach slajdów 2 i 10 i w „Ryzyka i plan B” (pokaz na żywo na notatce ćwiczeniowej; drugi klip opowiedziany ze slajdu); scenariusz nagrań v4; nagranie zostaje zadaniem dla Adriana |
| P7 arkusz i ankiety | poprawiam: ankieta „przed” dzień wcześniej, „po” w 0:57–0:58; arkusz cyklu zostaje pytaniem do człowieka |
| P6 linki, pakiet startowy | poprawiam skład pakietu (konspekt); linki pytaniem do człowieka |
| P3 dane zielone | poprawiam: zasada danych na dziś |
| S4 trzy wersje notatki | poprawiam: jedna notatka i jeden prompt (slajd 2, notatki, scenariusz nagrań, klucz) |
| C6 test klucza | pytanie do człowieka |
| C4 5 min za mało, liczenie głosów | poprawiam: 7 min próby, ćwiczenie 16 min, ankieta Teams jako podstawa |
| P1 bloki 0:38–0:54 słabo opisane | poprawiam: cykl 6 min z ankietą, lider 8 min z przebiegiem 3 + 3 + 2 |
| P5 opóźniony start, cisza w czacie | poprawiam: dwa nowe wiersze ryzyk |
| drobne: treści osobiste, pytania po 60. minucie, pytanie „Jawność”, ścieżki A–D, „szczebel”, protokół, ustawienia spotkania, data edycji | poprawiam |
