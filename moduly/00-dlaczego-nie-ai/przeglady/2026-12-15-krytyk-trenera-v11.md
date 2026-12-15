# Krytyk trenera: 00. Dlaczego (nie) AI? (2026-12-15), talia v11

Werdykt: poprowadzę po poprawkach
Bilans czasu: plan 30 min (27:15 treści + 2:45 bufora na pytania), próba około 32:45 (deficyt około 5:30 przed buforem, około 2:45 po zjedzeniu całego bufora)
Mówienie: łącznie około 15 min (w tym około 5,5 min pokazów na żywo), najdłuższy odcinek około 3 min (slajdy 3–5)

Podstawa: pakiet `audyt.py --modul 00 --pakiet trener` i pliki, do których linkuje (scenariusz pokazu, teksty do czatu, notatka i mail ćwiczeniowy, materiał po szkoleniu, README i scenariusz animacji, `slajdy/v11/`). Raporty z `przeglady/` nie czytane.

Ogólnie: materiał jest bardzo dobrze przygotowany do przekazania. Każdy slajd ma minutę, co mówić, przejście i plan B; scenariusz pokazu przewiduje trzy warianty „Copilot odpowie inaczej”; są teksty do wklejenia w kolejności i plan na opóźnienie 5 i 10 minut. Wieczorem przed szkoleniem zatrzymują mnie jednak rzeczy, których nie da się zrobić z samego repo (zrzuty do planu B, dostęp do klipu i talii żywej, linki), a na zegarze talia realnie nie mieści się w 30 minutach.

## Przygotowanie

| Co | Skąd wiem | Brakuje |
| --- | --- | --- |
| Konto firmowe w Copilot Chat (Teams), pusta rozmowa, powiększenie 150% | konspekt „Przygotowanie trenera”, scenariusz pokazu | nic |
| Notatka do pokazu i teksty pokazów 2 i 3 | `materialy/notatka-cwiczeniowa.md`, `materialy/teksty-do-czatu.md` | nic; gotowe do kopiowania |
| Zrzuty trzech odpowiedzi jako plan B pokazów | scenariusz pokazu, „Przygotowanie” i „Plan B” | zrzutów nie ma w repo; muszę je zrobić sam wieczorem. Jeśli próba się nie uda, nie mam żadnego planu B do trzech pokazów (P3, S5) |
| Zmierzony czas pokazów 2 i 3 | scenariusz pokazu, slajd 10 („zwykle 3–4 minuty”) | liczba nie jest z próby; to jest argument na „szybciej sam”, a nikt go nie zmierzył (P3) |
| Talia żywa w Claude (jedyna, która odtwarza klip) | konspekt: link do artefaktu | nie wiem, czy jako trener zastępczy mam do niej dostęp (artefakt autora); lokalny HTML i PDF mają tylko plakat (P3) |
| Klip „Każde zdanie zawęża” MP4 | README animacji: pliki projektu Claude `szkolenia-ai/kick-off-v11/` | dostęp do plików projektu autora nieopisany; klip jest podglądem 480p „do akceptacji kadrów”, nie wiem, czy wolno go grać na sali (P3, P1) |
| Pięć ankiet przygotowanych w spotkaniu Teams | konspekt „Pomiar”, teksty do czatu (tabela z minutami i odpowiedziami) | nic co do treści; nie wiadomo, czy spotkanie będzie zwykłe czy town hall (pytanie otwarte) |
| Link do piątkowej ankiety tygodnia i do zapisów na 01 | teksty do czatu, bloki 6 i 7 | `[link do piątkowej ankiety]`, `[link do zapisów]` niewypełnione; bez nich nie wyślę wiadomości po spotkaniu, a to jest miara sukcesu (P6, P7) |
| Muzyka do pracy w ćwiczeniu | notatka slajdu 12: „znak w prawym dolnym rogu” | w lokalnym HTML slajdu 12 nie ma znaku ani pliku audio; nie wiem, skąd muzyka i jak ją puścić z dźwiękiem w Teams (P3) |
| Współprowadzący przy grupie powyżej 40 osób | konspekt, „Liczba osób” i „Pytania otwarte” | nie wskazany; kick-off „dla wszystkich” najpewniej przekroczy 40 osób, a wtedy sam uruchamiam 5 ankiet, wklejam 6 bloków i czytam czat przy udostępnionym ekranie (P3) |
| Materiał po szkoleniu (PDF) | `materialy/po-szkoleniu.pdf` | nic |
| Fakty o Copilot Chat (appendix) | sprawdzone 13.12.2026, instrukcja „tydzień przed” | nic na jutro |
| Zasada danych na dziś | konspekt, notatka slajdu 12, blok „Ćwiczenie” | nic |

