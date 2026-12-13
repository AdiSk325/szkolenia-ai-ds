# Plan slajdów: 05. Chapter Leader z AI

Prezentacja v1 jest w repo: [PDF](v1/prezentacja-v1.pdf), [HTML](v1/prezentacja-v1.html) i [notatki prowadzącego](v1/notatki-prowadzacego-v1.md). Wersja żywa: https://claude.ai/artifact/QnfE5hDSJVezPGTm9qtRT9. Slajd wspiera narrację (zasada 12, kryteria S7 i S8): bez czasu, numerów ćwiczeń, agendy i etykiet bloków; kolumna „Blok” jest dla prowadzącego, wyjaśnienia i zastrzeżenia są w notatkach, puenty na klik. Oznaczenie rodzaju źródła jest na slajdzie, pełne źródła w [materialy/zrodla.md](../materialy/zrodla.md).

| # | Blok | Myśl slajdu | Kadr | Źródło i oznaczenie | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Otwarcie | Zespół, który pracuje z AI | sam tytuł; obietnicę i plan mówi prowadzący | | v1 |
| 2 | Scenka | Ola oddaje raport. Co jej mówisz? | cztery wnioski z raportu, pytanie; ankieta | dane zmyślone | v1 |
| 3 | Scenka | Liczby nie ma w danych, a Ola nie wiedziała, czy wolno powiedzieć o AI | podświetlony wniosek, dwie odsłony na klik | | v1 |
| 4 | Po co zasady | Co trzeci użytkownik AI używa jej po cichu | jedna liczba: 31% | Deloitte UK 2026 [raport] | v1 |
| 5 | Po co zasady | Wsparcie liderów idzie w parze z nastawieniem do AI | 15% (bez silnego wsparcia) i 55% na klik | BCG 2025 [raport, związek, nie przyczyna] | v1 |
| 6 | Teza | Jedna strona zasad odpowiada na większość pytań, których ludzie boją się zadać | zdanie na kolorze | | v1 |
| 7 | Pokaż swoje | Lider pokazuje własne użycie pierwszy | prośba w dymku, „co sprawdziłem” na klik | przykład zastępczy: [materialy/przyklad-lidera.md](../materialy/przyklad-lidera.md) | v1, przykład do podmiany na własny |
| 8 | Trzy rozmowy | Strach, jawność, juniorzy: trzy pytania do zespołu | trzy kafle z pytaniami | | v1 |
| 9 | Ćwiczenie 1 | Kontrakt na jedną stronę: pięć pytań | pięć pytań, jedno zdanie instrukcji | | v1 |
| 10 | Ćwiczenie 1: test | Czy Wasz kontrakt odpowiada jasno na sześć pytań? | tabela sześciu pytań | wynik na żywo [własny pomiar] | v1 |
| 11 | Ocena pracy | Te same kryteria, pytania o drogę; za wynik odpowiada autor | trzy pytania, puenta na klik | | v1 |
| 12 | Juniorzy | Uczący się z AI wiedzą mniej: 67% i 50%, bez istotnego zysku na czasie | dwie liczby, druga na klik | Anthropic 2026 [badanie dostawcy, jedno źródło] | v1 |
| 13 | Ćwiczenie 2 | Czego Twój junior uczy się bez AI? | trzy kroki | | v1 |
| 14 | Granica | Gdzie lider nie używa AI | cztery przykłady | | v1 |
| 15 | Miary | Mierz zadania, nie ludzi | tabela trzech miar | | v1 |
| 16 | Ścieżki | Kogo wysyłasz dalej? | cztery kafle ścieżek | one-pagery ścieżek | v1 |
| 17 | Komunikacja zmiany | Podobny kierunek, burza tylko przy jednym | dwa cytaty, puenta na klik | Digital Commerce 360, Fortune 2025 [doniesienie] | v1 |
| 18 | Zamknięcie | Najbliższe 30 dni: rozmowa, kontrakt, dwie miary | trzy kroki; ankieta „po” | | v1 |
| 19 | Wędka | Gdzie szukać dalej | tabela pięciu kategorii | biblioteka materiałów otwartych | v1 |
| 20 | Klamra | Tak napisze Ola, gdy będzie wiedziała, że wolno | cytat, puenta na klik | | v1 |

## Appendix

Dowody, przykład i źródła (slajd oddzielający) · zatrudnienie młodszych w zawodach narażonych na AI (Stanford 2026, badanie, dokument roboczy) · 74% używa, 66% bez wskazówek (BCG 2026, raport) · polityka firmy a kontrakt zespołu · przykład kontraktu (zmyślony zespół) · źródła.

Do sprawdzenia przed edycją: źródła starsze niż 30 dni, doniesienia o Shopify i Duolingo, link do zasad danych firmy w szablonie kontraktu.

## Pliki

- `v1/prezentacja-v1.pdf`: 26 stron 16:9, do udostępniania i druku (bez notatek; odsłony na klik pokazane w całości).
- `v1/prezentacja-v1.html`: wszystkie slajdy na jednej stronie (fonty z Google Fonts, potrzebny internet).
- `v1/notatki-prowadzacego-v1.md`: notatki prelegenta z każdego slajdu, z minutami, pytaniami do sali i źródłami.
- `v1/zrodlo/`: pliki artefaktu Slides (`deck.json`, `deck.css`, `slides/*.html`, canvas 1920×1080, notatki w `<aside>`).

Z czego prezentować: z artefaktu w trybie prezentacji (odsłony na klik działają tylko tam) albo z pptx pobranego z artefaktu (Udostępnij, Eksport). PDF i HTML pokazują odsłony od razu; to plan B (szczegóły w „Przygotowanie trenera” konspektu).

Po zmianach w artefakcie eksport trzeba odświeżyć: pobrać pliki `project/` z artefaktu do `zrodlo/` i przebudować HTML, PDF i notatki skryptem z generatora projektu (`deck-export/build.py` i `pdf.js`).
