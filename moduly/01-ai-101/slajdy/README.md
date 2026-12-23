# Plan slajdów: 01. AI 101 (v4)

> W repo jest tylko najnowsza wersja, v4. Starsze pliki, o których mowa niżej, są w [historii gita](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/01-ai-101/slajdy).

Wersja alternatywna: jedna opowieść z metaforą gracza w teleturnieju, który zawsze naciska przycisk. Styl: [docs/styl-wizualny.md](../../../docs/styl-wizualny.md). Kolumny „Akt” i „Typ kadru” są dla prowadzącego (kryteria A1, A5). Prezentacja: [v4/](v4/) ([PDF](v4/prezentacja-v4.pdf), [notatki](v4/notatki-prowadzacego-v4.md)) i wersja żywa: https://claude.ai/artifact/1Y2Txrak5hR6cncGhevgGa. Appendix: granica w badaniu (+32%, −19 pp), dobre zadania kotwice, AI Act.

| # | Akt | Myśl slajdu | Typ kadru | Źródło | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Wstęp | Gracz w teleturnieju zawsze naciska przycisk | scena |  | v4 |
| 2 | Wstęp | Jedna rozmowa, dwie prośby: która odpowiedź jest błędna? | pytanie | nagranie do zrobienia | v4 |
| 3 | Wstęp | Obie brzmiały tak samo pewnie; poprawna była jedna | przed i po |  | v4 |
| 4 | Wstęp | AI myli się w przewidywalnych miejscach. Umiesz przewidzieć, gdzie? | pytanie |  | v4 |
| 5 | Budowanie | Model wybiera słowo, które pasuje | animacja „Następne słowo” | schemat poglądowy | v4 |
| 6 | Budowanie | Gracz widzi tylko to, co mu dasz | schemat | Microsoft [dokumentacja] | v4 |
| 7 | Budowanie | Model widzi kawałki, nie litery | animacja „Kawałki, nie litery” | Fu i in. 2024 [badanie] | v4 |
| 8 | Budowanie | Zgadywanie się opłaca: 75% i 26% | liczba | OpenAI 2025 [badanie dostawcy] | v4 |
| 9 | Budowanie | Gracz wie tyle, ile przeczytał do pewnej daty | schemat | Microsoft [dokumentacja] | v4 |
| 10 | Budowanie | Firma, model, aplikacja: trzy różne rzeczy | narzędzie | słownik | v4 |
| 11 | Kulminacja | Zgadnij, gdzie AI się pomyli | ćwiczenie |  | v4 |
| 12 | Kulminacja | Granica jest poszarpana | animacja „Poszarpana granica” | Dell'Acqua i in. [badanie], kształt poglądowy | v4 |
| 13 | Kulminacja | Wasz wynik: __ / 6 | wynik sali | [własny pomiar] | v4 |
| 14 | Kulminacja | Zmyślone przypisy: 55% i 18% | liczba | Walters, Wilder 2023 [badanie] | v4 |
| 15 | Kulminacja | Ufam czy sprawdzam? | schemat odsłaniany |  | v4 |
| 16 | Zakończenie | Gdzie AI nie pomaga albo szkodzi | przed i po | Dahl i in. 2024 w notatce | v4 |
| 17 | Zakończenie | Odpowiadasz za to, gdzie trafiają Twoje dane | schemat | zasady firmy [do potwierdzenia] | v4 |
| 18 | Zakończenie | Zielone, żółte czy czerwone? | ćwiczenie |  | v4 |
| 19 | Zakończenie | Ta sama treść, inne narzędzie, inny kolor | wynik sali | klucz do potwierdzenia | v4 |
| 20 | Zakończenie | Twoje zadanie kotwica | ćwiczenie |  | v4 |
| 21 | Zakończenie | Na jutro rano: karta i kotwica | na wynos |  | v4 |
| 22 | Zakończenie | Dalej na własną rękę | mapa | biblioteka materiałów | v4 |
| 23 | Zakończenie | Gracz zawsze naciska przycisk. Model przewiduje. Ty sprawdzasz. | klamra |  | v4 |

---

# Plan slajdów: 01. AI 101: jak to działa i gdzie się myli