## Próba generalna

Czas mówienia liczony z notatek (około 130 słów na minutę) plus pisanie i czekanie na Copilota, uruchomienie ankiety i przełączanie okien.

| Czas | Blok | Mówienie (min) | Bufor | Uwaga |
| --- | --- | --- | --- | --- |
| 0:00–2:00 | 1. Piątek 16:40, pokaz 1, ankieta | 1,5 | −0:30 | Wpisanie zdania, generowanie, czytanie, uruchomienie ankiety i odczyt wyniku: realnie 2:30. Notatka mówi o „ankiecie »przed« wklejonej do czatu przed startem”, a blok 1 tekstów do czatu nie ma ankiety; ankieta idzie w Teams o 1:30 |
| 2:00–3:00 | 2. Tydzień, ankieta, czat | 1 | −1:00 | W jednej minucie: ankieta (druga w ciągu 30 s), pięć dni ze zdaniem o sprawdzaniu, pytanie na czat, 2–3 odpowiedzi, dopisanie zadania z czatu, klik. Realnie 2:00 |
| 3:00–4:00 | 3. Dowód 17 000 000 → 76 000 | 1 | 0:00 | Notatka gotowa słowo w słowo, z tym, czego nie mówić |
| 4:00–5:00 | 4. Pytanie i zdanie główne | 0,8 | 0:00 | Obietnica i plan w notatce (S6 spełnione) |
| 5:00–6:30 | 5. Co ginie po drodze | 1,25 | +0:15 | Bez pytania do sali; od slajdu 3 do 5 mówię ciągiem około 3 min (w normie A2) |
| 6:30–8:00 | 6. Cukiernik, czat | 1 | −0:30 | 40 s czatu, czytanie i grupowanie słowami, cztery kliki z nazwami, puenta: realnie 2:00 |
| 8:00–10:00 | 7. Pokaz 2 | 1,5 | −0:30 | Przełączenie, wklejenie, generowanie, czytanie dwóch miejsc, przewinięcie do ogólnika, czat, zdanie o danych: 2:30. Niejasne, czy blok „pokaz 2” wklejam też do czatu spotkania |
| 10:00–10:45 | 8. Ankieta przewidywania | 0,3 | −0:15 | 30 s ankiety plus uruchomienie i odczyt |
| 10:45–11:30 | 9. Klip 45 s | 0,5 | −0:15 | Klip trwa tyle co blok; klik i przejście dokładają 15 s. Działa tylko w talii żywej |
| 11:30–13:30 | 10. Pokaz 3, dwie uwagi, zegar | 1,5 | −1:00 | Dwie uwagi z generowaniem, pytanie do sali, ewentualna trzecia uwaga, czas i wynik ankiety: realnie 3:00. Zegar „od początku pokazu 2” obejmie też ankietę i klip (razem 5:30, nie „3–4 minuty”) |
| 13:30–15:00 | 11. Zawsze sprawdzasz | 1,75 | −0:45 | Pięć wierszy, przeczytanie maila na głos „jak Ania” (z którego ekranu? slajd jest na ekranie, mail jest w Copilocie), ostatni klik, czat i odpowiedź: 2:15 |
| 15:00–24:00 | 12. Ćwiczenie i ankieta | 1 | 0:00 | Mieści się tylko z twardym cięciem z planu B. Zegar w notatce slajdu (0–1, 1–4, 4–7, 7–8) inny niż w pliku ćwiczenia (0–1 wprowadzenie, 1–2, 2–5, 5–7, 7–8, 8–9 ankieta) |
| 24:00–26:00 | 13. Wynik sali | 1 | 0:00 | Dobrze opisane, z wariantem „teza nie przeszła” |
| 26:00–26:45 | 14. Karta na jutro | 0,5 | −0:15 | Wklejenie bloku, wezwanie, 20 s czatu |
| 26:45–27:15 | 15. Klamra, ankieta „po” | 0,3 | −0:15 | 30 s ankiety po klamrze |
| 27:15–30:00 | Pytania z czatu | 0 | +2:45 | Zjedzone w całości przez deficyty |

Suma deficytów około 5:30 na 30 minut (próg 5 na 60 przekroczony ponad dwukrotnie). Po zjedzeniu bufora kończę około 32:45; w praktyce tnę klamrę albo ankietę „po”, czyli pomiar i zakończenie.

