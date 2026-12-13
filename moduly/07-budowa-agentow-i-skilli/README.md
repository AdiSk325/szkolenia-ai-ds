# 07. Budowa własnych agentów i zestawów skilli

Konspekt trenera. Wersja robocza do dopracowania.

| | |
| --- | --- |
| Poziom | 3 Budowanie |
| Ścieżki | C. Twórca (zalecane dla D) |
| Czas | 2 × 180 min (dwie sesje w odstępie 1–2 tygodni) |
| Forma | warsztat przy komputerach |
| Liczba osób | do 12 |
| Wymagania wstępne | 04, 06 |
| Narzędzia i dostępy | VS Code z Copilotem (lub inny agent kodujący), Python lub Node, repo zespołu |
| Status | szkic |
| Fakty o narzędziach sprawdzone | do zrobienia przed pierwszą edycją |

## Po tym szkoleniu uczestnik…

…buduje w repo zespołu skill, wyspecjalizowanego agenta i serwer MCP, sprawdza je zestawem przypadków testowych i udostępnia zespołowi jako pakiet.

## Teza do obalenia

„Dobry agent to instrukcje, narzędzia i ewaluacja. Bez ewaluacji to tylko demo.” Uczestnicy mierzą wynik agenta na zestawie przypadków przed i po poprawkach.

## Bohater i jego poniedziałek

Programista z plikiem instrukcji z modułu 06, który chce, żeby agent robił przegląd PR według standardów zespołu albo obsługiwał wewnętrzne API.

## Cele

Uczestnik potrafi:

1. zaprojektować architekturę: instrukcje, skille, agenci, narzędzia, MCP, hooki, pluginy
2. napisać skill (`SKILL.md` + skrypt) i agenta z ograniczonym zestawem narzędzi
3. zbudować minimalny serwer MCP i podłączyć go do agenta
4. przygotować zestaw przypadków testowych i ocenić agenta przed i po poprawkach
5. zabezpieczyć agenta: uprawnienia, sekrety, prompt injection, człowiek w pętli

## Agenda

### Sesja 1 (180 min)

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:10 | Demo: zestaw skilli i agent robią przegląd PR według standardów zespołu | demo (nagranie) | Pokaż, potem powiedz |
| 0:10–0:15 | Teza i agenda obu sesji | kadr z tezą | Obietnica |
| 0:15–0:40 | Architektura: instrukcje, skille (wczytywane, gdy potrzebne), agenci, narzędzia, MCP, hooki, pluginy; mapa frameworków (LangGraph, CrewAI, Microsoft Agent Framework, SDK dostawców) i platform (n8n) | jeden schemat | Mapa pojęć |
| 0:40–1:20 | Ćwiczenie 1: Pierwszy skill w repo | ćwiczenie indywidualne | Skill w kodzie |
| 1:20–1:30 | Przerwa |  |  |
| 1:30–2:10 | Ćwiczenie 2: Agent z ograniczonymi narzędziami | ćwiczenie indywidualne | Specjalizacja |
| 2:10–2:45 | Ewaluacja: zestaw przypadków, kryteria, ocena ręczna i przez model | przykład tabeli wyników | Nić weryfikacji |
| 2:45–3:00 | Podsumowanie, zadanie między sesjami: skill dla własnego zespołu z 5 przypadkami testowymi | wezwanie do działania | Praca własna |

### Sesja 2 (180 min)

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:15 | Przegląd zadań między sesjami: co zadziałało, co nie | rundka | Uczenie się od siebie |
| 0:15–0:45 | MCP: podłączenie istniejącego serwera, potem anatomia minimalnego własnego | demo + schemat | Narzędzia dla agenta |
| 0:45–1:25 | Ćwiczenie 3: Własny serwer MCP | ćwiczenie indywidualne | Integracja |
| 1:25–1:35 | Przerwa |  |  |
| 1:35–2:05 | Bezpieczeństwo agentów: prompt injection, uprawnienia, sekrety, człowiek w pętli, hooki; studium przypadku OpenClaw (agent osobisty z szerokimi uprawnieniami) | kadry z przykładami ataków, oznaczenie: doniesienie | Granica |
| 2:05–2:40 | Ćwiczenie 4: Pakiet zespołowy z ewaluacją | ćwiczenie w zespołach | Wspólny zasób |
| 2:40–3:00 | Dzielenie się w bibliotece zespołu, podsumowanie, ankieta | wezwanie do działania | Miara |

## Ćwiczenia

| # | Ćwiczenie | Czas | Forma | Sprawdza cel |
| --- | --- | --- | --- | --- |
| 1 | [Pierwszy skill w repo](cwiczenia/cw-01-pierwszy-skill-w-repo.md) | 40 min | indywidualnie | 2 |
| 2 | [Agent z ograniczonymi narzędziami](cwiczenia/cw-02-agent-z-ograniczonymi-narzedziami.md) | 40 min | indywidualnie | 2 |
| 3 | [Własny serwer MCP](cwiczenia/cw-03-wlasny-serwer-mcp.md) | 40 min | indywidualnie | 3 |
| 4 | [Pakiet zespołowy z ewaluacją](cwiczenia/cw-04-pakiet-zespolowy-z-ewaluacja.md) | 35 min | w zespołach | 4 |

## Kąt lidera

Lider decyduje, które agenty mają dostęp do jakich systemów, kto zatwierdza nowy serwer MCP i kto utrzymuje pakiet zespołu po odejściu autora.

## Gdzie AI nie pomaga

