# Lista kontrolna audytu z przykładami

Przykłady pochodzą z przeglądów krytycznych modułów 00 i 01 (`moduly/0*/materialy/claude-docs/przeglad-krytyczny.md`) i z pierwszego uruchomienia `audyt.py` oraz skryptów kontrolnych (13.12.2026).

| ID | Pytanie | Przykład błędu |
| --- | --- | --- |
| T1 | Czy ten slajd jest potrzebny do zdania celu? | Galeria sześciu prywatnych przykładów w module 00 v1 zamiast jednego przykładu opowiedzianego w 60 sekund |
| T2 | Czy sala może obalić tezę? | „AI zwiększa produktywność” bez ćwiczenia z pomiarem |
| T3 | Czy pierwsze minuty to demo? | Przegląd modułu 00 v1: zacząć od zwykłego poniedziałku lidera zrobionego w Copilot Chat w 90 sekund, bez wstępu |
| D1 | Czy liczba ma oznaczenie? | Liczba z raportu dostawcy podana jak wynik badania |
| D3 | Czy fakt o narzędziu jest aktualny? | Slajd „drabina” w module 00 mówi, że Copilot Chat nie ma dostępu do poczty, a w Outlooku bez licencji odpowiada (w ograniczonym zakresie) o skrzynce i kalendarzu |
| D4 | Czy wersja badania jest właściwa? | Moduł 00 v1: niezweryfikowane „~40%” z wersji roboczej badania BCG; opublikowana wersja podaje 32% |
| C4 | Czy ćwiczenie mieści się w bloku agendy? | Moduł 01, ćw. 1 trwa 15 min, a blok agendy 0:25–0:37 ma 12 min (`sprawdz_cwiczenie.py`) |
| C6 | Czy jest klucz z datą testu? | Ćwiczenia modułów 05–11 nie mają jeszcze klucza ani zapisu testu |
| J2 | Czy słownik nie podaje wersji modeli? | „Llama 3.1” w sekcji 2 słownika (`sprawdz_slownik.py`) |
| P6 | Kto uzupełni placeholder? | `[link]` do ankiety w notatkach modułu 01: tylko człowiek |
| R3 | Czy eksporty są z tej samej wersji? | Po zmianie talii HTML trzeba ponownie zrobić PDF i notatki (`generator/deck-export/`) |

## Kiedy coś jest blokujące

- fakt nieprawdziwy na slajdzie głównym (D3 lub D1 z błędną liczbą);
- agenda nie mieści się w czasie modułu (P2);
- dane klientów lub osobowe w ćwiczeniu (C5);
- demo na żywo bez nagrania jako planu B (S5);
- ćwiczenie, którego nie da się wykonać z samej instrukcji (U3, P1).
