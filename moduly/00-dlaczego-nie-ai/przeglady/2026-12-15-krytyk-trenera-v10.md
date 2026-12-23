# Krytyk trenera: 00. Dlaczego (nie) AI? (2026-12-15, talia v10)

Werdykt: poprowadzę po poprawkach
Bilans czasu: plan 30 min (28 min przebiegu + 2 min zapasu), próba około 32 min (deficyt około 4 min w przebiegu; zapas go nie pokrywa, brakuje około 2 min)
Mówienie: łącznie około 15–16 min, najdłuższy odcinek około 3 min ciągłego mówienia, ale najdłuższy odcinek bez pytania do sali około 5,5–6 min (od pytania przy slajdzie 6, ok. 5:15, do ankiety „kubełek” przy slajdzie 10, ok. 11:00)

Materiał: pakiet trenera (`audyt.py --modul 00 --pakiet trener`), notatki w `slajdy/v10/zrodlo/slides/*.html` i `slajdy/v10/notatki-prowadzacego-v10.md`, `materialy/teksty-do-czatu.md`, `materialy/mail-cwiczeniowy.md`, `materialy/prompt-notatka-ze-spotkania.md`, scenariusze trzech animacji, `slajdy/v10/kontrola/`. Tempo mówienia liczone przy około 130 słowach na minutę, plus 1–2 min na blok na przełączanie okien i ankiety Teams.

## Przygotowanie

| Co | Skąd wiem | Brakuje |
| --- | --- | --- |
| Talia v10 z klipami do pokazania (wersja żywa) | konspekt „Materiały”: `slajdy/v10/`; plan slajdów: „wersja żywa: ARTEFAKT_V10” | Link do artefaktu v10 nie istnieje (zastępnik `ARTEFAKT_V10`); nagłówek konspektu nadal wskazuje v9 i jej artefakt. Lokalny HTML i PDF mają tylko plakaty klipów, więc z repo nie odtworzę żadnej animacji |
| Klip „Koszt próby” (slajd 5) | notatka slajdu 5, `animacje/koszt-proby/scenariusz.md` | W repo tylko podgląd 480p; render 1080p z muzyką nie powstał, kadry v4 czekają na akceptację; `data-video` wskazuje zasób `a000…0004`, którego nie ma w `zrodlo/zasoby.json` |
| Klipy „Przestrzeń odpowiedzi” i „Zostać czy odpuścić” | notatki slajdów 7 i 12; konspekt: MP4 w plikach projektu `szkolenia-ai/animacje/00-kick-off/` | Nie wiem, jak trener zastępczy dostaje się do „plików projektu” (gdzie, kto daje dostęp) |
| Muzyka do pracy w ćwiczeniu | notatka slajdu 11: „kliknij znak w prawym dolnym rogu” | Działa tylko w artefakcie (którego linku nie ma); brak informacji, skąd wziąć motyw, gdy prowadzę z lokalnego HTML |
| Pięć ankiet Teams | „Przygotowanie trenera”: treść, kolejność i minuty | Kompletne. Nie wiadomo, czy spotkanie to zwykłe spotkanie, czy town hall (pytanie otwarte), a od tego zależy, czy ankiety w ogóle zadziałają |
| Teksty do czatu | `materialy/teksty-do-czatu.md`, bloki 1–6 | Linki w bloku 5 i 6: piątkowa ankieta i zapisy na 01 to `[link…]` (pytanie otwarte, właściciel: Adrian) |
| Konto Copilot Chat i test ćwiczenia | ćwiczenie, „Klucz” | Klucz napisany 14.12 bez testu w Copilot Chat; brak czasu dwóch prób zmierzonego w narzędziu |
| Plan B ćwiczenia (zrzuty dwóch odpowiedzi) | ćwiczenie, „Plan B” | Zrzutów nie ma; plan B to pokaz na żywo, który zależy od tego samego narzędzia |
| Materiał po szkoleniu | `materialy/po-szkoleniu.pdf`, blok 6 | Jest. Ale blok 4 i 5 tekstów do czatu oraz notatki slajdów 13 i 14 obiecują „ściągę”, a konspekt mówi, że ściąga jest zastąpiona |
| Fakty o Copilot Chat i licencjach | konspekt: sprawdzone 2026-12-13, powtórzyć tydzień przed | Notatka slajdu 6 podaje „sprawdzone 15.12.2026”, appendix 19 „13.12.2026”; nie wiem, której daty się trzymać |
| Cytat Tao | notatka slajdu 9, zrodla.md | Minuta w nagraniu niesprawdzona; notatka każe mówić „mniej więcej tak” (to wystarczy na jutro) |
| Współprowadzący przy ponad 40 osobach | konspekt | Nie wiadomo kto (pytanie otwarte) |
| Zgoda na wersję v10 | konspekt „Status”: v10 do akceptacji trenera | Nie wiem, czy mam prowadzić v10, czy v9 |

