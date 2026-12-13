# 11. Modele otwarte, lokalnie i on-prem: własna infrastruktura AI

**Dane nie mogą wyjść z firmy? To nie znaczy, że AI odpada.**

| | |
| --- | --- |
| Dla kogo | C. Twórca, D. Dane (do wyboru); także IT, architekci i osoby decydujące o narzędziach |
| Czas i forma | 180 min, warsztat przy komputerach |
| Wymagania | 04 (zalecane 06) |

## Główny cel

Po tym szkoleniu uczestnik uruchamia model otwartowagowy na własnym komputerze, porównuje go uczciwie z modelem w chmurze na swoich zadaniach i potrafi uzasadnić wybór: chmura, on-prem czy hybryda.

## Tematyka

- Chmura, on-prem i hybryda: kiedy który wariant
- Modele frontierowe, małe i otwartowagowe; open weights a open source; licencje
- Polskie modele: Bielik i PLLuM
- Model na laptopie: LM Studio i Ollama, lokalne API
- Model lokalny czy chmurowy: porównanie na trzech typach zadań
- Architektura agentowa on-prem: vLLM, n8n lub framework, MCP, RAG, monitoring

## Jak to wygląda

Zaczynamy od demonstracji na prawdziwym zadaniu, potem ćwiczenia na Twoich zadaniach (liczba ćwiczeń: 3). Teza, którą sprawdzamy: „Dane, które nie mogą wyjść z firmy, nie wykluczają AI: mały model otwartowagowy uruchomiony lokalnie wygrywa w prostych, powtarzalnych zadaniach, a przegrywa w trudnym rozumowaniu.”.

## Gdzie AI nie pomaga

Małe modele lokalne słabo radzą sobie z trudnym rozumowaniem, długim kodem i rzadką wiedzą. On-prem to koszt sprzętu i ludzi do utrzymania: dla kilku osób i danych zielonych zwykle się nie opłaca.

## Miejsce w cyklu

- Korzysta z: 01: jak działa model; 02: sposoby dostępu; 04: agenci; 06 (zalecane): praca z API w VS Code
- Przygotowuje do: 07: agenci z lokalnym modelem przez API zgodne z OpenAI; 09: Model Serving w Databricks; 10: projekt na danych wrażliwych

## Co wynosisz

- Model otwartowagowy działający na Twoim komputerze
- Własne porównanie: gdzie model lokalny wystarcza
- Kartę decyzji chmura / on-prem / hybryda dla procesu firmy

## Przygotuj przed szkoleniem

- Laptop z min. 16 GB RAM
- Zainstalowane LM Studio lub Ollama i pobrane modele (instrukcja tydzień wcześniej)

## Dalej na własną rękę

Bezpłatne materiały, od których warto zacząć po szkoleniu. Pełna lista: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

- **EN** [Ollama: quickstart](https://docs.ollama.com/quickstart.md): instalacja modelu lokalnego krok po kroku
- **EN** [Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction): kurs agentów, które mogą działać na modelu lokalnym
- **PL** [Bliskie Spotkania z AI](https://rephonic.com/podcasts/bliskie-spotkania-z-ai): po polsku: architektura i infrastruktura AI
- **PL** [Dokąd zmierza sztuczna inteligencja? prof. Andrzej Dragan (didaskalia #159)](https://www.youtube.com/watch?v=QalHlv3LbuY): po polsku: szeroko o kierunku rozwoju AI
- **PL** [Czy sztuczna inteligencja pomoże Polsce? (A. Dragan, A. Przegalińska, A. Suchwałko)](https://www.youtube.com/watch?v=xioRP0tHigU): po polsku: panel o AI w Polsce i suwerenności technologicznej

Konspekt trenera: [moduly/11-modele-otwarte-i-infrastruktura](../../moduly/11-modele-otwarte-i-infrastruktura/README.md)
