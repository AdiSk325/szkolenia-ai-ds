# Po szkoleniu: Skille, przepis, który działa bez Ciebie

Jedna strona na najbliższe 30 dni. Wszystko, co tu jest, możesz skopiować do swojej notatki.

> Babcia wie, ile to szczypta. Ty nie. Prompt z głowy działa, bo dopowiadasz resztę. Skill to ten sam przepis spisany tak, że działa bez Ciebie.

## Drabina: jak wysoko wejść

| Szczebel | Wystarczy, gdy |
| --- | --- |
| prompt | robisz to raz |
| instrukcja stała | zawsze chcesz tego samego tonu albo formy |
| **skill** | robisz to trzeci raz albo ktoś inny ma to robić tak samo |
| agent | zadanie ma wiele kroków i narzędzia; **człowiek zatwierdza** wysyłkę, zmiany danych i decyzje o ludziach |
| automatyzacja | proces stały, sprawdzony na wielu przypadkach |

Wejdź tak wysoko, jak zadanie potrzebuje. Nie wyżej.

## Szablon SKILL.md do skopiowania

```
---
name: ____
description: ____ (co robi). Użyj, gdy ____ (kiedy).
---
## Wejście      co dostaje
## Kroki        1. ____ 2. ____ 3. ____
## Forma wyniku ____
## Zasady       Nie zgaduj: czego brakuje, napisz „do ustalenia”. ____
## Przykład     jedno wejście i gotowy wynik
## Właściciel   ____, data zmiany ____
```

Opis mówi, kiedy. Reszta mówi, jak. Narzędzie wybiera skill tylko po opisie, więc „pomaga w różnych rzeczach” nie zadziała.

## Zadanie na 30 dni

1. **Przepis dla zadania kotwicy:** jeden plik SKILL.md.
2. **Pięć własnych przypadków:** cztery typowe i jeden brzegowy (brak danych, dziwny format, nic do zrobienia). Po każdej poprawce pliku puść wszystkie pięć.
3. **Jedna osoba, która go używa:** daj plik koledze i milcz. Każde jego pytanie to brakujące zdanie w pliku.

W ankiecie po 30 dniach (link w wiadomości po szkoleniu) zgłoś: ile przypadków przechodzi i czy ktoś poza Tobą go używa.

## Gdzie go użyć

- Zawsze: wklej treść pliku jako pierwszą wiadomość nowej rozmowy, potem wejście.
- Agent w Copilot Chat ze skillem (Agent Builder), jeśli administrator na to pozwala. Osobiste skille w rozmowie mają tylko osoby z licencją Microsoft 365 Copilot.
- Agent nie wysyła niczego na zewnątrz, nie zmienia danych w systemach i nie decyduje o ludziach bez człowieka. Mail, który czyta agent, może wydawać mu polecenia.

## Dalej na własną rękę

| Kategoria | Materiał | Język |
| --- | --- | --- |
| Oficjalne materiały dostawców | [Add skills to your declarative agent in Agent Builder](https://learn.microsoft.com/pl-pl/plugins/agent-builder-add-skills) · [Building effective AI agents](https://www.anthropic.com/engineering/building-effective-agents) | PL (interfejs)/EN · EN |
| Kursy i szkolenia | [Anthropic Academy: AI Fluency](https://anthropic.skilljar.com/) | EN |
| Podcasty | [Hard Fork](https://podcasts.apple.com/us/podcast/id1528594034) · [AI CODZIENNIE](https://rephonic.com/podcasts/ai-codziennie-czyli-co-slychac-w-sztucznej-intelig) | EN · PL |
| Wywiady i rozmowy | [Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog) | EN |
| Debaty | [Open to Debate](https://podcasts.apple.com/lr/podcast/open-to-debate/id216713308) · [Czy sztuczna inteligencja pomoże Polsce?](https://www.youtube.com/watch?v=xioRP0tHigU) | EN · PL |

Uwaga: materiały dostawców uczą ich własnych narzędzi. Po polsku nie znaleźliśmy sprawdzonego kursu ani rozmowy o skillach bez kodu (stan 13.12.2026).

## Bibliografia

| Źródło | Rodzaj | Czego nie mówi |
| --- | --- | --- |
| [Anthropic: Donating Agent Skills to the Agentic AI Foundation, 22.10.2026](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) | doniesienie | liczby platform podaje sam autor formatu |
| [Microsoft Learn: Add skills to your declarative agent in Agent Builder](https://learn.microsoft.com/pl-pl/plugins/agent-builder-add-skills) | dokumentacja | czy Twój administrator włączył Agent Builder |
| [Microsoft Support: Create and edit skills with Copilot](https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot) | dokumentacja | stan na listopad 2026 |
| [GitHub Changelog: GitHub Copilot now supports Agent Skills, 18.12.2025](https://github.blog/changelog/2025-12-18-github-copilot-now-supports-agent-skills/) | dokumentacja | narzędzie dla programistów |
| [Anthropic: Building effective AI agents, 2024](https://www.anthropic.com/engineering/building-effective-agents) | dokumentacja | tekst dla inżynierów |
| [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) | raport | lista ryzyk, nie pomiar częstości ataków |

Animacje ze szkolenia („Drabina”, „Półka z przepisami”, „Pięć przypadków”) są schematami poglądowymi, nie pomiarem. Wyniki ćwiczeń to własny pomiar Waszej grupy.

## Co dalej

Liderzy: **05 AI dla Chapter Leadera** (wspólna biblioteka skilli w kontrakcie zespołu). Product Ownerzy: **12 AI dla Product Ownera** (szablon historyjki jako skill zespołu). Twórcy: **07 Budowa agentów i skilli**.
