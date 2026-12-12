# Plan slajdów: 00. Dlaczego nie AI?

Prezentacja v3 jest w repo: [PDF](v3/prezentacja-v3.pdf), [HTML](v3/prezentacja-v3.html) i [notatki prowadzącego](v3/notatki-prowadzacego-v3.md). Wersja żywa: https://claude.ai/artifact/5Ljp3Yh1BdxfXBPaUR2jw9. Poniżej jej układ. Zasady v3: tekst na slajdach głównych co najmniej 40 px, źródła w notatkach prowadzącego, oznaczenia „badanie / doniesienie / źródło pierwotne” na slajdach.

| # | Blok | Myśl slajdu | Kadr | Źródło i oznaczenie | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Otwarcie | Cel w jednym zdaniu i agenda | okładka z paskiem agendy | | v3 |
| 2 | Demo | Zwykły poniedziałek lidera w Copilot Chat | nagranie | | nagranie do zrobienia |
| 3 | Pytanie | Dlaczego nie AI? | kadr z pytaniem | | v3 |
| 4 | Teza | Spróbuj z AI. Zostań, jeśli wygrywa | kadr z tezą | | v3 |
| 5 | Dowód | Od Erdősa do Riemanna: AI skaluje się do granic wiedzy | jedna oś czasu | weryfikacja źródeł [badanie, doniesienie] | v3 |
| 6 | Granica | Poszarpana granica | liczby z badania | Dell'Acqua i in. [badanie] | v3 |
| 7 | Pomiar | Czuli się szybsi, byli wolniejsi | jedna liczba: 19% | METR 2025 [badanie] | v3 |
| 8 | Granica | Gdzie AI nie pomaga | 3 przykłady | | v3 |
| 9 | Drabina | Drabina Copilot Chat | zrzuty ekranu | | zrzuty do zrobienia |
| 10–11 | Demo | Dwa nagrane dema z drabiny | nagrania 30–90 s | | nagrania do zrobienia |
| 12 | Lider | Zespół, strach, juniorzy, jawność | pytania do sali | | v3 |
| 13 | Firmy | Shopify i Duolingo | dwa cytaty | [doniesienie] | v3 |
| 14 | Styl | Twój styl i toolbox | lista narzędzi | | linki do uzupełnienia |
| 15 | Zamknięcie | Jedno zadanie w tym tygodniu, ankieta | wezwanie do działania | | v3 |

Do sprawdzenia przed edycją: slajdy drabiny nie mogą pokazywać Copilota w Word, Excel ani PowerPoint jako dostępnego bez licencji (zmiana Microsoftu z 15 kwietnia 2026).

## Pliki

- `v3/prezentacja-v3.pdf`: 27 stron 16:9, do udostępniania i druku (bez notatek).
- `v3/prezentacja-v3.html`: wszystkie slajdy na jednej stronie, otwierasz w przeglądarce (fonty z Google Fonts, potrzebny internet).
- `v3/notatki-prowadzacego-v3.md`: notatki prelegenta z każdego slajdu, z minutami i źródłami.
- `v3/zrodlo/`: pliki artefaktu Slides (`deck.json` z kolejnością i sekcjami, `deck.css`, `slides/*.html`, jeden slajd na plik, canvas 1920×1080, notatki w `<aside>`). To z nich zbudowano PDF i HTML.
- `archiwum-v1/`: pierwsza wersja (32 slajdy) w tym samym układzie, do porównania. Nie używać na szkoleniu.

Po zmianach w artefakcie eksport trzeba odświeżyć: pobrać pliki `project/` z artefaktu do `zrodlo/` i przebudować PDF (skrypt w generatorze projektu).