Prezentacja v3 jest w repo: [PDF](https://github.com/AdiSk325/szkolenia-ai-ds/blob/fc5e684/moduly/01-ai-101/slajdy/v3/prezentacja-v3.pdf), [HTML](https://github.com/AdiSk325/szkolenia-ai-ds/blob/fc5e684/moduly/01-ai-101/slajdy/v3/prezentacja-v3.html) i [notatki prowadzącego](https://github.com/AdiSk325/szkolenia-ai-ds/blob/fc5e684/moduly/01-ai-101/slajdy/v3/notatki-prowadzacego-v3.md). v3 ma tę samą treść i kolejność co [v2](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/01-ai-101/slajdy/v2), ale slajd wspiera narrację (zasada 12, kryteria S7 i S8): bez czasu, numerów ćwiczeń, agendy i etykiet bloków; kolumna „Blok” jest dla prowadzącego, wyjaśnienia są w notatkach, wnioski na klik. Wersja żywa: https://claude.ai/artifact/1GWrYYje7uigtgeYGiyK9r. Poniżej jej układ. Zasady: jedna myśl na slajd, tekst na slajdach głównych co najmniej 40 px, źródła w notatkach prowadzącego, oznaczenie rodzaju źródła na slajdzie (badanie, badanie dostawcy, dokumentacja, własny pomiar). Zmiany z v1 do v2 opisuje [przegląd krytyczny](../materialy/claude-docs/przeglad-krytyczny.md).

| # | Blok | Myśl slajdu | Kadr | Źródło i oznaczenie | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Otwarcie | Kiedy ufać AI? | sam tytuł; cel i plan mówi prowadzący | | v3 |
| 2 | Pokaz | Jedna rozmowa, dwie prośby: która odpowiedź jest błędna? | nagranie 60 s | | nagranie do zrobienia |
| 3 | Pokaz | Obie brzmiały tak samo pewnie | kadr ze zdaniem | | v3 |
| 4 | Teza | AI myli się w przewidywalnych miejscach | kadr z tezą | | v3 |
| 5 | Reguła | Spróbuj z AI. Zostań, jeśli wygrywa; zadanie kotwica | trzy kroki | | v3 |
| 6 | Jak działa | Model przewiduje kolejne słowo | schemat poglądowy, odsłona na klik | | v3 |
| 7 | Jak działa | Model czyta kawałki tekstu (tokeny) | schemat poglądowy | Fu i in. 2024 [badanie] | v3 |
| 8 | Jak działa | Model widzi tylko to, co mu dasz | okno kontekstowe | Microsoft [dokumentacja] | v3 |
| 9 | Jak działa | Model wie tyle, ile było w danych do pewnej daty | oś czasu | Microsoft [dokumentacja] | v3 |
| 10 | Halucynacje | Zgadywanie się opłaca: 75% i 26% błędów | dwie liczby | OpenAI 2025 [badanie dostawcy] | v3 |
| 11 | Kto robi modele | Firma, model, aplikacja: trzy różne rzeczy | tabela | słownik, sekcje 2–3 | v3 |
| 12 | Ćwiczenie 1 | Zgadnij, gdzie AI się pomyli | instrukcja | | v3 |
| 13 | Ćwiczenie 1: wynik | Ten sam akapit: streszczenie dobrze, liczenie źle (poszarpana granica) | dwie kolumny + wynik grupy | [własny pomiar] | wynik na żywo |
| 14 | Dowód | Zmyślone przypisy: od połowy do co piątego | dwie liczby | Walters, Wilder 2023 [badanie] | v3 |
| 15 | Granica | Gdzie AI nie pomaga albo szkodzi | 4 przykłady | Dahl i in. 2024 [badanie] w notatce | v3 |
| 16 | Dane | Odpowiadasz za to, gdzie trafiają Twoje dane | zielone, żółte, czerwone | zasady firmy [do potwierdzenia] | klucz do potwierdzenia |
| 17 | Ćwiczenie 2 | Zielone, żółte czy czerwone? | instrukcja | | v3 |
| 18 | Ćwiczenie 2: klucz | Ta sama treść, inne narzędzie, inny kolor | tabela | | klucz do potwierdzenia |
| 19 | Ćwiczenie 3 | Twoje zadanie kotwica | trzy warunki | | link do arkusza do uzupełnienia |
| 20 | Ćwiczenie 3 | Dobre zadania kotwice | tabela dla 4 ról | | v3 |
| 21 | Zamknięcie | W tym tygodniu zmierz zadanie kotwicę bez AI | wezwanie + ankieta | | link do ankiety do uzupełnienia |
| 22 | Zamknięcie | Model przewiduje. Ty sprawdzasz. | zdanie do zapamiętania | | v3 |

## Appendix

Copilot Chat bez licencji: co widzi · duży, mały, otwarty · polskie modele · jak sprawdzić odpowiedź w minutę · AI Act art. 4 po zmianie z 2026 · poszarpana granica (Harvard × BCG) · badania w liczbach · źródła.

Do sprawdzenia przed edycją: slajd „Copilot Chat bez licencji” (stan narzędzia zmienia się często), wynik ćwiczenia 1 na aktualnej wersji Copilot Chat, klucz ćwiczenia 2 z działem bezpieczeństwa.

## Pliki

- `v3/prezentacja-v3.pdf`: 31 stron 16:9, do udostępniania i druku (bez notatek; odsłony na klik pokazane w całości).
- `v3/prezentacja-v3.html`: wszystkie slajdy na jednej stronie (fonty z Google Fonts, potrzebny internet).
- `v3/notatki-prowadzacego-v3.md`: notatki prelegenta z każdego slajdu, z minutami, pytaniami do sali i źródłami.
- `v3/zrodlo/`: pliki artefaktu Slides (`deck.json`, `deck.css`, `slides/*.html`, canvas 1920×1080, notatki w `<aside>`).
- `v2/`: poprzednia wersja (forma szkolenia na slajdach), do porównania.
- `archiwum-v1/`: pierwsza wersja przed przeglądem krytycznym, do porównania. Nie używać na szkoleniu.

Po zmianach w artefakcie eksport trzeba odświeżyć: pobrać pliki `project/` z artefaktu do `zrodlo/` i przebudować PDF (skrypt w generatorze projektu).
