# 06. AI w kodowaniu i projektach

Konspekt trenera. Wersja robocza do dopracowania.

| | |
| --- | --- |
| Poziom | 2 Praca z AI |
| Ścieżki | C. Twórca, D. Dane |
| Czas | 180 min |
| Forma | warsztat przy komputerach |
| Liczba osób | do 12 |
| Wymagania wstępne | 03 + codzienna praca z kodem |
| Narzędzia i dostępy | VS Code, GitHub Copilot (chat, edycje, tryb agenta), repo ćwiczeniowe z testami |
| Status | szkic |
| Fakty o narzędziach sprawdzone | do zrobienia przed pierwszą edycją |

## Po tym szkoleniu uczestnik…

…prowadzi zadanie od opisu do zmiany w kodzie z agentem w VS Code w cyklu: zbadaj, zaplanuj, zaimplementuj, zweryfikuj, i ma w repo plik instrukcji dla agenta.

## Teza do obalenia

„Agent pisze szybciej, ale bez testów nie przyspieszasz.” Ćwiczenie 2 mierzy czas w parach: zadanie z agentem i bez, łącznie z doprowadzeniem testów do zielonego.

## Bohater i jego poniedziałek

Programista lub analityk, który używa podpowiedzi Copilota, ale nie dał jeszcze agentowi całego zadania, bo nie ufa wynikowi.

## Cele

Uczestnik potrafi:

1. wybrać tryb pracy (podpowiedzi, chat, edycje, agent) odpowiedni do zadania
2. przeprowadzić zadanie w cyklu: zbadaj, zaplanuj, zaimplementuj, zweryfikuj
3. napisać plik instrukcji repo (`.github/copilot-instructions.md` lub `AGENTS.md`)
4. zweryfikować zmianę agenta testami, lintem i przeglądem
5. wskazać ryzyka: sekrety, zmyślone zależności, licencje, deskilling

## Agenda

| Czas | Blok | Forma | Po co |
| --- | --- | --- | --- |
| 0:00–0:10 | Demo: zgłoszenie, plan, implementacja i testy w trybie agenta | demo (nagranie) | Pokaż, potem powiedz |
| 0:10–0:15 | Teza i agenda; badanie METR jako uczciwe ostrzeżenie | kadr z liczbą | Teza do obalenia |
| 0:15–0:35 | Tryby pracy i agenci kodujący: GitHub Copilot, Claude Code, OpenAI Codex, Google Antigravity, Cursor; podpowiedzi, chat, edycje, agent lokalny, agent w chmurze | zrzuty ekranu, tabela porównawcza | Wybór narzędzia do zadania |
| 0:35–0:50 | Kontekst i instrukcje: pliki, workspace, plik instrukcji repo, AGENTS.md | przykład pliku | Agent zna zasady zespołu |
| 0:50–1:20 | Ćwiczenie 1: Feature z testami w trybie agenta | ćwiczenie indywidualne | Cykl pracy |
| 1:20–1:30 | Przerwa |  |  |
| 1:30–1:50 | Weryfikacja: co jest naszym Lean? Testy, typy, lint, CI, przegląd przez AI i człowieka | schemat | Nić weryfikacji |
| 1:50–2:20 | Ćwiczenie 2: Z agentem i bez, w parach | ćwiczenie w parach | Sprawdza tezę |
| 2:20–2:40 | Ryzyka: sekrety, zmyślone pakiety, licencje, bezpieczeństwo, deskilling juniorów | kadry z przykładami | Granica |
| 2:40–3:00 | Ćwiczenie 3: Plik instrukcji naszego repo; podsumowanie, ankieta | ćwiczenie + wezwanie do działania | Produkt zespołu |

## Ćwiczenia

| # | Ćwiczenie | Czas | Forma | Sprawdza cel |
| --- | --- | --- | --- | --- |
| 1 | [Feature z testami w trybie agenta](cwiczenia/cw-01-feature-z-testami-w-trybie-agenta.md) | 30 min | indywidualnie | 2 |
| 2 | [Z agentem i bez](cwiczenia/cw-02-z-agentem-i-bez.md) | 30 min | w parach | 4 |
| 3 | [Plik instrukcji naszego repo](cwiczenia/cw-03-plik-instrukcji-repo.md) | 15 min | indywidualnie lub zespołami | 3 |

## Kąt lidera

Lider techniczny decyduje o zasadach przeglądu kodu pisanego z AI, o tym, czy PR oznacza użycie agenta, i o tym, jakie zadania juniorzy robią bez agenta.

## Gdzie AI nie pomaga

Agent słabo radzi sobie z decyzjami architektonicznymi bez kontekstu, kodem bez testów i domeną, której nie opisano. W znanym sobie kodzie doświadczony programista może być z AI wolniejszy (METR).

## Najsilniejszy kontrargument

> Badanie METR pokazało, że z AI jesteśmy wolniejsi.