Wątek (A1, A6): notatki prowadzącego v11 mają nagłówki aktów, przejścia są zdaniem w każdej notatce, klamra piątku domyka opowieść. Metafora tortu ma jeden beat z założenia i nie musi wracać. Brak oznaczonych miejsc na własną historię prowadzącego; przy kick-offie opartym na pokazie to nie przeszkadza.

## Trudne momenty

| Sytuacja | Co mówią materiały | Ocena |
| --- | --- | --- |
| 1. Copilot nie działa albo wylogował w trakcie pokazu | zrzuty z próby generalnej, w tej samej kolejności; zdanie „to z wczorajszej próby” | plan dobry, ale zależy od zrzutów, których jeszcze nie ma |
| 2. „To był Claude u matematyków, nie nasz Copilot” | notatka slajdu 3, appendix 17, „Ryzyka i plan B” (ekspert podważa zestawienie) | gotowa odpowiedź; mówimy to pierwsi |
| 3. „Czy wolno mi wkleić dane klienta?” | zasada danych na dziś, zdanie o danych w pokazie 2, zielone/żółte/czerwone w module 01 | wystarczy na kick-off |
| 5. Część sali nie ma dostępu do Copilota | plan B ćwiczenia: prośba i uwagi w notatniku, bez głosu | dobre; brak wskazówki, co zrobić z wynikiem ankiety, jeśli dużo osób nie głosuje |
| 7. Opóźnienie 10 minut | lista cięć w „Ryzyka i plan B” | dobre, konkretne |
| 11. Uczestnik czuje się ośmieszony wynikiem | ankieta anonimowa, zgłoszenia na czacie dobrowolne | slajd 13 po kliku mówi „Różnicę zrobiła praca. Albo jej brak.”, także gdy przeważa „gorszy”; to brzmi jak wina sali (uwaga niżej) |
| 12. „Czy AI zabierze nam pracę?” | gotowe zdanie bez prognozy, link do debaty MO-B1 | dobre |

