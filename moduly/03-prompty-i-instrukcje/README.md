# 03. Prompty i instrukcje

Konspekt trenera. Wersja robocza do dopracowania.

| | |
| --- | --- |
| Poziom | 1 Fundamenty |
| Ścieżki | A, B, C, D (wszyscy) |
| Czas | 120 min |
| Forma | warsztat |
| Liczba osób | do 25 |
| Wymagania wstępne | 02 |
| Narzędzia i dostępy | zatwierdzony chatbot z instrukcjami lub pamięcią |
| Status | szkic |
| Fakty o narzędziach sprawdzone | do zrobienia przed pierwszą edycją |

## Po tym szkoleniu uczestnik…

…pisze prompt z celem, kontekstem, przykładem i kryteriami, ma stałą instrukcję z checklistą weryfikacji i trzy prompty w bibliotece zespołu.

## Teza do obalenia

„Wynik zależy bardziej od kontekstu i kryteriów niż od magicznych słów.” Ćwiczenie 1 to test A/B: ten sam prompt z kontekstem i bez, oceniony rubryką.

## Bohater i jego poniedziałek

Osoba, która zrobiła zadanie kotwicę w chatbocie i dostała wynik „prawie dobry”, który poprawiała 10 minut.

## Cele

Uczestnik potrafi:

1. napisać prompt z 5 elementami: cel, kontekst, przykład, format, kryteria
2. poprawić wynik w maksymalnie 3 iteracjach rozmowy
3. zapisać stałą instrukcję i przetestować ją na 5 próbach
4. dodać 3 prompty do biblioteki zespołu w ustalonym formacie

## Agenda

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:05 | Demo: słaby prompt i ten sam prompt z kontekstem, przykładem i kryteriami | demo (nagranie) | Pokaż, potem powiedz |
| 0:05–0:10 | Teza i agenda | kadr z tezą | Obietnica |
| 0:10–0:30 | Anatomia promptu: cel, kontekst, przykład, format, kryteria; prośba o pytania; iteracja jako rozmowa | 5 kadrów, jeden element na slajd | Model pracy |
| 0:30–0:55 | Ćwiczenie 1: A/B na zadaniu kotwicy | ćwiczenie indywidualne | Sprawdza tezę |
| 0:55–1:00 | Przerwa |  |  |
| 1:00–1:15 | Stałe instrukcje i pamięć; #hashtagi z modułu 00 i wynik testu na 10 próbach | nagranie + własny pomiar | Od promptu do systemu |
| 1:15–1:40 | Ćwiczenie 2: Moja instrukcja z checklistą | ćwiczenie indywidualne | Weryfikacja |
| 1:40–1:50 | Biblioteka promptów zespołu: gdzie, w jakim formacie, kto dba | kadr z przykładem wpisu | Wspólny zasób |
| 1:50–2:00 | Podsumowanie, zapowiedź 04, ankieta | wezwanie do działania | Miara |

## Ćwiczenia

| # | Ćwiczenie | Czas | Forma | Sprawdza cel |
| --- | --- | --- | --- | --- |
| 1 | [A/B na zadaniu kotwicy](cwiczenia/cw-01-ab-na-zadaniu-kotwicy.md) | 25 min | indywidualnie | 1 |
| 2 | [Moja instrukcja z checklistą](cwiczenia/cw-02-moja-instrukcja-z-checklista.md) | 25 min | indywidualnie | 3 |

## Kąt lidera

Biblioteka promptów zespołu to pierwszy wspólny zasób. Lider wyznacza miejsce i osobę, która o nią dba, i sam dodaje pierwszy wpis.

## Gdzie AI nie pomaga

Dobry prompt nie naprawi braku danych, których model nie ma, ani zadania, którego nie umiesz ocenić. Długi prompt nie jest lepszy od krótkiego z dobrym przykładem.

## Najsilniejszy kontrargument

> Prompt engineering to przereklamowane sztuczki, modele i tak są coraz mądrzejsze.

Odpowiedź: Sztuczki tak, ale kontekst i kryteria nie. Model nie zgadnie, czego oczekuje Twój zespół. Ćwiczenie A/B pokazuje różnicę na Twoim zadaniu.

## Pojęcia ze słownika

Pojęcia, które padają w tym module. Wyjaśnienia i źródła w [słowniku](../../docs/slownik.md).

