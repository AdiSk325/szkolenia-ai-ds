# 01. AI 101: jak to działa i gdzie się myli

Konspekt trenera. Wersja robocza do dopracowania.

| | |
| --- | --- |
| Poziom | 1 Fundamenty |
| Ścieżki | A, B, C, D (wszyscy) |
| Czas | 90 min |
| Forma | online lub stacjonarnie |
| Liczba osób | do 25 |
| Wymagania wstępne | nic |
| Narzędzia i dostępy | zatwierdzony chatbot (np. Copilot Chat) |
| Status | szkic |
| Fakty o narzędziach sprawdzone | do zrobienia przed pierwszą edycją |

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
| 0:00–0:05 | Demo: to samo pytanie, dwa prompty, dwie różne odpowiedzi; jedna z błędem | demo (nagranie) | Pokaż, potem powiedz |
| 0:05–0:10 | Teza, obietnica, agenda; czym jest zadanie kotwica | kadr z tezą | Uczestnik wie, co dostanie |
| 0:10–0:20 | Jak działa model językowy w 3 kadrach: przewidywanie kolejnego słowa (tokeny), kontekst, wiedza do daty | schematy poglądowe | Model mentalny zamiast magii |
| 0:20–0:25 | Kto robi modele: światowi dostawcy, modele duże i małe, otwartowagowe, polskie (Bielik, PLLuM) | jeden kadr: mapa dostawców | Firma, model i aplikacja to trzy różne rzeczy |
| 0:25–0:40 | Ćwiczenie 1: Zgadnij, gdzie AI się pomyli | ćwiczenie indywidualne | Sprawdza tezę |
| 0:40–0:50 | Gdzie AI nie pomaga albo szkodzi; poszarpana granica | kadr z liczbą | Granica |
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

- Plan slajdów: [slajdy/README.md](slajdy/README.md)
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
- [ ] Pre-mortem: „Jest miesiąc po szkoleniu i nikt nie zmienił sposobu pracy. Dlaczego?”

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
