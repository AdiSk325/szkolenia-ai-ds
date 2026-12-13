@AGENTS.md

## Claude Code

- Skille projektu są w `.claude/skills/` (dowiązanie do `.agents/skills/`). Wywołanie wprost: `/orkiestrator-szkolen`, `/audytor-materialow` itd.
- Oceniające skille (audytor, krytycy) uruchamiaj narzędziem Agent jako subagenta z czystym kontekstem. W poleceniu podaj tylko numer modułu i nazwę skilla, bez uzasadnienia własnych zmian.
- Kroki niezależne potoku (np. krytyk uczestnika i krytyk trenera) możesz uruchomić równolegle jako dwóch subagentów.
