# Ściąga: od instrukcji do skilla i agenta

## Drabina autonomii

| Szczebel | Co robi | Kiedy wystarczy |
| --- | --- | --- |
| Prompt | Jedno polecenie | Zadanie jednorazowe |
| Instrukcja stała | Polecenie dołączane zawsze | Ten sam format co tydzień |
| Skill | Procedura z krokami, przykładami, kryteriami | Robisz to trzeci raz i chcesz, żeby inni też mogli |
| Agent | Sam planuje kroki i używa narzędzi | Zadanie wieloetapowe z dostępem do plików lub systemów |
| Automatyzacja | Uruchamia się sama (np. Copilot Studio, n8n) | Proces stały, dobrze przetestowany |

## Karta skilla

Nazwa · Kiedy użyć · Wejście · Kroki · Wyjście · Kryteria · 5 przypadków testowych (1 brzegowy) · Co zatwierdza człowiek

## Zasady bezpieczeństwa agenta

- Najmniej uprawnień, ile potrzeba do zadania.
- Wysyłka na zewnątrz, zmiana danych i decyzje o ludziach zawsze po zatwierdzeniu człowieka.
- Treść z zewnątrz (maile, strony) może zawierać ukryte polecenia. Agent z takim wejściem nie powinien mieć szerokich uprawnień.
- Test na 5 przypadkach przed udostępnieniem zespołowi.
