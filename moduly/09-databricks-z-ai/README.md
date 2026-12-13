# 09. Databricks z AI

Konspekt trenera. Wersja robocza do dopracowania.

| | |
| --- | --- |
| Poziom | 4 Platforma |
| Ścieżki | D. Dane |
| Czas | 2 × 180 min (dwie sesje) |
| Forma | warsztat przy komputerach w workspace ćwiczeniowym |
| Liczba osób | do 12 |
| Wymagania wstępne | 08 (zalecane 07) |
| Narzędzia i dostępy | workspace Databricks z Unity Catalog i funkcjami AI (Genie, AI Functions, Model Serving, MLflow); VS Code z rozszerzeniem Databricks |
| Status | szkic |
| Fakty o narzędziach sprawdzone | do zrobienia przed pierwszą edycją |

## Po tym szkoleniu uczestnik…

…używa asystenta AI w notebookach i SQL Databricks, poprawia metadane w Unity Catalog tak, żeby AI odpowiadało trafniej, buduje przestrzeń Genie dla biznesu i prostego agenta z ewaluacją w MLflow.

## Teza do obalenia

„W Databricks AI jest tak dobre jak metadane w Unity Catalog.” Ćwiczenie 2 to test A/B: te same pytania przed i po opisaniu tabel i kolumn.

## Bohater i jego poniedziałek

Data scientist lub data engineer, który pracuje w Databricks na co dzień, a biznes prosi go o te same zestawienia co tydzień.

## Cele

Uczestnik potrafi:

1. poruszać się po funkcjach AI w Databricks i wiedzieć, która do czego służy
2. używać asystenta AI w notebooku i SQL do pisania, wyjaśniania i poprawiania kodu
3. poprawić opisy tabel i kolumn w Unity Catalog i zmierzyć wpływ na trafność odpowiedzi
4. zbudować przestrzeń Genie z instrukcjami i przykładowymi zapytaniami, przetestowaną na 10 pytaniach
5. użyć funkcji AI w SQL na tabeli i ocenić jakość na próbce
6. zbudować prostego agenta z narzędziem (funkcja w Unity Catalog) i ocenić go w MLflow
7. pracować z Databricks z poziomu VS Code

## Agenda

### Sesja 1 (180 min)

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:10 | Demo: pytanie biznesowe, Genie, SQL, weryfikacja wyniku | demo (nagranie) | Pokaż, potem powiedz |
| 0:10–0:15 | Teza i agenda obu sesji | kadr z tezą | Obietnica |
| 0:15–0:40 | Mapa AI w Databricks: asystent w notebookach i SQL (Genie Code), Genie dla biznesu, AI Functions, Model Serving i AI Gateway, Agent Bricks, MLflow | jeden schemat | Mapa narzędzi |
| 0:40–1:20 | Ćwiczenie 1: Pipeline z asystentem w notebooku | ćwiczenie indywidualne | Codzienna praca |
| 1:20–1:30 | Przerwa |  |  |
| 1:30–2:10 | Ćwiczenie 2: Metadane A/B w Unity Catalog | ćwiczenie w parach | Sprawdza tezę |
| 2:10–2:45 | Ćwiczenie 3: Przestrzeń Genie dla zespołu biznesowego | ćwiczenie w parach | Samoobsługa biznesu |
| 2:45–3:00 | Podsumowanie sesji 1, zadanie: 10 prawdziwych pytań biznesu | wezwanie do działania | Praca własna |

### Sesja 2 (180 min)

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:20 | VS Code i Databricks: rozszerzenie, Databricks Connect, asset bundles; agent w VS Code pracujący na kodzie Databricks | demo | Jedno środowisko pracy |
| 0:20–0:50 | AI Functions w SQL: klasyfikacja, ekstrakcja, streszczenie na tabeli; koszty | demo + kadr z kosztem | AI na danych w skali |
| 0:50–1:30 | Ćwiczenie 4: AI Functions na tabeli i ocena próbki | ćwiczenie indywidualne | Weryfikacja w skali |
| 1:30–1:40 | Przerwa |  |  |
| 1:40–2:10 | Agenci w Databricks: Agent Bricks, narzędzia jako funkcje Unity Catalog, MLflow tracing i ewaluacja | schemat | Od zapytania do agenta |
| 2:10–2:45 | Ćwiczenie 5: Agent z narzędziem i ewaluacja w MLflow | ćwiczenie indywidualne | Nić weryfikacji |
| 2:45–3:00 | Governance i koszty, podsumowanie, ankieta | wezwanie do działania | Granica i miara |

## Ćwiczenia

| # | Ćwiczenie | Czas | Forma | Sprawdza cel |
| --- | --- | --- | --- | --- |
| 1 | [Pipeline z asystentem w notebooku](cwiczenia/cw-01-pipeline-z-asystentem.md) | 40 min | indywidualnie | 2 |
| 2 | [Metadane A/B w Unity Catalog](cwiczenia/cw-02-metadane-ab.md) | 40 min | w parach | 3 |
| 3 | [Przestrzeń Genie dla zespołu biznesowego](cwiczenia/cw-03-przestrzen-genie.md) | 35 min | w parach | 4 |
| 4 | [AI Functions na tabeli i ocena próbki](cwiczenia/cw-04-ai-functions-na-tabeli.md) | 40 min | indywidualnie | 5 |
| 5 | [Agent z narzędziem i ewaluacja w MLflow](cwiczenia/cw-05-agent-z-narzedziem-i-mlflow.md) | 35 min | indywidualnie | 6 |

