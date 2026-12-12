# 07. Budowa własnych agentów i zestawów skilli

**Zbuduj agenta, któremu zespół może zaufać, bo sprawdziłeś go na liczbach.**

| | |
| --- | --- |
| Dla kogo | C. Twórca (zalecane dla D) |
| Czas i forma | 2 × 180 min (dwie sesje w odstępie 1–2 tygodni), warsztat przy komputerach |
| Wymagania | 04, 06 |

## Główny cel

Po tym szkoleniu uczestnik buduje w repo zespołu skill, wyspecjalizowanego agenta i serwer MCP, sprawdza je zestawem przypadków testowych i udostępnia zespołowi jako pakiet.

## Tematyka

- Architektura: instrukcje, skille, agenci, narzędzia, MCP, hooki, pluginy
- Frameworki i platformy: LangGraph, CrewAI, Microsoft Agent Framework, SDK dostawców, n8n
- Skill w repo (`SKILL.md`) i agent z ograniczonymi narzędziami
- Własny serwer MCP podłączony do agenta
- Ewaluacja na zestawie przypadków przed i po poprawkach
- Bezpieczeństwo: prompt injection, uprawnienia, sekrety; przypadek OpenClaw

## Jak to wygląda

Zaczynamy od demonstracji na prawdziwym zadaniu, potem ćwiczenia na Twoich zadaniach (liczba ćwiczeń: 4). Teza, którą sprawdzamy: „Dobry agent to instrukcje, narzędzia i ewaluacja. Bez ewaluacji to tylko demo.”.

## Gdzie AI nie pomaga

Agent z szerokimi uprawnieniami i niezaufanym wejściem (maile, strony, zgłoszenia od klientów) to ryzyko prompt injection. Nie każda procedura potrzebuje agenta: skrypt bywa prostszy i pewniejszy.

## Miejsce w cyklu

- Korzysta z: 04: karta skilla; 06: plik instrukcji repo i cykl pracy z agentem
- Przygotowuje do: 09 (agenci w Databricks), 10 (projekt końcowy)

## Co wynosisz

- Skill, agent i serwer MCP w repo zespołu
- Pakiet zespołowy z README i wynikiem ewaluacji
- Checklistę bezpieczeństwa agenta

## Przygotuj przed szkoleniem

- Plik instrukcji repo z modułu 06
- Python lub Node w VS Code

Konspekt trenera: [moduly/07-budowa-agentow-i-skilli](../../moduly/07-budowa-agentow-i-skilli/README.md)