## Uwagi

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| P1 | ważne | `slajdy/v11`, slajdy 1, 2, 6, 7, 10, 11; agenda w `README.md` | Na papierze agenda sumuje się do 30 min, ale na zegarze bloki z pokazami, ankietami i czatem trwają dłużej niż przydział; deficyt około 5:30, bufor 2:45, koniec około 32:45. Najbardziej: slajd 2 (ankieta, pięć dni, czat w 1 min) i slajd 10 (dwie uwagi z generowaniem i pytaniem do sali w 2 min) | Zmierzyć na próbie generalnej i przydzielić minuty z pomiaru; z góry zdecydować, co wypada przy deficycie (np. ankieta na slajdzie 2 albo czat na slajdzie 11), nie tylko przy opóźnionym starcie |
| P3 | ważne | `materialy/scenariusz-pokazu.md`, „Plan B”; S5 | Planem B trzech pokazów są zrzuty z próby, których nie ma w repo; trener zastępczy musi je zrobić wieczorem, a jeśli Copilot nie działa także wieczorem, nie ma nic | Dołożyć do repo zrzuty (albo nagranie 60–90 s) z jednej próby, z datą, jako plan B awaryjny |
| P3 | ważne | `README.md` (nagłówek), `animacje/pilot-przestrzen-odpowiedzi/README.md` | Klip gra tylko w talii żywej w Claude, a MP4 leży w plikach projektu autora; nie wiem, czy mam do nich dostęp i czy podgląd 480p „do akceptacji” wolno pokazać | Dopisać, jak trener zastępczy dostaje talię żywą i MP4 (albo wskazać, że prowadzi z lokalnego HTML z plakatem i puentą słowami) i jaki status klipu dopuszcza pokaz |
| P1 | ważne | notatka slajdu 10, `materialy/scenariusz-pokazu.md` | „Podaj czas od początku pokazu 2 (zwykle 3–4 minuty)”: zegar włączony o 8:00 do 13:30 pokaże około 5:30, bo obejmuje ankietę i klip; liczba „3–4” nie pochodzi z próby. To główna odpowiedź na „szybciej sam napiszę” | Napisać, czy zatrzymuję zegar na ankietę i klip, albo mierzyć tylko czas w Copilocie; liczbę wpisać z próby |
| C4 | ważne | notatka slajdu 12 vs `cwiczenia/cw-01-jedna-rozmowa.md`, „Przebieg” | Dwa różne zegary ćwiczenia: notatka 0–1 jedno zdanie, 1–4 prośba, 4–7 uwagi, 7–8 sprawdzenie; plik 0–1 wprowadzenie, 1–2 zdanie, 2–5 prośba, 5–7 uwagi, 7–8 sprawdzenie, 8–9 ankieta. Komunikaty „Teraz cztery części / uwagi / sprawdź” padają w innych minutach | Jedna wersja zegara w obu miejscach |
| C6 | ważne | `cwiczenia/cw-01-jedna-rozmowa.md`, „Klucz” | Klucz „napisany 2026-12-15 bez testu w Copilot Chat”; nie wiem, ile naprawdę trwa jedna rozmowa na mailu ćwiczeniowym ani co Copilot odpowie | Test w narzędziu docelowym z zapisanym czasem i datą |
| P6 | ważne | `materialy/teksty-do-czatu.md`, bloki 6 i 7 | `[link do piątkowej ankiety]` i `[link do zapisów]` niewypełnione; bez nich wiadomość po spotkaniu nie zadziała, a piątkowa ankieta to miara sukcesu modułu | Linki albo instrukcja, kto je tworzy i gdzie (formularz, właściciel) |
| P3 | ważne | `README.md`, „Liczba osób”, „Pytania otwarte” | Współprowadzący dla grupy powyżej 40 osób nie wskazany, a kick-off „dla wszystkich” prawie na pewno przekroczy 40. Sam nie uruchomię 5 ankiet, nie wkleję 6 bloków i nie przeczytam czatu przy udostępnionym Copilocie | Wskazać osobę albo opisać wariant jednoosobowy (np. mniej ankiet) |
| P5 | ważne | slajd 13 (`wynik`), odsłona „Albo jej brak.” | Gdy przeważa „tak samo” albo „gorszy”, notatka każe powiedzieć „teza nie przeszła”, ale slajd i tak odsłania „Różnicę zrobiła praca. Albo jej brak.”, co sala usłyszy jako „nie pracowaliście” | Napisać w notatce, że przy wyniku przeciw tezie nie klikam tej odsłony (albo dać drugi wariant tekstu) |
| P3 | drobne | notatka slajdu 12 | „Muzyka do pracy: znak w prawym dolnym rogu”: w lokalnym HTML nie ma znaku ani pliku; nie wiem, skąd muzyka | Wskazać plik i sposób odtworzenia z dźwiękiem w Teams albo usunąć zdanie |
| S4 | drobne | notatka slajdu 1 | „Ankietę »przed« … wkleiłeś do czatu przed startem”, a blok 1 tekstów do czatu nie ma ankiety; ankieta idzie w Teams o 1:30 | Ujednolicić |
| S4 | drobne | notatka slajdu 10 | Gotowe zdanie „Większość z Was mówiła »tak«. Prawie.” zakłada wynik ankiety przewidywania; brak wariantu, gdy większość powie „nie” | Dopisać wariant |
| S4 | drobne | notatka slajdu 11 | „Przeczytaj [mail] raz na głos jak Ania”: na ekranie jest slajd skali, mail jest w Copilocie; nie wiem, czy przełączam ekran | Dopisać przełączenie albo czytać z pamięci |
| P1 | drobne | `materialy/teksty-do-czatu.md` (tabela ankiet), `materialy/scenariusz-pokazu.md`, „Najsilniejszy kontrargument” w `README.md` | Numery beatów (pokaz 2 = beat 6, ćwiczenie = beat 11) różnią się od numerów slajdów (7, 12); przy trzech otwartych plikach w trakcie łatwo się pomylić | Podawać numery slajdów albo oba |
| S4 | drobne | notatka slajdu 7 | „Ten sam tekst jest w czacie do skopiowania”: nie wiem, czy to ja wklejam blok „pokaz 2” do czatu spotkania, czy tylko kopiuję go do Copilota | Doprecyzować |

Blokujących nie ma, pod warunkiem że wieczorem uda się próba generalna z zrzutami. Bez zrzutów uwaga P3 o planie B pokazów staje się blokująca.

## Pytania do autora

- Czy jako trener zastępczy mam dostęp do talii żywej w Claude i do MP4 w plikach projektu? Jeśli nie, prowadzę z lokalnego HTML i mówię puentę klipu przy plakacie?
- Czy klip w podglądzie 480p (kadry nieprzyjęte) wolno pokazać na sali?
- Na slajdzie 10: zegar mierzy cały czas od 8:00 czy tylko czas w Copilocie?
- Skąd jest muzyka do pracy w ćwiczeniu i jak ją puścić z dźwiękiem w Teams?
- Kto jest współprowadzącym i kto tworzy piątkową ankietę oraz link do zapisów na 01?
- Zwykłe spotkanie Teams czy town hall?
- Który zegar ćwiczenia obowiązuje: z notatki slajdu czy z pliku ćwiczenia?
