# 01. AI 101: jak to działa i gdzie się myli

Konspekt trenera. Prezentacja v3: [PDF](slajdy/v3/prezentacja-v3.pdf), [notatki prowadzącego](slajdy/v3/notatki-prowadzacego-v3.md), wersja żywa https://claude.ai/artifact/1GWrYYje7uigtgeYGiyK9r.

| | |
| --- | --- |
| Poziom | 1 Fundamenty |
| Ścieżki | A, B, C, D (wszyscy) |
| Czas | 90 min |
| Forma | online lub stacjonarnie |
| Liczba osób | do 25 |
| Wymagania wstępne | nic |
| Narzędzia i dostępy | zatwierdzony chatbot (np. Copilot Chat) |
| Status | materiały gotowe (prezentacja v3, notatki, dokumenty robocze); do pierwszej edycji |
| Fakty o narzędziach sprawdzone | 12.12.2026, [weryfikacja](materialy/claude-docs/weryfikacja-zrodel.md); powtórzyć tydzień przed edycją |

## Po tym szkoleniu uczestnik…

…wie, kiedy odpowiedzi AI można ufać, a kiedy trzeba ją sprawdzić, i ma wybrane jedno swoje zadanie, na którym zmierzy efekt całego cyklu.

## Teza do obalenia

„AI myli się w przewidywalnych miejscach.” Uczestnicy przed ćwiczeniem zgadują, w których z 6 zadań AI zawiedzie. Jeśli trafiają losowo, teza przegrywa.

## Bohater i jego poniedziałek

Osoba, która słyszała o ChatGPT, może raz spróbowała, i nie wie, czy to zabawka, zagrożenie, czy narzędzie do pracy.

## Cele

Uczestnik potrafi:

1. wyjaśnić w dwóch zdaniach, jak model językowy tworzy odpowiedź i skąd biorą się halucynacje
2. wskazać 3 typy zadań, w których AI zwykle sobie radzi, i 3, w których zwykle zawodzi
3. zaklasyfikować 5 przypadków danych jako zielone, żółte lub czerwone
4. wybrać swoje zadanie kotwicę i zmierzyć jego czas bez AI

## Agenda

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:05 | Pokaz: jedna rozmowa, dwie prośby o ten sam akapit (streszczenie i liczba słów); sala zgaduje, która odpowiedź jest błędna | demo (nagranie) | Pokaż, potem powiedz |
| 0:05–0:10 | Teza, obietnica, agenda; czym jest zadanie kotwica | kadr z tezą | Uczestnik wie, co dostanie |
| 0:10–0:21 | Jak działa model językowy w 4 kadrach (przewidywanie, tokeny, okno kontekstowe, data wiedzy) i skąd halucynacje; każdy kadr z pytaniem do sali | schematy poglądowe | Model mentalny zamiast magii |
| 0:21–0:25 | Kto robi modele: światowi dostawcy, modele duże i małe, otwartowagowe, polskie (Bielik, PLLuM) | jeden kadr: mapa dostawców | Firma, model i aplikacja to trzy różne rzeczy |
| 0:25–0:37 | Ćwiczenie 1: Zgadnij, gdzie AI się pomyli | ćwiczenie indywidualne | Sprawdza tezę |
| 0:37–0:50 | Wynik ćwiczenia 1 jako poszarpana granica; zmyślone przypisy; gdzie AI nie pomaga albo szkodzi | kadr z liczbą | Granica |
| 0:50–1:05 | Dane i bezpieczeństwo: zielone, żółte, czerwone; ćwiczenie 2 | ćwiczenie w parach | Odpowiedzialność za dane |
| 1:05–1:20 | Ćwiczenie 3: Moje zadanie kotwica i czas bazowy | ćwiczenie indywidualne | Start pomiaru cyklu |
| 1:20–1:30 | Podsumowanie, zapowiedź 02, ankieta | wezwanie do działania | Miara |

## Ćwiczenia