- [prompt, instrukcja stała, pamięć, projekt, biblioteka promptów](../../docs/slownik.md#5-praca-z-modelem-prompty-instrukcje-skille)
- [okno kontekstowe](../../docs/slownik.md#1-podstawy)

## Dalej na własną rękę

Wędka dla zainteresowanych (kryterium T9). Nie powtarzamy na szkoleniu tego, co te materiały robią dobrze. Opisy, zastrzeżenia i daty sprawdzenia: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

| Kategoria | Pozycja | Język | Po co |
| --- | --- | --- | --- |
| Oficjalne materiały dostawców | [Gemini for Google Workspace: Prompting guide 101](https://services.google.com/fh/files/misc/gemini-for-google-workspace-prompting-guide-101.pdf) (MO-D6)<br>[Copilot Prompt Gallery](https://adoption.microsoft.com/copilot/prompt-gallery) (MO-D3)<br>[Anthropic Academy: AI Fluency: Framework & Foundations](https://anthropic.skilljar.com/) (MO-D4) | EN | schemat polecenia: rola, zadanie, kontekst, forma; przykłady poleceń do rozbioru na części; kurs o nawykach dobrej współpracy z AI |
| Kursy i szkolenia | [How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw) (MO-K2) | EN | jak ekspert formułuje polecenia i poprawia wynik |
| Podcasty | [AI CODZIENNIE, czyli co słychać w sztucznej inteligencji](https://rephonic.com/podcasts/ai-codziennie-czyli-co-slychac-w-sztucznej-intelig) (MO-P1) | PL | po polsku, codziennie |
| Wywiady i rozmowy | [Terence Tao: Kepler, Newton, and the true nature of mathematical discovery](https://dwarkesh.com/p/terence-tao) (MO-W2)<br>[Terence Tao: Hardest Problems in Mathematics, Physics & the Future of AI (#472)](https://lexfridman.com/terence-tao) (MO-W1) | EN | dlaczego weryfikacja jest dziś wąskim gardłem; Lean i dowody: tło reguły „co jest naszym Lean?” |
| Debaty | [Czy sztuczna inteligencja pomoże Polsce? (A. Dragan, A. Przegalińska, A. Suchwałko)](https://www.youtube.com/watch?v=xioRP0tHigU) (MO-B2) | PL | po polsku: różne zdania o tym, czego AI nie zrobi |

## Powiązania w cyklu

- Korzysta z: 02: pierwsze prompty i wynik zadania kotwicy
- Przygotowuje do: 04 Skille i agenci: instrukcja z checklistą staje się rdzeniem pierwszego skilla
- Mapa całego cyklu: [docs/mapa-programu.md](../../docs/mapa-programu.md)

## Pomiar

- Ankieta: wspólny rdzeń z [szablonu](../../szablony/ankieta-przed-po.md) i pytania modułowe:
    - Ile elementów dobrego promptu potrafisz wymienić?
    - Czy masz zapisaną stałą instrukcję? (tak / nie)
- Ćwiczenie sprawdzające tezę: ćwiczenie 1 „A/B na zadaniu kotwicy”
- Miara po 30 dniach: Liczba promptów w bibliotece zespołu; odsetek osób używających stałej instrukcji

## Materiały

- Plan slajdów: [slajdy/README.md](slajdy/README.md)
- Ćwiczenia: [cwiczenia/](cwiczenia/)
- Źródła z oznaczeniami: [materialy/zrodla.md](materialy/zrodla.md)
- Ściąga dla uczestników: [materialy/sciaga-prompt.md](materialy/sciaga-prompt.md)
- Handouty i dane ćwiczeniowe: [materialy/](materialy/)

## Ryzyka i plan B

| Ryzyko | Plan B |
| --- | --- |
| Pamięć narzędzia nie przywołuje instrukcji niezawodnie | Pokazać wynik testu X/10 i uczyć zasady (instrukcja + przykład + checklista), a hashtag jako jednej z realizacji |

## Pytania otwarte

- [ ] Wynik testu #hashtagów na 10 próbach (z modułu 00)
- [ ] Format i miejsce biblioteki promptów
- [ ] Jakie mechanizmy stałych instrukcji ma Copilot Chat bez licencji (sprawdzić)
- [ ] Pre-mortem: „Jest miesiąc po szkoleniu i nikt nie zmienił sposobu pracy. Dlaczego?”

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
| 2026-12-13 | (zmiana cyklu) |  |  |  | Dodana sekcja „Dalej na własną rękę” (kryterium T9): bezpłatne materiały PL i EN z biblioteki cyklu |
