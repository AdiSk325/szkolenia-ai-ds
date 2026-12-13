# Audyt: 05. Chapter Leader z AI: zespół, który pracuje z AI (2026-12-13)

Werdykt: gotowe po poprawkach ważnych
Automat: 0 błędów, 6 uwag (`audyt.py --modul 05`); `sprawdz_cwiczenie.py`: oba ćwiczenia bez uwag; pptx brak (moduł ma HTML i PDF, `sprawdz_pptx.py` nie dotyczy). Przegląd ręczny: 13 pozycji (0 blokujących, 5 ważnych, 8 drobnych).

Eksporty v1 (HTML, PDF 26 stron, notatki) mają ten sam czas zapisu co źródło w `zrodlo/` i te same teksty slajdów; agenda ciągła 0:00–1:30; minuty w notatkach zgadzają się z agendą i z zegarami ćwiczeń; dane w ćwiczeniach i scence są zmyślone (C5 bez uwag).

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| D1, D4 | ważne | slajd 17 `dwie-firmy` (`slajdy/v1/zrodlo/slides/dwie-firmy.html`); `slajdy/README.md:23` | Puenta „Jeden przyjęty, drugi przepraszany” mówi, że notatka Shopify została dobrze przyjęta. Żadne źródło w `materialy/zrodla.md:12` tego nie mówi (zastrzeżenie: „deklaracja, nie wynik”); notatki też nie podają dowodu | Puenta bez oceny odbioru Shopify (np. „Podobny kierunek. Burza tylko przy jednym.”) albo źródło o odbiorze notatki Shopify w karcie źródeł |
| D4 | ważne | slajd 5 `wsparcie`; notatki `notatki-prowadzacego-v1.md:31` | Podpis „15% bez wsparcia liderów”. Karta źródeł (`materialy/zrodla.md:8`) mówi tylko, że przy silnym wsparciu odsetek rośnie z 15% do 55%; nie mówi, że 15% to grupa bez wsparcia | Podpis zgodny z kartą (np. „bez silnego wsparcia liderów”); research-zrodel sprawdza dokładne sformułowanie BCG |
| D4 | ważne | slajd 23 `bcg-2026` (appendix) | „66% z nich nie wie, co robić z zaoszczędzonym czasem”, a źródło i notatki mówią „dostaje mało albo żadnych wskazówek, co robić z zaoszczędzonym czasem”. Slajd zmienia twierdzenie o firmie w twierdzenie o ludziach | „66% z nich nie dostaje wskazówek, co robić z zaoszczędzonym czasem” |
| D4, R3 | ważne | `slajdy/README.md:18` (myśl slajdu 12); `cwiczenia/cw-02-junior-bez-ai.md:30` (Na start) | Plan slajdów: „Z AI szybciej, ale mniej wiedzy”; trener w ćwiczeniu 2 mówi: „robi szybciej, ale wie mniej”. Źródło (`materialy/zrodla.md:10`) i notatki do slajdu 12: zysk na czasie nieistotny statystycznie | Usunąć „szybciej”: np. „Junior, który oddaje AI to, czego się uczy, wie potem mniej” |
| R3, P7 | ważne | `materialy/teksty-do-czatu.md:53` i `:63`; `notatki-prowadzacego-v1.md:108` i `:113`; `README.md:113` | Bloki czatu mają kolejność 7 (wędka, minuta 1:25), 8 (ankieta „po”, 1:28), a notatki każą wkleić blok 8 przy slajdzie 18 (1:25–1:27) i blok 7 przy wędce (1:27–1:28); konspekt: ankieta „po” w minucie 1:28. Trener, który „wkleja po kolei”, poda ankietę po wędce albo dwa razy | Ujednolicić: jedna kolejność i jedna minuta ankiety „po” w tekstach do czatu, notatkach i Pomiarze |
| R3 | drobne | `slajdy/v1/zrodlo/slides/teza.html`; `README.md:23`; one-pager `:27` | Trzy brzmienia tezy: slajd „odpowiada na pytania” (bez „większość”), konspekt „Kontrakt zespołu… na większość pytań”, one-pager „Jedna strona zasad… na większość pytań”. Próg 4 z 6 pasuje do „większość” | Jedno brzmienie z „większość” na slajdzie i w obu plikach |
| J1 | drobne | `README.md:83–85` | „Pojęcia ze słownika” wymieniają AI Act i poszarpaną granicę, które w materiałach 05 nie padają; w słowniku kolumna „Moduł” dla „Zielone, żółte, czerwone” (01) i „Poszarpana granica” (00, 01) nie ma 05 | Usunąć nieużywane pojęcia z listy albo dopisać 05 w słowniku tam, gdzie pojęcie pada (straznik-slownika) |
| U4, J1 | drobne | slajd 16 `sciezki` | „notatniki, Databricks” i „skille”: słownik ma „notebook” (po angielsku), Databricks przypisany tylko do 09 | „notebooki” zgodnie ze słownikiem; dopisać 05 przy pojęciach w słowniku |
| U4 | drobne | slajd 17 `dwie-firmy`; slajd 21 `sep-app` | Cytat Shopify po angielsku bez tłumaczenia na slajdzie; nagłówek „Appendix” (brak w słowniku) | Tłumaczenie pod cytatem albo w notatkach do odczytania; „Dodatek” albo wpis w słowniku |
| T9 | drobne | `README.md:94–98`; one-pager `:54–59` | Brak polskiej pozycji w kategorii „Oficjalne materiały dostawców” (konspekt), a w one-pagerze też w podcastach i debatach; braku nie nazwano wprost | Dopisać jedno zdanie „brak polskiej pozycji” przy tych kategoriach (albo dodać MO-P1, MO-B2 do one-pagera) |
| T9, D6 | drobne | `README.md:95–97`; `docs/materialy-otwarte.md:39,47,60` | MO-K1, MO-P1, MO-W3 są w wędce modułu 05, a w bibliotece kolumna modułów ich nie wymienia. MO-W3 (2,5 h, opinie jednego fizyka o przyszłości AI) słabo pasuje do tematu prowadzenia zespołu | Dopisać 05 w bibliotece; MO-W3 zastąpić rozmową bliższą tematowi albo zostawić tylko MO-W4 |
| R3 | drobne | `README.md:165` | Historia edycji mówi, że wyniki audytu i krytyków są w `przeglady/`, a przed tym audytem katalog był pusty (raporty krytyków nadal ich nie ma) | Uzupełnić po przebiegu krytyków albo poprawić wpis |
| S4 | drobne | `notatki-prowadzacego-v1.md:14,19,98,116,129–149` | Część nagłówków notatek to sam identyfikator („2. raport (`raport`)”, „17. dwie-firmy”), bo slajd nie ma tytułu; trenerowi trudniej trafić | Myśl slajdu z planu jako nagłówek w eksporcie notatek |

