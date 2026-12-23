# Temat: co Databricks mówi o skillach

Stan na 23 grudnia 2026. Uzupełnia [stronę o skillach](skille.md) i zasila manual [budowy skilla do data science](../../materialy/006-zbuduj-skill-do-analizy/karta.md).

## W trzech zdaniach

Databricks używa tego samego otwartego formatu co VS Code, więc jeden folder skilla może służyć w obu miejscach. Zaleca wskazówki w tekście, a powtarzalne czynności w skryptach. Najcenniejsza rada z ich własnych prób: skill ma kazać agentowi **zapytać, zanim coś założy**.

## Dwie rzeczy o podobnej nazwie

| | Skille w Genie Code | Gotowe skille Databricks dla agentów |
| --- | --- | --- |
| Gdzie działają | W Databricks, w notebooku i edytorze SQL | Poza platformą: Claude Code, Copilot, Cursor i inne |
| Kto pisze | Ty albo Twój zespół | Databricks |
| Czego uczą | Jak **u Was** robi się dane zadanie | Jak obsługiwać Databricks |
| Karta | [databricks-skille-genie-code](../zrodla/databricks-skille-genie-code.md) | [databricks-skille-dla-agentow](../zrodla/databricks-skille-dla-agentow.md) |

Przy naszym manualu chodzi o pierwsze. Drugie mogą się przydać obok, gdy agent w VS Code ma uruchamiać coś w Databricks.

## Gdzie co leży

| | VS Code z Copilotem | Databricks (Genie Code) |
| --- | --- | --- |
| Stałe zasady | `AGENTS.md`, instrukcje projektu | `AGENTS.md` lub `CLAUDE.md` nad notebookiem, `.assistant_instructions.md` ([databricks-instrukcje-genie-code](../zrodla/databricks-instrukcje-genie-code.md)) |
| Skill zespołu | `.github/skills/` | `/Workspace/.assistant/skills/` (zakłada administrator) |
| Skill osobisty | `~/.copilot/skills/` | `/Users/{username}/.assistant/skills/` |
| Wywołanie z nazwy | `/nazwa` | `@nazwa` |
| Zmiana skilla | Sprawdzamy w nowej rozmowie | Działa dopiero w nowej rozmowie |

**Wniosek dla nas (jeszcze niesprawdzony na żywo):** trzymamy skill w repozytorium, w VS Code czyta go Copilot, a w Databricks ten sam folder z Git wskazujemy w ustawieniach. Skrypty muszą wtedy działać w obu środowiskach: ścieżki do danych i biblioteki będą się różnić.

## Co działa według Databricks

| Teza | Źródło | Pewność |
| --- | --- | --- |
| Skill pomaga tam, gdzie pasuje: 71,9 → 76,9 na 100. Poza tym prawie nic nie zmienia | [phillips-2026-skille-medyczne](../zrodla/phillips-2026-skille-medyczne.md) | Średnia: 5 zadań, producent o swoim produkcie |
| Agent po cichu wybiera progi i metody, więc trzeba kazać mu pytać | jak wyżej | Średnia, ale zgodna z naszym wątkiem o zmianie roli |
| Jedna linia w stałej instrukcji pomaga agentowi sięgnąć po skill | jak wyżej; podobny problem opisał [Vercel](../zrodla/gao-2026-vercel-agents-md.md) | Średnia |
| Skill trzeba testować na kilku przypadkach i sprawdzać też, czy agent go użył | [polyzotis-2026-costar](../zrodla/polyzotis-2026-costar.md), [mlflow-2026-testowanie-skilli](../zrodla/mlflow-2026-testowanie-skilli.md), [blandon-2026-ocena-skilli-mlflow](../zrodla/blandon-2026-ocena-skilli-mlflow.md) | Dość wysoka jako praktyka, wszystkie źródła z jednego środowiska |
| AI jako sędzia notebooków ML jest zbyt łagodne, dopóki nie pokaże mu się ocen ekspertów | [nosov-2026-ocena-notebookow-ml](../zrodla/nosov-2026-ocena-notebookow-ml.md) | Średnia: 50 notebooków |

## O czym pamiętać w firmie

- Do modelu trafiają też próbki danych i wyniki komórek, a zgodę na działania domyślnie wydaje klasyfikator AI, nie człowiek ([databricks-tryb-agenta](../zrodla/databricks-tryb-agenta.md)).
- Genie Code jest od lipca 2026 rozliczany za użycie, z darmowym limitem.
- Dostępność zależy od regionu i ustawień administratora.

## Czego nie wiemy

- Źródła pochodzą prawie wyłącznie od Databricks. Niezależnego pomiaru ich skilli nie znaleźliśmy, a jedyny otwarty wpis praktyka to [pochwała bez danych](https://emilingemarkarlsson.com/blog/cursor-databricks-agent-skills-worth-installing/).
- Nie otworzyliśmy [artykułu o pisaniu skilli na Databricks](https://medium.com/@philipp.tiefenbacher_42173/from-prompts-to-primitives-writing-good-skills-on-databricks-913a80d03b7e) (strona odmówiła) ani repozytorium [genie-code-skills-demo](https://github.com/databricks-solutions/genie-code-skills-demo). Warto do nich zajrzeć.
- Strony czytaliśmy przez narzędzie, które je streszcza. Przed cytowaniem liczb w materiale otwieramy je jeszcze raz.