## Próba generalna

| Czas | Blok | Mówienie (min) | Bufor | Uwaga |
| --- | --- | --- | --- | --- |
| 0:00–0:02 | Slajdy 1–2: „Poproszę tort.”, pytanie na czat | 1,2 | 0 | Obietnica i plan w notatce slajdu 1 (S6 spełnione). Czat 40 s, plan na ciszę jest. Wiem, co mówić i jak przejść |
| 0:02–0:05 | Slajdy 3–5: chmurka, model komunikacji, klip „Koszt próby” | 2,0 (+0,75 klip) | −0,3 | Slajd 3: chmurka (ok. 45 słów) czytana na głos + ok. 65 słów notatki w 45 s, nie mieści się. Slajd 4: ok. 105 słów i 4 kliki w 45 s. Klip „Koszt próby” nie ma renderu do pokazania; w klipie kubełki idą w kolejności forma, kontekst, zasady, oczekiwanie, a notatka tego nie mówi |
| 0:05–0:08 | Slajdy 6–8: mail w Teams, klip „Przestrzeń odpowiedzi”, prompt do notatki | 2,2 (+0,75 klip) | −0,5 | Slajd 6: pytanie na czat bez czasu na odpowiedzi i akapit o licencjach (ok. 90 słów) w 1 min. Slajd 8: czytanie czterech linijek promptu i instrukcja z transkrypcją (ok. 140 słów) w 1 min. Klip mówi „trzecia próba”, a ćwiczenie ma dwie; brak zdania-mostu |
| 0:08–0:12 | Slajdy 9–10: Riemann i Tao, „Jedna rama. Trzy skale.”, ankieta „kubełek”, teza | 3,3 | −0,5 | Slajd 9: ok. 220 słów i 4 kliki w 2 min, mieści się na styk. Slajd 10: ok. 160 słów, uruchomienie ankiety, 30 s głosowania, odczyt wyniku, kontrargument i teza w 2 min to za mało. Od ok. 5:15 do ok. 11:00 żadnego pytania do sali (A2) |
| 0:12–0:22 | Slajd 11: ćwiczenie | 2,5 | −1,0 | Minuta 0–1 jest przeładowana: dwa bloki do czatu, zasada danych, teza, klik muzyki. Próba 2 w 4 min (znaleźć zadanie, napisać cztery linijki, przeczytać odpowiedź) jest realna tylko dla osób, które mają zadanie gotowe. Omówienie 2 min z odczytem ankiety i 2–3 linijkami z czatu to minimum. Klucz bez testu (C6) |
| 0:22–0:24 | Slajd 12: klip „Zostać czy odpuścić”, granica, pytanie na czat | 1,4 (+0,75 klip) | −0,5 | Pytanie na czat „jedno zadanie, przy którym AI przegrywa” nie ma czasu na odpowiedzi. Plan B w tej samej notatce mówi raz „następny slajd pokazuje to samo”, raz „kadr z appendixu”; następny slajd to karta na jutro |
| 0:24–0:25 | Slajd 13: karta na jutro | 0,6 | 0 | Pół minuty ciszy na wypełnienie, pytanie dla liderów. Mieści się |
| 0:25–0:26 | Slajd 14: wędka, ankieta | 1,0 | −0,7 | Osiem pozycji po jednym zdaniu (ok. 120 słów) i ankieta 30 s w 1 min |
| 0:26–0:28 | Slajd 15: klamra, wezwanie, ankieta „po”, zapisy | 1,1 | −0,3 | Ankieta „po” ma 3 pytania („minuta”), do tego wklejanie linku do zapisów, którego nie ma |
| 0:28–0:30 | Zapas: pytania z czatu | 0,5 | +2,0 | Zapas zjada deficyt z przebiegu; zostaje ok. −2 min |

