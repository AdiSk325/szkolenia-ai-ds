# Szkolenia AI: od pytania do materiału

Repozytorium trenera. Punktem wyjścia jest pytanie albo problem, na przykład „AI brzmi pewnie. Skąd mam wiedzieć, czy ma rację?”. Do pytania zbieramy sprawdzoną wiedzę, dobieramy formę i budujemy materiał, z którego odbiorca wychodzi z czymś do użycia od jutra. Odbiorcy: autor, znajomi i ludzie w firmie.

> **Zastrzeżenie.** To prywatny projekt autora w publicznym repozytorium. Styl wizualny części materiałów (kolory, krój Inter, układy) jawnie opiera się na publicznej identyfikacji wizualnej Erste Group ([komunikat prasowy, 27.12.2022](https://www.erstegroup.com/en/news-media/press-releases/2022/12/27/new-brand-identity-erste-group)). Treści, układy i pomysły na szkolenia są prywatną pracą autora. To nie są oficjalne materiały Erste Group ani żadnej spółki z grupy i nie wyrażają ich stanowiska. Nie używamy logo ani innych znaków firmowych.

## Od czego zacząć

| Szukasz | Zajrzyj do |
| --- | --- |
| Gotowych materiałów i tego, co jest w toku | [materialy/](materialy/README.md) |
| Historii, analogii i cytatów do nowych materiałów | [wiedza/przyklady/](wiedza/przyklady/README.md) |
| Źródeł i tego, co z nich wynika | [wiedza/](wiedza/README.md) |
| Bezpłatnych kursów, podcastów i rozmów po polsku i angielsku | [docs/materialy-otwarte.md](docs/materialy-otwarte.md) |
| Znaczenia pojęcia | [docs/slownik.md](docs/slownik.md) |
| Starszych szkoleń i ćwiczeń | [Moduły](#moduły-mapa-tematów-i-zapas-treści) |

## Jak powstaje materiał

1. **Wiedza.** Źródło dostaje kartę, a temat stronę syntezy w [wiedza/](wiedza/README.md). Repozytorium jest publiczne, więc trafiają tu tylko własne streszczenia i krótkie cytaty.
2. **Forma.** Karta materiału proponuje formę dopasowaną do pytania i odbiorcy. Wybiera trener.
3. **Scenariusz.** Pełna treść przechodzi krytykę i poprawki. Akceptuje trener.
4. **Materiał.** Powstaje z zaakceptowanego scenariusza, domyślnie jako prosta strona HTML, którą da się przenieść do Confluence.

Każdy materiał ma własny folder. Gdy coś zależy od firmy, jest w nim plik `pytania-do-agenta-firmowego.md`: o co zapytać firmowego agenta AI, aby dostosować szkolenie w środowisku służbowym. Wersje firmowe powstają poza tym repozytorium.

Z agentem AI (Claude Code, Codex, Gemini CLI, Antigravity) wystarczy zadać pytanie. Zasady pracy czyta on z [AGENTS.md](AGENTS.md).

## Zasady i narzędzia

| Plik | Po co |
| --- | --- |
| [docs/zrodla-i-oznaczenia.md](docs/zrodla-i-oznaczenia.md) | Jak oznaczamy źródła: badanie, raport, doniesienie, dokumentacja, własny pomiar |
| [docs/kryteria-jakosci.md](docs/kryteria-jakosci.md) | Kryteria jakości z identyfikatorami |
| [docs/zasady-projektowania.md](docs/zasady-projektowania.md) | Reguły budowania szkoleń |
| [docs/pomiar-skutecznosci.md](docs/pomiar-skutecznosci.md) | Jak sprawdzamy, czy szkolenie zmieniło sposób pracy |
| [docs/pytania-otwarte.md](docs/pytania-otwarte.md) | Decyzje, których nie podejmie agent |
| [szablony/](szablony/) | Szablony, w tym [karta wiedzy](szablony/karta-wiedzy.md) |
| [one-pagery/](one-pagery/) | Opisy ścieżek i szkoleń z planu modułów |
| [.agents/skills/](.agents/skills/README.md) | Skille agentów AI. Większość opisuje jeszcze pracę z modułami i prezentacjami |

## Moduły: mapa tematów i zapas treści

Plan cyklu 13 szkoleń sprzed zmiany kierunku. Nie jest już główną linią pracy, ale zostaje: czerpiemy z niego tematy, ćwiczenia i źródła. Kick-off 00 jest zamrożony na wersji v11. Prezentacje mają moduły 00, 01, 04, 05 i 12, pozostałe są szkicami. Zależności między modułami: [docs/mapa-programu.md](docs/mapa-programu.md).

| # | Szkolenie | Poziom | Dla kogo | Czas |
| --- | --- | --- | --- | --- |
| 00 | [Dlaczego (nie) AI?](moduly/00-dlaczego-nie-ai/) | Start | Wszyscy zainteresowani (kick-off) | 30 min online |
| 01 | [AI 101: jak to działa i gdzie się myli](moduly/01-ai-101/) | 1 Fundamenty | Wszyscy | 90 min |
| 02 | [Chatboty w praktyce: Copilot Chat, ChatGPT i inne](moduly/02-chatboty-w-praktyce/) | 1 Fundamenty | Wszyscy | 120 min |
| 03 | [Prompty i instrukcje](moduly/03-prompty-i-instrukcje/) | 1 Fundamenty | Wszyscy | 120 min |
| 04 | [Skille i agenci bez kodu](moduly/04-skille-i-agenci-bez-kodu/) | 2 Praca z AI | Wszyscy | 120 min |
| 05 | [Chapter Leader z AI: zespół, który pracuje z AI](moduly/05-lider-zespolu-z-ai/) | 2 Praca z AI | Chapter Leaderzy | 90 min |
| 06 | [AI w kodowaniu i projektach](moduly/06-ai-w-kodowaniu/) | 2 Praca z AI | Techniczni | 180 min |
| 07 | [Budowa własnych agentów i zestawów skilli](moduly/07-budowa-agentow-i-skilli/) | 3 Budowanie | Techniczni | 2 × 180 min |
| 08 | [Data science w VS Code z AI](moduly/08-data-science-w-vscode/) | 3 Budowanie | DS, analitycy | 180 min |
| 09 | [Databricks z AI](moduly/09-databricks-z-ai/) | 4 Platforma | DS, DE | 2 × 180 min |
| 10 | [Projekt końcowy i demo day](moduly/10-projekt-koncowy/) | 4 Platforma | Ścieżki techniczne | 4 tyg. + 120 min |
| 11 | [Modele otwarte, lokalnie i on-prem](moduly/11-modele-otwarte-i-infrastruktura/) | 3 Budowanie (do wyboru) | C, D, IT, decydujący o narzędziach | 180 min |
| 12 | [Product Owner z AI: backlog, odkrywanie potrzeb, decyzje](moduly/12-product-owner-z-ai/) | 2 Praca z AI | Product Ownerzy | 120 min |

### Struktura modułu

```
moduly/NN-nazwa/
├── README.md          konspekt trenera: cele, agenda z czasami, ćwiczenia, kąt lidera, pomiar, pytania otwarte
├── slajdy/README.md   plan kadrów (jedna myśl na slajd), tu trafiają pliki prezentacji
├── cwiczenia/         jedno ćwiczenie = jeden plik (instrukcja dla uczestnika + przebieg dla trenera)
└── materialy/         źródła z oznaczeniami, handouty, dane ćwiczeniowe, nagrania demo
```

### Jak pracujemy nad modułem

1. Skopiuj brakujące pliki z [szablony/](szablony/).
2. Zacznij od zdania „Po tym szkoleniu uczestnik…” i tezy, którą da się obalić. Dopiero potem slajdy.
3. Przed pierwszą edycją przejdź checklistę z [docs/zasady-projektowania.md](docs/zasady-projektowania.md).
4. Po każdej edycji zapisz wyniki ankiety i wnioski w sekcji „Historia edycji” konspektu.

Z agentem AI: poproś np. „przygotuj moduł 02” albo „co jest do zrobienia w cyklu?”. Skill `orkiestrator-szkolen` przeprowadzi pracę przez pozostałe skille i bramki jakości.