Uwaga do automatu: D2 („1 źródło do weryfikacji”) to wiersz `materialy/zrodla.md:14`, własny pomiar na żywo; nie wymaga działania. Pięć uwag P6 opisano niżej.

## Dla człowieka

Placeholdery (P6), wszystkie do uzupełnienia tylko przez człowieka (organizator albo właściciel repo), nie przez skill:

- `materialy/szablon-kontraktu.md:10`: [link do zasad firmy]; zależy od pytania otwartego o politykę AI i zasady zielone, żółte, czerwone (`docs/pytania-otwarte.md`, poz. 2 i wpis z 13.12.2026).
- `materialy/teksty-do-czatu.md:20`: [link do dokumentów grup]; organizator dzień przed szkoleniem.
- `materialy/teksty-do-czatu.md:24`: [link do zasad; jeśli brak: zasada z modułu 01]; jak wyżej.
- `materialy/teksty-do-czatu.md:65`: [link] do ankiety „po”; ankiety przed, po i po 30 dniach są w pytaniach otwartych konspektu (`README.md:155`) bez wskazanego właściciela.
- `materialy/teksty-do-czatu.md:66`: [link do szablonu]; organizator.

Decyzje:

- Kto zapisuje zbiorczy wynik testu sześciu pytań w „Historii edycji” i kto robi ankietę po 30 dniach (`README.md:155`): brak właściciela.
- Czy listy „najpierw bez AI” zbierać w jednym pliku dla modułu 06 (`cwiczenia/cw-02-junior-bez-ai.md:50`, decyzja: Adrian).
- Pilotaż: czy 25 minut wystarcza na kontrakt i test (`README.md:156`); klucze obu ćwiczeń sprawdził tylko autor.