Wątek (A1, A6): plan slajdów ma kolumnę „Akt”, notatki mają przejścia między slajdami i jasno zamykają metaforę na slajdzie 6 („Koniec metafory”), wracają do tortu w slajdzie 10 i w klamrze 15. W notatkach nie ma ani jednego miejsca na własną historię prowadzącego: wszystko jest napisane do powiedzenia słowo w słowo.

## Trudne momenty

| Sytuacja | Co mówią materiały | Ocena |
| --- | --- | --- |
| Klip się nie odtwarza / nie mam artefaktu z klipami | każdy klip ma plan B w notatce (dwa zdania przy kadrze startowym), dla „Zostać czy odpuścić” kadr w appendixie | Wystarczy na jedną awarię, ale nie na sytuację, w której nie mam linku do v10 i żaden klip nie gra; notatka slajdu 12 wskazuje zły slajd |
| Copilot Chat nie działa u części osób albo u mnie | ćwiczenie i „Ryzyka”: uczestnicy piszą prośby w notatniku, trener w minucie 19 robi obie próby na żywo (ok. 90 s) | Jeśli Copilot nie działa u mnie, nie mam nic (zrzutów brak). 90 s pokazu w minucie 19 zjada ankietę i omówienie; nie wiem, jak przełączyć udostępnianie z talii na przeglądarkę |
| Teza upada: na czacie wygrywa jedno zdanie | konspekt i notatka 11: „powiem to na głos”, „to zadanie może zostać przy jednym zdaniu” | Częściowo. Brak dwóch zdań, co to znaczy dla klamry „Jedno zadanie dziennie. Trzy próby.”, która następuje 6 min później |
| Opóźnienie startu o 5 lub 10 min | „Ryzyka”: co skrócić przy 2, 5 i 10 min | Dobre. Przy 10 min pozycja „ćwiczenie bez próby 3” jest nieaktualna (próba 3 jest już opcjonalna), więc realnie nic tam nie zyskuję |
| Sceptyk: „szybciej zrobię sam”, „AI zmyśla”, ekspert od Riemanna lub Shannona, „AI zabierze pracę”, „u nas AI zakazane” | „Najsilniejszy kontrargument”, „Ryzyka”, notatki 4, 9, 10 | Dobrze opisane, ze zdaniami do powiedzenia |

