# 08. Data science w VS Code z AI

Konspekt trenera. Wersja robocza do dopracowania.

| | |
| --- | --- |
| Poziom | 3 Budowanie |
| Ścieżki | D. Dane |
| Czas | 180 min |
| Forma | warsztat przy komputerach |
| Liczba osób | do 12 |
| Wymagania wstępne | 06 + Python i pandas |
| Narzędzia i dostępy | VS Code, środowisko Python (uv lub conda), Jupyter, GitHub Copilot, zestaw danych ćwiczeniowych |
| Status | szkic |
| Fakty o narzędziach sprawdzone | do zrobienia przed pierwszą edycją |

## Po tym szkoleniu uczestnik…

…robi analizę i model bazowy z agentem w notebooku w VS Code, łapie błędy metodologiczne, których AI nie widzi, i ma skill „raport EDA” z checklistą weryfikacji.

## Teza do obalenia

„AI przyspiesza analizę tylko wtedy, gdy umiesz sprawdzić jej wynik.” W ćwiczeniu 2 w kodzie jest zasadzony wyciek danych: mierzymy, ile osób go znajdzie z checklistą i bez.

## Bohater i jego poniedziałek

Data scientist lub analityk, który dostał nowy zbiór i 2 dni na pierwsze wnioski.

## Cele

Uczestnik potrafi:

1. skonfigurować środowisko DS w VS Code z Copilotem w notebookach
2. przeprowadzić EDA z agentem i zweryfikować ją checklistą (typy, braki, rozkłady, wycieki)
3. zbudować model bazowy z poprawną ewaluacją i znaleźć zasadzony błąd metodologiczny
4. napisać instrukcje i skill dla pracy z danymi w zespole (konwencje, testy danych)
5. przedstawić wynik analizy dla biznesu z jasnymi zastrzeżeniami

## Agenda

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:10 | Demo: EDA nowego zbioru z agentem w 3 minuty i jeden ukryty błąd | demo (nagranie) | Pokaż, potem powiedz |
| 0:10–0:15 | Teza i agenda | kadr z tezą | Obietnica |
| 0:15–0:35 | Środowisko: VS Code, Python, Jupyter, Data Wrangler, Copilot w notebookach | zrzuty ekranu | Wspólny start |
| 0:35–1:10 | Ćwiczenie 1: EDA z agentem i checklistą | ćwiczenie indywidualne | Weryfikacja analizy |
| 1:10–1:20 | Przerwa |  |  |
| 1:20–1:40 | Wzorce: instrukcje dla DS, skill „raport EDA”, testy danych, powtarzalność | przykład pliku | System zamiast promptów |
| 1:40–2:20 | Ćwiczenie 2: Model bazowy i zasadzony błąd | ćwiczenie indywidualne | Sprawdza tezę |
| 2:20–2:45 | Komunikacja wyników z AI: wykresy, wnioski, zastrzeżenia dla biznesu | przykład przed i po | Od analizy do decyzji |
| 2:45–3:00 | Podsumowanie, zapowiedź 09, ankieta | wezwanie do działania | Miara |

## Ćwiczenia

| # | Ćwiczenie | Czas | Forma | Sprawdza cel |
| --- | --- | --- | --- | --- |
| 1 | [EDA z agentem i checklistą](cwiczenia/cw-01-eda-z-agentem-i-checklista.md) | 35 min | indywidualnie | 2 |
| 2 | [Model bazowy i zasadzony błąd](cwiczenia/cw-02-model-bazowy-i-zasadzony-blad.md) | 40 min | indywidualnie | 3 |

## Kąt lidera

Lider zespołu danych decyduje o standardzie przeglądu analiz zrobionych z AI i o tym, jak juniorzy uczą się statystyki, zanim zaczną ją delegować.

## Gdzie AI nie pomaga

AI nie zna kontekstu biznesowego danych ani sposobu ich zbierania. Statystyczne pułapki (wycieki, przeuczenie, paradoks Simpsona) przechodzą przez agenta niezauważone, jeśli ich nie sprawdzisz.

## Najsilniejszy kontrargument

> Analiza zrobiona przez AI nie jest moją analizą.

Odpowiedź: Odpowiadasz za wnioski tak samo jak przy analizie bez AI. Dlatego ćwiczymy weryfikację, a nie generowanie.

