---
id: "vscode-agent-skills"
tytul: "Use Agent Skills in VS Code"
autor: "Microsoft (Visual Studio Code Docs)"
data: "bez daty"
link: "https://code.visualstudio.com/docs/agent-customization/agent-skills"
rodzaj: "dokumentacja"
sila: "mocna"
tematy: "skille"
jezyk: "EN"
dostep: "odczyt strony (streszczenie narzędzia, nie pełny tekst)"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-01-22"
surowka: ""
---

# Use Agent Skills in VS Code

## Co mówi

- Skill uruchomisz ręcznie (ukośnik i nazwa w czacie) albo Copilot wczyta go sam, gdy prośba pasuje do opisu.
- Instrukcje projektu to stałe zasady i sam tekst. Skill to konkretna czynność z tekstem, skryptami i przykładami, wczytywana na żądanie.
- Skille projektu dla Copilota leżą w `.github/skills/`, osobiste w `~/.copilot/skills/` ([opis folderów](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)). [GitHub](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/about-agent-skills) podaje też `.claude/skills` i `.agents/skills`.
- Nowy skill zakłada się tak: paleta poleceń, `Chat: Open Customizations`, potem Skills i New Skill, dla projektu albo dla siebie. Można też założyć folder ręcznie lub poprosić o to agenta.
- Sprawdzenie: nowa rozmowa, skill widać po wpisaniu `/`, uruchamiamy go na małym zadaniu i oglądamy użyte narzędzia. Samodzielny wybór skilla sprawdza się osobną prośbą.
- `name` musi być taka sama jak nazwa folderu. `disable-model-invocation: true` sprawia, że skill działa tylko na polecenie.
- Tryb „Local” jest wycofywany i zniknie w lutym 2027, a od wybranego trybu zależy folder skilli. Zrzuty ekranu szybko się zestarzeją.
- Działają także w Copilot CLI, agencie w chmurze, Visual Studio i JetBrains (według GitHub).

## Czego nie mówi

- Nie mówi, co administrator włączył w konkretnej firmie.