## Uwagi

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| P3 | ważne | `slajdy/README.md` („wersja żywa: ARTEFAKT_V10”), nagłówek `README.md` konspektu | Brak linku do artefaktu v10; nagłówek konspektu nadal mówi „Wersja 9”, wskazuje `slajdy/v9`, jej artefakt i szkielet v7. Lokalny HTML i PDF mają tylko plakaty, więc bez linku nie odtworzę żadnej z trzech animacji | Wpisać link do artefaktu v10 w plan slajdów i w nagłówek konspektu; nagłówek przepisać na v10 i szkielet v10; dopisać w „Przygotowaniu”, jak prowadzący dostaje dostęp do artefaktu i do „plików projektu” z MP4 |
| S5 | ważne | slajd 5 `koszt`, `animacje/koszt-proby/` | Klip „Koszt próby” istnieje tylko jako podgląd 480p do akceptacji; zasób wideo w talii (`a000…0004`) nie ma wpisu w `zasoby.json`. Konspekt: v10 „do akceptacji trenera” | Przed edycją: akceptacja kadrów, render 1080p z muzyką i podpięcie pod slajd; do tego czasu w notatce jasno: „prowadzisz z planem B” albo wskazać v9 z klipem 90 s |
| C6 | ważne | `cwiczenia/cw-01-trzy-proby.md`, „Klucz” | Klucz napisany bez testu w Copilot Chat; nie wiadomo, ile realnie trwają dwie próby i czy różnica wyników na mailu ćwiczeniowym jest widoczna. Od tego zależy teza i wynik ankiety | Przejść ćwiczenie w Copilot Chat bez licencji M365 Copilot na mailu i notatce, zapisać czas, obie odpowiedzi i datę testu |
| C7 | ważne | ćwiczenie „Plan B”, konspekt „Ryzyka” (Copilot nie działa) | Plan B to pokaz na żywo w tym samym narzędziu, bez zrzutów i bez nagrania (S5: demo na żywo tylko z nagraniem jako planem B). 90 s pokazu w minucie 19 zderza się z ankietą; brak instrukcji przełączenia udostępniania | Dołączyć zrzuty dwóch odpowiedzi (z testu z C6) do talii albo appendixu i w planie B pokazywać je zamiast pokazu na żywo; przesunąć pokaz na minutę 17–18 |
| P2 | ważne | agenda, slajdy 3–4, 6, 8, 10, 14 | Notatki mają więcej słów, niż mieszczą minuty: slajdy 3–4 ok. 215 słów w 1,5 min, slajd 8 ok. 140 w 1 min, slajd 10 ok. 160 słów plus ankieta w 2 min, slajd 14 ok. 120 słów plus ankieta w 1 min. Suma deficytów ok. 4 min na 30 (ponad 5 min na 60); zapas 2 min nie wystarcza | Skrócić notatki do tego, co mieści się w minutach: slajd 8 bez instrukcji transkrypcji (jest w materiale po szkoleniu), slajd 14 bez czytania ośmiu pozycji (tylko „lista w czacie” i ankieta), slajd 4 bez dopowiedzenia o kubełkach |
| A2 | ważne | slajdy 6–10 (ok. 5:15–11:00) | Najdłuższy odcinek bez pytania do sali ok. 5,5–6 min: Copilot, klip, prompt, Riemann, rama; konspekt deklaruje „około 4 minut” | Przenieść ankietę „kubełek” na slajd 8 (po przeczytaniu promptu) albo dodać jedno pytanie zamknięte na czat po slajdzie 9 |
| S4 | ważne | notatka slajdu 12 `zostac` | Plan B w środku notatki: „następny slajd pokazuje to samo jako dwie kolumny”; następny slajd to karta na jutro, kadr dwóch kolumn jest w appendixie (slajd 17). Na końcu ta sama notatka mówi poprawnie | Usunąć zdanie o „następnym slajdzie”, zostawić jedno: „Plan B: kadr »Gdzie zostaję, gdzie odpuszczam« z appendixu (slajd 17)” |
| P6 | ważne | `materialy/teksty-do-czatu.md` bloki 5 i 6; konspekt „Pytania otwarte” | Brak linków do piątkowej ankiety (miara sukcesu) i do zapisów na 01; bez piątkowej ankiety nie ma pomiaru, na którym opiera się wezwanie z klamry | Uzupełnić linki przed edycją albo opisać zastępczy sposób (np. formularz wysłany następnego dnia) i kto go tworzy |
| P3 | drobne | „Pytania otwarte”: forma spotkania | Nie wiadomo, czy to spotkanie Teams, czy town hall; plan B dla town hallu jest, ale nie wiem, który przygotować wieczorem | Rozstrzygnąć formę i wpisać ją w tabelę na górze konspektu |
| S4 | drobne | notatka slajdu 5 `koszt`, scenariusz „Koszt próby” beat 05 | W klipie linie rosną w kolejności forma, kontekst, zasady, oczekiwanie, a wszędzie indziej kontekst, forma, zasady, oczekiwanie; notatka tego nie mówi, a uczestnik może zapytać | Jedno zdanie w notatce („tort rośnie od formy, dlatego tu forma pierwsza; kolejność w prośbie nie ma znaczenia”) albo zmiana kolejności w klipie przy renderze 1080p |
| S4 | drobne | notatka slajdu 7 `przestrzen`, klamra slajd 15 | Klip i klamra mówią o „trzeciej próbie” i „trzech próbach”, ćwiczenie na sali ma dwie (trzecia opcjonalna); w notatkach brak zdania-mostu | Jedno zdanie przy slajdzie 7 albo 11: „Na sali robicie dwie próby; trzecia, poprawka w tej samej rozmowie, to Wasz tydzień” |
| P5 | drobne | konspekt i notatka slajdu 11 (teza upada) | Jest „powiem to na głos”, ale brak zdania, jak wtedy poprowadzić klamrę „Jedno zadanie dziennie. Trzy próby.” | Dopisać dwa zdania do „Ryzyk”: co mówię, gdy wygrywa jedno zdanie, i jak to łączę z wezwaniem |
| P5 | drobne | konspekt „Ryzyka”, opóźnienie o 10 min | „Ćwiczenie bez próby 3” jest z czasów v7; w v10 próba 3 jest opcjonalna, więc ten punkt nic nie oszczędza | Zastąpić konkretnym cięciem (np. omówienie ćwiczenia tylko wynik ankiety, slajd 9 tylko lewa strona) |
| P1 | drobne | teksty do czatu bloki 4 i 5, notatki slajdów 13 i 14 vs konspekt „Przygotowanie” | Teksty i notatki obiecują „ściągę”, a konspekt mówi, że `sciaga-00` jest zastąpiona przez `po-szkoleniu.pdf` | Ujednolicić na „materiał po szkoleniu (po-szkoleniu.pdf)” |
| D3 | drobne | notatka slajdu 6 vs slajd 19 i konspekt | Data sprawdzenia faktów o Copilot Chat: 15.12.2026 w notatce 6, 13.12.2026 na slajdzie 19 i w konspekcie | Jedna data we wszystkich trzech miejscach |
| A6 | drobne | notatki slajdów 1–15 | Notatki są w całości napisane do wypowiedzenia; nie ma miejsca na własną historię prowadzącego (np. swoją pierwszą nieudaną prośbę do AI) | Jedno miejsce, np. przy slajdzie 6: „Tu Twoja historia: kiedy jedno zdanie dało Ci ogólnik (20 s)” |
| P7 | drobne | konspekt „Pomiar”, „Pytania otwarte” | Nie wiadomo, kto zapisuje zbiorczy wynik ankiet do „Historii edycji” | Wpisać rolę (prowadzący albo współprowadzący) i termin |

## Pytania do autora

1. Czy jutro prowadzę v10, czy v9? Jeśli v10, gdzie jest link do artefaktu z klipami?
2. Czy „Koszt próby” ma być w ogóle pokazany, skoro 1080p nie powstał, czy od razu plan B przy plakacie?
3. Jak dostanę się do „plików projektu” `szkolenia-ai/animacje/00-kick-off/` i `szkolenia-ai/kick-off-v10/`?
4. Zwykłe spotkanie Teams czy town hall?
5. Kto jest współprowadzącym, jeśli zapisze się ponad 40 osób?
6. Skąd wezmę link do piątkowej ankiety i zapisów na 01, jeśli nie będzie ich do rana?
7. Czy ktoś przeszedł ćwiczenie w Copilot Chat bez licencji i ile trwały dwie próby?