| # | Ćwiczenie | Czas | Forma | Sprawdza cel |
| --- | --- | --- | --- | --- |
| 1 | [Zgadnij, gdzie AI się pomyli](cwiczenia/cw-01-zgadnij-gdzie-ai-sie-pomyli.md) | 15 min | indywidualnie | 2 |
| 2 | [Zielone, żółte, czerwone](cwiczenia/cw-02-zielone-zolte-czerwone.md) | 10 min | w parach | 3 |
| 3 | [Moje zadanie kotwica](cwiczenia/cw-03-moje-zadanie-kotwica.md) | 15 min | indywidualnie | 4 |

## Kąt lidera

Lider powinien przejść 01 razem z zespołem albo przed nim. Pytanie do lidera: które zadania kotwice wybrał zespół i czy dane są zielone?

## Gdzie AI nie pomaga

Fakty po dacie wiedzy modelu bez wyszukiwania, dokładne obliczenia bez narzędzi, decyzje o ludziach, porady prawne i medyczne bez weryfikacji.

## Najsilniejszy kontrargument

> Skoro AI się myli, to szybciej zrobię to sam.

Odpowiedź: Czasem tak, i reguła to dopuszcza: zostajesz przy AI tylko, jeśli wygrywa. Dlatego mierzymy zadanie kotwicę, łącznie ze sprawdzeniem wyniku.

## Pojęcia ze słownika

Pojęcia, które padają w tym module. Wyjaśnienia i źródła w [słowniku](../../docs/slownik.md).