## Pojęcia ze słownika

Pojęcia, które padają w tym module. Wyjaśnienia i źródła w [słowniku](../../docs/slownik.md).

- [wnioskowanie](../../docs/slownik.md#1-podstawy)
- [plik instrukcji repo](../../docs/slownik.md#7-ai-w-kodowaniu)

## Dalej na własną rękę

Wędka dla zainteresowanych (kryterium T9). Nie powtarzamy na szkoleniu tego, co te materiały robią dobrze. Opisy, zastrzeżenia i daty sprawdzenia: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

| Kategoria | Pozycja | Język | Po co |
| --- | --- | --- | --- |
| Oficjalne materiały dostawców | [Best practices for using GitHub Copilot](https://docs.github.com/en/enterprise-cloud@latest/copilot/get-started/best-practices) (MO-D8) | EN | dobre praktyki Copilota w VS Code |
| Kursy i szkolenia | [How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw) (MO-K2)<br>PL: brak sprawdzonego kursu o analizie danych z AI (stan 2026-12-13) | EN, PL | jak ekspert pracuje z modelami, także przy analizie danych |
| Podcasty | [Bliskie Spotkania z AI](https://rephonic.com/podcasts/bliskie-spotkania-z-ai) (MO-P2)<br>[Latent Space: The AI Engineer Podcast](https://podcasts.apple.com/us/podcast/latent-space-the-ai-engineer-podcast-codegen-agents/id1674008350) (MO-P5) | PL, EN | po polsku: rozmowy z praktykami AI; inżynierowie o narzędziach |
| Wywiady i rozmowy | [Terence Tao: Kepler, Newton, and the true nature of mathematical discovery](https://dwarkesh.com/p/terence-tao) (MO-W2) | EN | dlaczego wynik trzeba umieć sprawdzić |
| Debaty | [The Hopkins Forum: Will AI Make Work Obsolete?](https://opentodebate.substack.com/p/the-hopkins-forum-will-ai-make-work) (MO-B1)<br>[Czy sztuczna inteligencja pomoże Polsce? (A. Dragan, A. Przegalińska, A. Suchwałko)](https://www.youtube.com/watch?v=xioRP0tHigU) (MO-B2) | EN, PL | debata o pracy: co AI zmienia w zawodach analitycznych; po polsku: panel z ekspertką od analizy danych |

## Powiązania w cyklu

- Korzysta z: 06: cykl pracy z agentem i plik instrukcji
- Przygotowuje do: 09 Databricks z AI: te same wzorce w notebookach Databricks
- Mapa całego cyklu: [docs/mapa-programu.md](../../docs/mapa-programu.md)

## Pomiar

- Ankieta: wspólny rdzeń z [szablonu](../../szablony/ankieta-przed-po.md) i pytania modułowe:
    - Czy używasz AI w notebookach?
    - Ile punktów ma Twoja checklista weryfikacji analizy?
- Ćwiczenie sprawdzające tezę: ćwiczenie 2 „Model bazowy i zasadzony błąd”
- Miara po 30 dniach: Liczba analiz z checklistą weryfikacji; skill „raport EDA” użyty przez inne osoby

## Materiały

- Plan slajdów: [slajdy/README.md](slajdy/README.md)
- Ćwiczenia: [cwiczenia/](cwiczenia/)
- Źródła z oznaczeniami: [materialy/zrodla.md](materialy/zrodla.md)
- Handouty i dane ćwiczeniowe: [materialy/](materialy/)

## Ryzyka i plan B

| Ryzyko | Plan B |
| --- | --- |
| Problemy z instalacją środowisk | Gotowy devcontainer lub środowisko przygotowane wcześniej; zapas 15 minut |

## Pytania otwarte

- [ ] Zbiór danych ćwiczeniowych (syntetyczny czy publiczny) i kto go przygotuje
- [ ] Biblioteka testów danych w zespole (np. pandera, Great Expectations)
- [ ] Czy zespół pracuje w uv, conda, czy innym menedżerze
- [ ] Pre-mortem: „Jest miesiąc po szkoleniu i nikt nie zmienił sposobu pracy. Dlaczego?”

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
| 2026-12-13 | (zmiana cyklu) |  |  |  | Dodana sekcja „Dalej na własną rękę” (kryterium T9): bezpłatne materiały PL i EN z biblioteki cyklu |