Odpowiedź: Pokazało to dla doświadczonych osób w znanych im repozytoriach i narzędzi z początku 2025 r. Dlatego mierzymy sami w ćwiczeniu 2, a reguła brzmi „zostań, jeśli wygrywa”.

## Pojęcia ze słownika

Pojęcia, które padają w tym module. Wyjaśnienia i źródła w [słowniku](../../docs/slownik.md).

- [agent kodujący, tryb agenta, GitHub Copilot, Claude Code, OpenAI Codex, Google Antigravity, Cursor, plik instrukcji repo](../../docs/slownik.md#7-ai-w-kodowaniu)
- [limit użycia](../../docs/slownik.md#4-sposoby-dostępu-do-modeli)

## Dalej na własną rękę

Wędka dla zainteresowanych (kryterium T9). Nie powtarzamy na szkoleniu tego, co te materiały robią dobrze. Opisy, zastrzeżenia i daty sprawdzenia: [biblioteka materiałów otwartych](../../docs/materialy-otwarte.md).

| Kategoria | Pozycja | Język | Po co |
| --- | --- | --- | --- |
| Oficjalne materiały dostawców | [Best practices for using GitHub Copilot](https://docs.github.com/en/enterprise-cloud@latest/copilot/get-started/best-practices) (MO-D8) | EN | oficjalne dobre praktyki GitHub Copilot |
| Kursy i szkolenia | [Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction) (MO-K3)<br>PL: brak sprawdzonego kursu o kodowaniu z AI (stan 2026-12-13) | EN, PL | agenci od podstaw, z certyfikatem |
| Podcasty | [Latent Space: The AI Engineer Podcast](https://podcasts.apple.com/us/podcast/latent-space-the-ai-engineer-podcast-codegen-agents/id1674008350) (MO-P5)<br>[Bliskie Spotkania z AI](https://rephonic.com/podcasts/bliskie-spotkania-z-ai) (MO-P2) | EN, PL | inżynierowie o agentach kodujących; po polsku: rozmowy techniczne |
| Wywiady i rozmowy | [Terence Tao: Kepler, Newton, and the true nature of mathematical discovery](https://dwarkesh.com/p/terence-tao) (MO-W2) | EN | weryfikacja jako wąskie gardło: to samo dotyczy przeglądu kodu |
| Debaty | [Open to Debate](https://podcasts.apple.com/lr/podcast/open-to-debate/id216713308) (MO-B3)<br>[Czy sztuczna inteligencja pomoże Polsce? (A. Dragan, A. Przegalińska, A. Suchwałko)](https://www.youtube.com/watch?v=xioRP0tHigU) (MO-B2) | EN, PL | debata o zaufaniu do agentów; po polsku: panel o AI w Polsce |

## Powiązania w cyklu

- Korzysta z: 03: struktura promptu; 04: drabina autonomii
- Przygotowuje do: 07: skille i agenci w repo; 08: kodowanie z AI w analizie danych
- Mapa całego cyklu: [docs/mapa-programu.md](../../docs/mapa-programu.md)

## Pomiar

- Ankieta: wspólny rdzeń z [szablonu](../../szablony/ankieta-przed-po.md) i pytania modułowe:
    - Jakich trybów Copilota używasz? (podpowiedzi / chat / edycje / agent)
    - Czy Twoje repo ma plik instrukcji dla agenta?
- Ćwiczenie sprawdzające tezę: ćwiczenie 2 „Z agentem i bez”
- Miara po 30 dniach: Liczba repozytoriów z plikiem instrukcji; odsetek osób używających trybu agenta co tydzień

## Materiały

- Plan slajdów: [slajdy/README.md](slajdy/README.md)
- Ćwiczenia: [cwiczenia/](cwiczenia/)
- Źródła z oznaczeniami: [materialy/zrodla.md](materialy/zrodla.md)
- Handouty i dane ćwiczeniowe: [materialy/](materialy/)

## Ryzyka i plan B

| Ryzyko | Plan B |
| --- | --- |
| Różne wersje VS Code i Copilota u uczestników | Lista kontrolna instalacji wysłana tydzień wcześniej; 15 minut zapasu na starcie |
| Ograniczenia planu Copilota (modele, limity zapytań) | Sprawdzić plan i limity przed edycją |

## Pytania otwarte

- [ ] Plan GitHub Copilot i dostępne modele
- [ ] Repo ćwiczeniowe: język (Python?), zestaw zgłoszeń i par zadań
- [ ] Czy agent w chmurze (coding agent) jest dostępny
- [ ] Pre-mortem: „Jest miesiąc po szkoleniu i nikt nie zmienił sposobu pracy. Dlaczego?”

## Historia edycji

| Data | Grupa | Osób | Ankieta (śr. 1–5) | Wniosek | Zmiana na następną edycję |
| --- | --- | --- | --- | --- | --- |
| 2026-12-13 | (zmiana cyklu) |  |  |  | Dodana sekcja „Dalej na własną rękę” (kryterium T9): bezpłatne materiały PL i EN z biblioteki cyklu |
