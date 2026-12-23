# Szkolenia AI: cykl dla zespołu i współpracowników

Repozytorium trenera. Zawiera plan cyklu 13 komplementarnych szkoleń o AI, od 30-minutowego kick-offu dla wszystkich i pierwszego kontaktu z chatbotem do budowy agentów i pracy z AI w Databricks, oraz konspekty, ćwiczenia i miejsca na slajdy dla każdego modułu.

**Stan:** szkielet (grudzień 2026). Każdy moduł ma konspekt w wersji roboczej do dopracowania. Gotowe w pełni jest szkolenie 00 „Dlaczego (nie) AI?”: 30-minutowy kick-off dla wszystkich (prezentacja v5, notatki i materiały w `moduly/00-dlaczego-nie-ai/`). Każde szkolenie kończy się sekcją „Dalej na własną rękę” z [biblioteki materiałów otwartych](docs/materialy-otwarte.md).

> **Zastrzeżenie.** To prywatne repozytorium autora. Styl wizualny (kolory, krój Inter, układy) jawnie opiera się na publicznej identyfikacji wizualnej Erste Group ([komunikat prasowy, 27.12.2022](https://www.erstegroup.com/en/news-media/press-releases/2022/12/27/new-brand-identity-erste-group)). Treści, układy i pomysły na szkolenia są prywatną pracą autora. To nie są oficjalne materiały Erste Group ani żadnej spółki z grupy i nie wyrażają ich stanowiska. Nie używamy logo ani innych znaków firmowych.

## Nowy kierunek (grudzień 2026)

Nowe materiały powstają od pytania: wiedza, forma, scenariusz, a na końcu materiał. Zacznij od [bazy wiedzy](wiedza/README.md) i [listy materiałów](materialy/README.md). Moduły poniżej zostają jako mapa tematów.

## Od czego zacząć

| Plik | Po co |
| --- | --- |
| [one-pagery/](one-pagery/) | Jednostronicowe opisy ścieżek i szkoleń dla uczestników i liderów, z wersją PDF do druku |
| [docs/mapa-programu.md](docs/mapa-programu.md) | Poziomy, ścieżki, wymagania wstępne, jak moduły się uzupełniają, proponowana kolejność |
| [docs/zasady-projektowania.md](docs/zasady-projektowania.md) | Reguły, według których budujemy każde szkolenie (wnioski z przeglądu krytycznego szkolenia 00) |
| [docs/pomiar-skutecznosci.md](docs/pomiar-skutecznosci.md) | Jak mierzymy, czy szkolenie zmieniło sposób pracy |
| [docs/zrodla-i-oznaczenia.md](docs/zrodla-i-oznaczenia.md) | Jak oznaczamy źródła: badanie, raport, doniesienie, dokumentacja, własny pomiar |
| [docs/materialy-otwarte.md](docs/materialy-otwarte.md) | Biblioteka „wędki”: bezpłatne kursy, materiały dostawców, podcasty, wywiady i debaty po polsku i po angielsku, sprawdzone z datą |
| [docs/slownik.md](docs/slownik.md) | Żywy słownik pojęć: modele, dostawcy, sposoby dostępu, agenci, infrastruktura, bezpieczeństwo; z oznaczeniami źródeł |
| [docs/pytania-otwarte.md](docs/pytania-otwarte.md) | Decyzje do podjęcia przed startem cyklu (licencje, narzędzia, dane, grupy) |
| [szablony/](szablony/) | Szablony konspektu, ćwiczenia, planu slajdów, ankiety i karty źródeł |
| [docs/kryteria-jakosci.md](docs/kryteria-jakosci.md) | Kryteria jakości z identyfikatorami; według nich piszą i oceniają ludzie i skille |
| [.agents/skills/](.agents/skills/) | Skille agentów AI (orkiestrator, research, redaktor, ćwiczenia, pptx, audyt, krytycy UX, słownik, wideo); instrukcje dla agentów w [AGENTS.md](AGENTS.md) |

## Moduły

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

## Struktura modułu

```
moduly/NN-nazwa/
├── README.md          konspekt trenera: cele, agenda z czasami, ćwiczenia, kąt lidera, pomiar, pytania otwarte
├── slajdy/README.md   plan kadrów (jedna myśl na slajd), tu trafiają pliki prezentacji
├── cwiczenia/         jedno ćwiczenie = jeden plik (instrukcja dla uczestnika + przebieg dla trenera)
└── materialy/         źródła z oznaczeniami, handouty, dane ćwiczeniowe, nagrania demo
```

## Jak pracujemy nad modułem

1. Skopiuj brakujące pliki z [szablony/](szablony/).
2. Zacznij od zdania „Po tym szkoleniu uczestnik…” i tezy, którą da się obalić. Dopiero potem slajdy.
3. Przed pierwszą edycją przejdź checklistę z [docs/zasady-projektowania.md](docs/zasady-projektowania.md).
4. Po każdej edycji zapisz wyniki ankiety i wnioski w sekcji „Historia edycji” konspektu.

Z agentem AI (Claude Code, Codex, Gemini CLI, Antigravity): poproś np. „przygotuj moduł 02” albo „co jest do zrobienia w cyklu?”. Skill `orkiestrator-szkolen` przeprowadzi pracę przez pozostałe skille i bramki jakości; architektura w [.agents/skills/README.md](.agents/skills/README.md).
