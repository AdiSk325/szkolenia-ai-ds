# 06. AI w kodowaniu i projektach

**Agent pisze szybciej. Ty odpowiadasz za to, że działa.**

| | |
| --- | --- |
| Dla kogo | C. Twórca, D. Dane |
| Czas i forma | 180 min, warsztat przy komputerach |
| Wymagania | 03 + codzienna praca z kodem |

## Główny cel

Po tym szkoleniu uczestnik prowadzi zadanie od opisu do zmiany w kodzie z agentem w VS Code w cyklu: zbadaj, zaplanuj, zaimplementuj, zweryfikuj, i ma w repo plik instrukcji dla agenta.

## Tematyka

- Agenci kodujący: GitHub Copilot, Claude Code, OpenAI Codex, Google Antigravity, Cursor
- Tryby pracy: podpowiedzi, chat, edycje, agent lokalny i w chmurze
- Cykl: zbadaj, zaplanuj, zaimplementuj, zweryfikuj
- Plik instrukcji repo (`AGENTS.md`, `copilot-instructions.md`)
- Weryfikacja: testy, typy, lint, CI, przegląd przez AI i człowieka
- Ryzyka: sekrety, zmyślone pakiety, licencje, deskilling

## Jak to wygląda

Zaczynamy od demonstracji na prawdziwym zadaniu, potem ćwiczenia na Twoich zadaniach (liczba ćwiczeń: 3). Teza, którą sprawdzamy: „Agent pisze szybciej, ale bez testów nie przyspieszasz.”.

## Gdzie AI nie pomaga

Agent słabo radzi sobie z decyzjami architektonicznymi bez kontekstu, kodem bez testów i domeną, której nie opisano. W znanym sobie kodzie doświadczony programista może być z AI wolniejszy (METR).

## Miejsce w cyklu

- Korzysta z: 03: struktura promptu; 04: drabina autonomii
- Przygotowuje do: 07: skille i agenci w repo; 08: kodowanie z AI w analizie danych

## Co wynosisz

- Feature zrobiony z agentem i doprowadzony do zielonych testów
- Własny pomiar: zadanie z agentem i bez
- Plik instrukcji dla swojego repo

## Przygotuj przed szkoleniem

- VS Code z GitHub Copilot
- Dostęp do repo ćwiczeniowego

## Dalej na własną rękę

Bezpłatne materiały, od których warto zacząć po szkoleniu. Pełna lista: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

- **EN** [Best practices for using GitHub Copilot](https://docs.github.com/en/enterprise-cloud@latest/copilot/get-started/best-practices): oficjalne dobre praktyki GitHub Copilot
- **EN** [Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction): agenci od podstaw, z certyfikatem
- **EN** [Latent Space: The AI Engineer Podcast](https://podcasts.apple.com/us/podcast/latent-space-the-ai-engineer-podcast-codegen-agents/id1674008350): inżynierowie o agentach kodujących
- **EN** [Terence Tao: Kepler, Newton, and the true nature of mathematical discovery](https://dwarkesh.com/p/terence-tao): weryfikacja jako wąskie gardło: to samo dotyczy przeglądu kodu
- **EN** [Open to Debate](https://podcasts.apple.com/lr/podcast/open-to-debate/id216713308): debata o zaufaniu do agentów
- **PL** [Bliskie Spotkania z AI](https://rephonic.com/podcasts/bliskie-spotkania-z-ai): po polsku: rozmowy techniczne

Konspekt trenera: [moduly/06-ai-w-kodowaniu](../../moduly/06-ai-w-kodowaniu/README.md)