## Kąt lidera

Lider zespołu danych decyduje, które przestrzenie Genie trafiają do biznesu, kto odpowiada za ich metadane i jaki jest budżet na zużycie AI w workspace.

## Gdzie AI nie pomaga

Genie nie naprawi niejasnych definicji biznesowych ani złej jakości danych. AI Functions na dużych tabelach kosztują: bez oceny próbki i szacunku kosztu nie uruchamiamy ich w produkcji.

## Najsilniejszy kontrargument

> Biznes dostanie Genie i przestanie nas potrzebować.

Odpowiedź: Biznes przestanie prosić o te same zestawienia co tydzień, a zespół danych zajmie się metadanymi, jakością i trudnymi pytaniami. Ktoś musi odpowiadać za to, że Genie odpowiada trafnie.

## Pojęcia ze słownika

Pojęcia, które padają w tym module. Wyjaśnienia i źródła w [słowniku](../../docs/slownik.md).

- [Databricks: Genie, Genie Code, Agent Bricks](../../docs/slownik.md#3-dostawcy-i-ich-produkty)
- [platforma chmurowa](../../docs/slownik.md#4-sposoby-dostępu-do-modeli)
- [Agent Bricks](../../docs/slownik.md#6-agenci-i-narzędzia-do-budowy-agentów)

## Dalej na własną rękę

Wędka dla zainteresowanych (kryterium T9). Nie powtarzamy na szkoleniu tego, co te materiały robią dobrze. Opisy, zastrzeżenia i daty sprawdzenia: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

| Kategoria | Pozycja | Język | Po co |
| --- | --- | --- | --- |
| Oficjalne materiały dostawców | [Databricks Free Edition](https://docs.databricks.com/aws/getting-started/free-edition) (MO-D10) | EN | bezpłatny workspace do ćwiczeń po szkoleniu |
| Kursy i szkolenia | EN: poza MO-D10 brak sprawdzonego otwartego kursu; PL: brak (stan 2026-12-13) | EN/PL | — |
| Podcasty | [Latent Space: The AI Engineer Podcast](https://podcasts.apple.com/us/podcast/latent-space-the-ai-engineer-podcast-codegen-agents/id1674008350) (MO-P5)<br>[Bliskie Spotkania z AI](https://rephonic.com/podcasts/bliskie-spotkania-z-ai) (MO-P2) | EN, PL | inżynierowie o platformach danych i agentach; po polsku: infrastruktura AI |
| Wywiady i rozmowy | [Terence Tao: Kepler, Newton, and the true nature of mathematical discovery](https://dwarkesh.com/p/terence-tao) (MO-W2) | EN | weryfikacja wyników: tło ewaluacji w MLflow |
| Debaty | [Open to Debate](https://podcasts.apple.com/lr/podcast/open-to-debate/id216713308) (MO-B3)<br>[Czy sztuczna inteligencja pomoże Polsce? (A. Dragan, A. Przegalińska, A. Suchwałko)](https://www.youtube.com/watch?v=xioRP0tHigU) (MO-B2) | EN, PL | zaufanie do agentów z dostępem do danych; po polsku: panel o AI i danych |

## Powiązania w cyklu

- Korzysta z: 08: wzorce pracy z AI w analizie; 07: agenci i ewaluacja (zalecane)
- Przygotowuje do: 10 Projekt końcowy
- Mapa całego cyklu: [docs/mapa-programu.md](../../docs/mapa-programu.md)

## Pomiar

- Ankieta: wspólny rdzeń z [szablonu](../../szablony/ankieta-przed-po.md) i pytania modułowe:
    - Których funkcji AI w Databricks używasz?
    - Czy tabele, na których pracujesz, mają opisy w Unity Catalog?
- Ćwiczenie sprawdzające tezę: ćwiczenie 2 „Metadane A/B w Unity Catalog”
- Miara po 30 dniach: Odsetek tabel zespołu z opisami; liczba przestrzeni Genie używanych przez biznes; liczba agentów z ewaluacją

## Materiały

- Plan slajdów: [slajdy/README.md](slajdy/README.md)
- Ćwiczenia: [cwiczenia/](cwiczenia/)
- Źródła z oznaczeniami: [materialy/zrodla.md](materialy/zrodla.md)
- Handouty i dane ćwiczeniowe: [materialy/](materialy/)

## Ryzyka i plan B

| Ryzyko | Plan B |
| --- | --- |
| Funkcje AI niedostępne w regionie lub wyłączone w workspace | Sprawdzić z administratorem 2 tygodnie wcześniej; nagrania demo jako plan B |
| Nazwy produktów Databricks zmieniają się (np. w 2026 r. pojawiły się Genie One i Genie Code) | Weryfikacja nazw w dokumentacji i release notes przed każdą edycją |

## Pytania otwarte

- [ ] Workspace ćwiczeniowy: chmura, region, włączone funkcje, budżet
- [ ] Czy asystent w notebookach nazywa się w naszym workspace Genie Code czy Databricks Assistant (sprawdzić)
- [ ] Czy Agent Bricks jest dostępny w naszym regionie
- [ ] Dane ćwiczeniowe: tabele i 10 pytań biznesowych z odpowiedziami
- [ ] Pre-mortem: „Jest miesiąc po szkoleniu i nikt nie zmienił sposobu pracy. Dlaczego?”

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
| 2026-12-13 | (zmiana cyklu) |  |  |  | Dodana sekcja „Dalej na własną rękę” (kryterium T9): bezpłatne materiały PL i EN z biblioteki cyklu |