Agent z szerokimi uprawnieniami i niezaufanym wejściem (maile, strony, zgłoszenia od klientów) to ryzyko prompt injection. Nie każda procedura potrzebuje agenta: skrypt bywa prostszy i pewniejszy.

## Najsilniejszy kontrargument

> Za pół roku narzędzia się zmienią i to wszystko będzie do wyrzucenia.

Odpowiedź: Nazwy i formaty tak, ale skille w otwartym formacie, MCP i zestawy testowe przenoszą się między narzędziami. Ewaluacja to zasób, który zostaje.

## Pojęcia ze słownika

Pojęcia, które padają w tym module. Wyjaśnienia i źródła w [słowniku](../../docs/slownik.md).

- [MCP, subagent, frameworki agentowe (LangGraph, CrewAI, Microsoft Agent Framework, SDK dostawców), n8n, OpenClaw, prompt injection](../../docs/slownik.md#6-agenci-i-narzędzia-do-budowy-agentów)
- [klucz API, API zgodne z OpenAI](../../docs/slownik.md#4-sposoby-dostępu-do-modeli)
- [skill, ewaluacja](../../docs/slownik.md#5-praca-z-modelem-prompty-instrukcje-skille)
- [embedding](../../docs/slownik.md#1-podstawy)

## Dalej na własną rękę

Wędka dla zainteresowanych (kryterium T9). Nie powtarzamy na szkoleniu tego, co te materiały robią dobrze. Opisy, zastrzeżenia i daty sprawdzenia: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

| Kategoria | Pozycja | Język | Po co |
| --- | --- | --- | --- |
| Oficjalne materiały dostawców | [Building effective AI agents](https://www.anthropic.com/engineering/building-effective-agents) (MO-D9)<br>[Anthropic Academy: AI Fluency: Framework & Foundations](https://anthropic.skilljar.com/) (MO-D4) | EN | wzorce budowy agentów od dostawcy; kursy o skillach, subagentach i MCP |
| Kursy i szkolenia | [Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction) (MO-K3)<br>PL: brak sprawdzonego kursu o agentach (stan 2026-12-13) | EN, PL | kurs budowy agentów w trzech bibliotekach |
| Podcasty | [Latent Space: The AI Engineer Podcast](https://podcasts.apple.com/us/podcast/latent-space-the-ai-engineer-podcast-codegen-agents/id1674008350) (MO-P5)<br>[Bliskie Spotkania z AI](https://rephonic.com/podcasts/bliskie-spotkania-z-ai) (MO-P2) | EN, PL | praktycy o ewaluacji i agentach; po polsku: architektura i infrastruktura AI |
| Wywiady i rozmowy | [Terence Tao: Kepler, Newton, and the true nature of mathematical discovery](https://dwarkesh.com/p/terence-tao) (MO-W2) | EN | jak sprawdzać to, co wygenerował model |
| Debaty | [Open to Debate](https://podcasts.apple.com/lr/podcast/open-to-debate/id216713308) (MO-B3)<br>PL: brak sprawdzonej debaty o agentach (stan 2026-12-13) | EN, PL | debata o zaufaniu do agentów z dostępem do danych |

## Powiązania w cyklu

- Korzysta z: 04 (v1 z 13.12.2026: plik SKILL.md, test na pięciu przypadkach w porównaniu z promptem, test bez autora; ten sam format w repozytorium); 06: plik instrukcji repo i cykl pracy z agentem. Przy pełnej budowie 07 żywym przykładem są skille, którymi powstaje ten cykl: [.agents/skills/](../../.agents/skills/) (orkiestrator, oceniający w czystym kontekście, skrypty kontrolne)
- Przygotowuje do: 09 (agenci w Databricks), 10 (projekt końcowy)
- Mapa całego cyklu: [docs/mapa-programu.md](../../docs/mapa-programu.md)

## Pomiar

- Ankieta: wspólny rdzeń z [szablonu](../../szablony/ankieta-przed-po.md) i pytania modułowe:
    - Czy budowałeś skill, agenta lub serwer MCP?
    - Czy mierzysz jakość agenta na zestawie przypadków?
- Ćwiczenie sprawdzające tezę: pomiar opisany w sekcji „Teza do obalenia”
- Miara po 30 dniach: Liczba pakietów w bibliotece zespołu, które mają ewaluację i README; liczba użytkowników innych niż autor

## Materiały

- Plan slajdów: [slajdy/README.md](slajdy/README.md)
- Ćwiczenia: [cwiczenia/](cwiczenia/)
- Źródła z oznaczeniami: [materialy/zrodla.md](materialy/zrodla.md)
- Handouty i dane ćwiczeniowe: [materialy/](materialy/)

## Ryzyka i plan B

| Ryzyko | Plan B |
| --- | --- |
| Polityka firmy nie pozwala na zewnętrzne serwery MCP | Ćwiczenie 3 tylko na serwerze lokalnym z danymi testowymi |
| Duże różnice poziomu w grupie | Ćwiczenia z wersją podstawową i rozszerzoną; pary mieszane |

## Pytania otwarte

- [ ] Język szablonu serwera MCP (Python czy TypeScript)
- [ ] Czy budujemy na VS Code + Copilot, czy też na innych agentach kodujących
- [ ] Format pluginów i miejsce biblioteki zespołu
- [ ] Pre-mortem: „Jest miesiąc po szkoleniu i nikt nie zmienił sposobu pracy. Dlaczego?”

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
| 2026-12-13 | (zmiana cyklu) |  |  |  | Dodana sekcja „Dalej na własną rękę” (kryterium T9): bezpłatne materiały PL i EN z biblioteki cyklu |