- [model językowy, token, okno kontekstowe, halucynacja, data wiedzy](../../docs/slownik.md#1-podstawy)
- [model frontierowy, mały, otwartowagowy; Bielik, PLLuM](../../docs/slownik.md#2-modele-duże-małe-otwarte-polskie)
- [dostawcy: OpenAI, Anthropic, Google, Microsoft i inni](../../docs/slownik.md#3-dostawcy-i-ich-produkty)
- [zielone, żółte, czerwone; AI Act; RODO](../../docs/slownik.md#9-bezpieczeństwo-dane-i-prawo)

## Dalej na własną rękę

Wędka dla zainteresowanych (kryterium T9). Nie powtarzamy na szkoleniu tego, co te materiały robią dobrze. Opisy, zastrzeżenia i daty sprawdzenia: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

| Kategoria | Pozycja | Język | Po co |
| --- | --- | --- | --- |
| Oficjalne materiały dostawców | [Build foundational generative AI skills (ścieżka „Explore Microsoft Copilot Chat”)](https://learn.microsoft.com/pl-pl/training/paths/explore-microsoft-365-copilot-business-chat) (MO-D1)<br>[OpenAI Academy](https://academy.openai.com) (MO-D5) | PL/EN, EN | oficjalny kurs Microsoft o Copilot Chat: utrwala to, co ćwiczyliśmy; jak inny dostawca uczy podstaw pracy z czatem |
| Kursy i szkolenia | [Elements of AI: Podstawy sztucznej inteligencji](https://www.elementsofai.pl/) (MO-K1)<br>[How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw) (MO-K2) | PL, EN | jak działa AI, po polsku i we własnym tempie; dwie godziny codziennej pracy eksperta z modelami językowymi |
| Podcasty | [AI CODZIENNIE, czyli co słychać w sztucznej inteligencji](https://rephonic.com/podcasts/ai-codziennie-czyli-co-slychac-w-sztucznej-intelig) (MO-P1) | PL | 3 minuty dziennie, żeby wiedzieć, co się zmienia |
| Wywiady i rozmowy | [Dokąd zmierza sztuczna inteligencja? prof. Andrzej Dragan (didaskalia #159)](https://www.youtube.com/watch?v=QalHlv3LbuY) (MO-W3) | PL | szeroka rozmowa o tym, dokąd zmierza AI |
| Debaty | [Czy sztuczna inteligencja pomoże Polsce? (A. Dragan, A. Przegalińska, A. Suchwałko)](https://www.youtube.com/watch?v=xioRP0tHigU) (MO-B2)<br>[The Hopkins Forum: Will AI Make Work Obsolete?](https://opentodebate.substack.com/p/the-hopkins-forum-will-ai-make-work) (MO-B1) | PL, EN | panel z różnymi zdaniami: czy AI pomoże Polsce; debata o pracy: argumenty za i przeciw |

## Powiązania w cyklu

- Korzysta z: 00 (dla liderów)
- Przygotowuje do: 02 Chatboty w praktyce: zadanie kotwica wraca jako pierwsze zadanie w chatbocie
- Mapa całego cyklu: [docs/mapa-programu.md](../../docs/mapa-programu.md)

## Pomiar

- Ankieta: wspólny rdzeń z [szablonu](../../szablony/ankieta-przed-po.md) i pytania modułowe:
    - Jak pewnie oceniasz, kiedy odpowiedź AI wymaga sprawdzenia? (1–5)
    - Czy wiesz, jakich danych nie wklejać do AI? (tak / nie / nie jestem pewien)
- Ćwiczenie sprawdzające tezę: ćwiczenie 1 „Zgadnij, gdzie AI się pomyli”
- Miara po 30 dniach: Odsetek uczestników z zapisanym zadaniem kotwicą i czasem bazowym

## Materiały

- Prezentacja v2 i plan slajdów: [slajdy/README.md](slajdy/README.md)
- Dokumenty robocze: [materiał roboczy](materialy/claude-docs/material-roboczy.md) (łuk, skrypt, scenariusz nagrania, obiekcje), [przegląd krytyczny](materialy/claude-docs/przeglad-krytyczny.md), [weryfikacja źródeł](materialy/claude-docs/weryfikacja-zrodel.md)
- Film pomocniczy „AI 101 w 5 minut” (pilot): [video/](video/README.md), scenariusz do nagrania: [video/scenariusz.md](video/scenariusz.md)
- Ćwiczenia: [cwiczenia/](cwiczenia/)
- Źródła z oznaczeniami: [materialy/zrodla.md](materialy/zrodla.md)
- Ściąga dla uczestników: [materialy/sciaga-ai-101.md](materialy/sciaga-ai-101.md)
- Handouty i dane ćwiczeniowe: [materialy/](materialy/)

## Ryzyka i plan B

| Ryzyko | Plan B |
| --- | --- |
| Zasady zielone, żółte, czerwone nie są uzgodnione | Pokazujemy roboczą wersję z dopiskiem „do potwierdzenia” i zbieramy pytania |
| Ćwiczenie 1 daje inne wyniki niż klucz, bo model się zmienił | Sprawdzić zadania dzień przed szkoleniem; rozbieżność omówić jako dowód, że modele się zmieniają |

## Pytania otwarte

- [ ] Zestaw 6 zadań do ćwiczenia 1, sprawdzony na aktualnej wersji narzędzia
- [ ] Zasady zielone, żółte, czerwone od działu bezpieczeństwa
- [ ] Gdzie jest arkusz cyklu
- [ ] Nagranie pokazu (scenariusz w materiale roboczym) i zrzuty ekranu na slajd 2
- [ ] Pre-mortem: „Jest miesiąc po szkoleniu i nikt nie zmienił sposobu pracy. Dlaczego?”

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
| 2026-12-13 | (zmiana cyklu) |  |  |  | Dodana sekcja „Dalej na własną rękę” (kryterium T9): bezpłatne materiały PL i EN z biblioteki cyklu |
| 2026-12-13 | uwaga właściciela |  |  | Slajdy v2 mówiły o formie (90 minut, agenda, „Jak to działa · 1 z 4”, „ćwiczenie 1 · 15 min”, „Za 20 minut sprawdzisz”) i tłumaczyły za prowadzącego | v3: ta sama treść; okładka bez agendy, bez etykiet bloków i czasów, wyjaśnienia w notatkach, wnioski na klik (zasada 12, S7, S8) |
