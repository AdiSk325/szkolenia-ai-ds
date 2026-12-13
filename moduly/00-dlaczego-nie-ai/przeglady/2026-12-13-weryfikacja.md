# Weryfikacja faktów i źródeł: 00. Dlaczego (nie) AI? (2026-12-13)

Skill `research-zrodel`, tryb „weryfikuj”, przed rewizją v4. Punkt wyjścia: [weryfikacja z 12.12.2026](../materialy/claude-docs/weryfikacja-zrodel.md) (8 twierdzeń, wszystkie się trzymają). Dziś sprawdzone ponownie fakty o narzędziu i prawie (D3) oraz status Riemanna, a także źródło do problemów Erdősa, którego wcześniej brakowało.

## Wyniki

| Twierdzenie | Wynik | Co teraz | Źródło (otwarte 13.12.2026) |
| --- | --- | --- | --- |
| Copilot Chat bez licencji M365 Copilot nie ma Copilota w Word, Excel, PowerPoint (od 15.04.2026) | potwierdzone | Dotyczy też OneNote. W interfejsie: „Copilot Chat (Basic)” | [Microsoft Learn, Copilot Chat overview, akt. 10.12.2026](https://learn.microsoft.com/en-us/copilot/overview); [Purdue IT, 3.04.2026](https://it.purdue.edu/newsroom/articles/260403-microsoft-removes-in-app-copilot-chat-features-for-non-licensesd-users.php) |
| Gdzie Copilot Chat bez licencji jest dostępny | zmienione względem v3 | copilot.cloud.microsoft, aplikacja Microsoft 365 Copilot, Edge, **Outlook i Teams** (z treścią, którą masz otwartą) | Microsoft Learn (j.w.) |
| v3: „nie ma dostępu do maili, spotkań i plików firmowych” | **zmienione** | W Outlooku działają funkcje skrzynki i kalendarza także bez licencji (Microsoft: „inbox and calendar functionalities will continue to work”). Bez licencji nie korzysta z danych firmy przez Microsoft Graph: pliki i treści trzeba wkleić, wgrać albo mieć otwarte | Microsoft Learn (j.w.); [gHacks, 18.03.2026](https://www.ghacks.net/2026/03/18/microsoft-removes-copilot-chat-from-office-apps-for-unlicensed-users-on-april-15/) (cytuje komunikat MC1253858) |
| AI Act art. 4: obowiązek „zapewnienia” kompetencji | **zmienione** | Od 27.07.2026 (rozporządzenie (UE) 2026/1744, Dz.U. UE 24.07.2026) firmy mają „podejmować środki, aby wspierać rozwój” wystarczających kompetencji w zakresie AI; nie muszą gwarantować poziomu każdej osoby. Obowiązek nadal istnieje | [White & Case](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act); [KI-Campus, 28.07.2026](https://ki-campus.org/en/blog/eu-ai-act-ai-omnibus-recalibrates-article-4-ai-literacy-remains-mandatory) |
| Riemann: sprawdzony formalnie, zrozumienie i recenzja otwarte | potwierdzone | Bez zmian statusu po 29.11.2026: krótsze wersje (300 tys. i 76 tys. linii, 25–26.11), niezależne kontrole (Rubinstein, Zhang). Brak recenzji w czasopiśmie, brak nagrody Clay | [Wikipedia, stan na 7.12.2026](https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis); [Clay, 4.12.2026](https://www.claymath.org/news/millennium-prize-problems-update/) |
| Erdős: ok. 100 problemów rozwiązanych z pomocą AI, głównie przez odnalezienie istniejących rozwiązań | potwierdzone (nowe źródło) | Scientific American: „The bulk of this assistance has been a kind of souped-up literature search”. Badanie Google: z 13 rozwiązanych problemów 8 miało rozwiązanie w literaturze | [Scientific American, 2026](https://www.scientificamerican.com/article/ai-uncovers-solutions-to-erdos-problems-moving-closer-to-transforming-math/) [doniesienie]; [Feng i in., arXiv 2601.22401](https://arxiv.org/abs/2601.22401v3) [badanie dostawcy] |
| BCG, METR, Shopify, Duolingo | potwierdzone 12.12.2026 | Bez zmian; w v4 Shopify i Duolingo przechodzą do appendixu (główny wątek w module 05) | [weryfikacja 12.12](../materialy/claude-docs/weryfikacja-zrodel.md) |

## Zadania dla redakcji (kryteria D3, D1)

| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |
| D3 | blokujące | v3, slajd `drabina`, notatka | „nie ma dostępu do maili, spotkań” jest nieprawdą dla Outlooka | Slajd „Co ma Twój Copilot Chat”: Outlook i Teams z otwartą treścią, w Outlooku skrzynka i kalendarz; brak Word, Excel, PowerPoint, OneNote; brak danych firmy przez Graph |
| D3 | ważne | `docs/slownik.md`, AI Act | „zobowiązuje firmy do zapewnienia” | „wspierać rozwój kompetencji (od 27.07.2026, rozporządzenie 2026/1744)” |
| D2 | ważne | `materialy/zrodla.md` | brak źródeł dla osi czasu (ETP, Erdős, Riemann) i faktów o narzędziu | Dopisać wiersze z datą 2026-12-13 |
| D1 | drobne | v3, `os` | Erdős oznaczony „doniesienie” bez źródła | Źródło: Scientific American; zostaje „doniesienie” |

## Nie da się sprawdzić

- Jak zachowuje się pamięć Copilot Chat przy wywołaniu #hashtagiem (test 10 prób czeka na Adriana). W v4 slajd z #hashtagiem jest w appendixie, więc wynik nie blokuje głównej godziny.
