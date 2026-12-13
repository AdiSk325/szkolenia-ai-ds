# 11. Modele otwarte, lokalnie i on-prem: własna infrastruktura AI

Konspekt trenera. Wersja robocza do dopracowania.

| | |
| --- | --- |
| Poziom | 3 Budowanie (moduł do wyboru) |
| Ścieżki | C. Twórca, D. Dane (do wyboru); także IT, architekci i osoby decydujące o narzędziach |
| Czas | 180 min |
| Forma | warsztat przy komputerach |
| Liczba osób | do 12 |
| Wymagania wstępne | 04 (zalecane 06) |
| Narzędzia i dostępy | laptop z min. 16 GB RAM (lepiej GPU lub Apple Silicon), LM Studio lub Ollama, dostęp do modelu w chmurze do porównania; opcjonalnie serwer z GPU i n8n do demo |
| Status | szkic |
| Fakty o narzędziach sprawdzone | do zrobienia przed pierwszą edycją |

## Po tym szkoleniu uczestnik…

…uruchamia model otwartowagowy na własnym komputerze, porównuje go uczciwie z modelem w chmurze na swoich zadaniach i potrafi uzasadnić wybór: chmura, on-prem czy hybryda.

## Teza do obalenia

„Dane, które nie mogą wyjść z firmy, nie wykluczają AI: mały model otwartowagowy uruchomiony lokalnie wygrywa w prostych, powtarzalnych zadaniach, a przegrywa w trudnym rozumowaniu.” Ćwiczenie 2 porównuje model lokalny i chmurowy na trzech typach zadań tą samą rubryką.

## Bohater i jego poniedziałek

Osoba z zespołu danych lub IT, która słyszy „tych danych nie wolno wkleić do ChatGPT” i chce wiedzieć, czy jest inna droga niż rezygnacja z AI.

## Cele

Uczestnik potrafi:

1. wyjaśnić różnice między modelem frontierowym, małym i otwartowagowym oraz między open weights a open source
2. uruchomić model otwartowagowy (np. Bielik, PLLuM, Gemma, Qwen) w LM Studio lub Ollama i połączyć się z nim przez lokalne API zgodne z OpenAI
3. porównać model lokalny i chmurowy na trzech typach zadań według rubryki, z czasem i kosztem
4. narysować architekturę agentową on-prem: serwer modelu, orkiestracja, narzędzia (MCP), RAG, monitoring, interfejs
5. przygotować kartę decyzji chmura / on-prem / hybryda dla jednego procesu firmy

## Agenda

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:10 | Demo: ten sam wewnętrzny dokument streszczony przez Bielika w LM Studio na laptopie bez internetu i przez model w chmurze | demo (nagranie) | Pokaż, potem powiedz |
| 0:10–0:15 | Teza i agenda | kadr z tezą | Obietnica |
| 0:15–0:35 | Mapa: chmura, on-prem, hybryda; sposoby dostępu do modeli; open weights a open source; licencje; polskie modele | jeden schemat + tabela sposobów dostępu | Wspólny język |
| 0:35–1:05 | Ćwiczenie 1: Model na moim komputerze | ćwiczenie indywidualne | Doświadczenie zamiast opowieści |
| 1:05–1:15 | Przerwa |  |  |
| 1:15–1:45 | Ćwiczenie 2: Lokalny czy chmura, na trzech typach zadań | ćwiczenie w parach | Sprawdza tezę |
| 1:45–2:10 | Architektura agentowa on-prem: GPU i vLLM, API zgodne z OpenAI, n8n lub framework agentowy, serwery MCP, baza wektorowa i RAG, monitoring, Open WebUI; koszty i utrzymanie | schemat + krótkie demo n8n z lokalnym modelem | Od laptopa do firmy |
| 2:10–2:40 | Ćwiczenie 3: Karta decyzji dla procesu firmy | ćwiczenie w grupach | Decyzja z uzasadnieniem |
| 2:40–3:00 | Podsumowanie, ankieta | wezwanie do działania | Miara |

## Ćwiczenia

| # | Ćwiczenie | Czas | Forma | Sprawdza cel |
| --- | --- | --- | --- | --- |
| 1 | [Model na moim komputerze](cwiczenia/cw-01-model-na-moim-komputerze.md) | 30 min | indywidualnie | 2 |
| 2 | [Lokalny czy chmura](cwiczenia/cw-02-lokalny-czy-chmura.md) | 30 min | w parach | 3 |
| 3 | [Karta decyzji: chmura, on-prem czy hybryda](cwiczenia/cw-03-karta-decyzji-chmura-on-prem.md) | 30 min | w grupach po 3–4 | 5 |

## Kąt lidera

Lider i osoby decydujące o narzędziach dostają tu kryteria do rozmowy z IT i bezpieczeństwem: kiedy wystarczy subskrypcja firmowa, kiedy platforma chmurowa w naszym regionie, a kiedy własny serwer.

## Gdzie AI nie pomaga

Małe modele lokalne słabo radzą sobie z trudnym rozumowaniem, długim kodem i rzadką wiedzą. On-prem to koszt sprzętu i ludzi do utrzymania: dla kilku osób i danych zielonych zwykle się nie opłaca.

## Najsilniejszy kontrargument

> Lokalne modele są dużo gorsze, szkoda czasu.

Odpowiedź: W trudnych zadaniach tak, i ćwiczenie 2 to pokazuje. Ale przy danych, które nie mogą wyjść z firmy, alternatywą nie jest model w chmurze, tylko brak AI. W klasyfikacji i ekstrakcji mały model zwykle wystarcza.

## Pojęcia ze słownika

Pojęcia, które padają w tym module. Wyjaśnienia i źródła w [słowniku](../../docs/slownik.md).

- [model frontierowy, mały, otwartowagowy, open weights a open source, kwantyzacja, Bielik, PLLuM, rodziny modeli](../../docs/slownik.md#2-modele-duże-małe-otwarte-polskie)
- [chmura, on-prem, hybryda, LM Studio, Ollama, llama.cpp, vLLM, Open WebUI, GPU, baza wektorowa](../../docs/slownik.md#8-infrastruktura-chmura-on-prem-lokalnie)
- [sposoby dostępu, API zgodne z OpenAI](../../docs/slownik.md#4-sposoby-dostępu-do-modeli)
- [n8n, frameworki agentowe, OpenClaw](../../docs/slownik.md#6-agenci-i-narzędzia-do-budowy-agentów)
- [RAG, embedding, parametry, fine-tuning](../../docs/slownik.md#1-podstawy)

## Dalej na własną rękę

Wędka dla zainteresowanych (kryterium T9). Nie powtarzamy na szkoleniu tego, co te materiały robią dobrze. Opisy, zastrzeżenia i daty sprawdzenia: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

| Kategoria | Pozycja | Język | Po co |
| --- | --- | --- | --- |
| Oficjalne materiały dostawców | [Ollama: quickstart](https://docs.ollama.com/quickstart.md) (MO-D11)<br>[Building effective AI agents](https://www.anthropic.com/engineering/building-effective-agents) (MO-D9) | EN | instalacja modelu lokalnego krok po kroku; kiedy w ogóle potrzebny jest agent |
| Kursy i szkolenia | [Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction) (MO-K3)<br>PL: brak sprawdzonego kursu o modelach lokalnych (stan 2026-12-13) | EN, PL | kurs agentów, które mogą działać na modelu lokalnym |
| Podcasty | [Bliskie Spotkania z AI](https://rephonic.com/podcasts/bliskie-spotkania-z-ai) (MO-P2)<br>[Latent Space: The AI Engineer Podcast](https://podcasts.apple.com/us/podcast/latent-space-the-ai-engineer-podcast-codegen-agents/id1674008350) (MO-P5) | PL, EN | po polsku: architektura i infrastruktura AI; inżynierowie o modelach otwartych i sprzęcie |
| Wywiady i rozmowy | [Dokąd zmierza sztuczna inteligencja? prof. Andrzej Dragan (didaskalia #159)](https://www.youtube.com/watch?v=QalHlv3LbuY) (MO-W3) | PL | po polsku: szeroko o kierunku rozwoju AI |
| Debaty | [Czy sztuczna inteligencja pomoże Polsce? (A. Dragan, A. Przegalińska, A. Suchwałko)](https://www.youtube.com/watch?v=xioRP0tHigU) (MO-B2)<br>[Open to Debate](https://podcasts.apple.com/lr/podcast/open-to-debate/id216713308) (MO-B3) | PL, EN | po polsku: panel o AI w Polsce i suwerenności technologicznej; zaufanie do agentów z dostępem do danych |

## Powiązania w cyklu

- Korzysta z: 01: jak działa model; 02: sposoby dostępu; 04: agenci; 06 (zalecane): praca z API w VS Code
- Przygotowuje do: 07: agenci z lokalnym modelem przez API zgodne z OpenAI; 09: Model Serving w Databricks; 10: projekt na danych wrażliwych
- Mapa całego cyklu: [docs/mapa-programu.md](../../docs/mapa-programu.md)

## Pomiar

- Ankieta: wspólny rdzeń z [szablonu](../../szablony/ankieta-przed-po.md) i pytania modułowe:
    - Czy potrafisz wyjaśnić różnicę między modelem otwartowagowym a modelem w chmurze?
    - Czy wiesz, jakie dane w Twoim zespole wymagają rozwiązania on-prem?
- Ćwiczenie sprawdzające tezę: ćwiczenie 2 „Lokalny czy chmura”
- Miara po 30 dniach: Liczba procesów z kartą decyzji; liczba zespołów, które przetestowały model lokalny na swoich danych

## Materiały

- Plan slajdów: [slajdy/README.md](slajdy/README.md)
- Ćwiczenia: [cwiczenia/](cwiczenia/)
- Źródła z oznaczeniami: [materialy/zrodla.md](materialy/zrodla.md)
- Handouty i dane ćwiczeniowe: [materialy/](materialy/)

## Ryzyka i plan B

| Ryzyko | Plan B |
| --- | --- |
| Słabe laptopy uczestników, brak GPU | Najmniejsze modele (ok. 4B) i kwantyzacja 4-bit; wariant: jeden wspólny serwer z Ollama lub vLLM |
| Polityka IT blokuje instalację oprogramowania | Wspólny serwer szkoleniowy i Open WebUI w przeglądarce; zgoda IT 2 tygodnie wcześniej |
| Pobieranie modeli zajmuje dużo czasu | Modele pobrane przed szkoleniem, kopia na dysku sieciowym |

## Pytania otwarte

- [ ] Czy firma ma lub planuje serwer z GPU do modeli lokalnych
- [ ] Warunki użytkowania Bielika (bielik.ai/terms) do przeczytania z prawnikiem; wybór wariantów PLLuM bez „nc” w nazwie
- [ ] Czy włączamy demo n8n z lokalnym modelem
- [ ] Pre-mortem: „Jest miesiąc po szkoleniu i nikt nie zmienił sposobu pracy. Dlaczego?”

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
| 2026-12-13 | (zmiana cyklu) |  |  |  | Dodana sekcja „Dalej na własną rękę” (kryterium T9): bezpłatne materiały PL i EN z biblioteki cyklu |
