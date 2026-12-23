# Krytyka scenariusza 006 (23.12.2026)

Dwóch krytyków w czystym kontekście, jedna runda. Poprawionej wersji nie oceniali ponownie.

| Krytyk | Werdykt |
| --- | --- |
| Merytoryczny (przeliczył dane i uruchomił skrypty) | Do poprawy, 2 uwagi blokujące. Liczby z danych się zgadzają |
| Czytelnik (analityk, pierwszy skill) | 7/10, 1 uwaga blokująca. Czas 90–115 minut bez Databricks |

| Uwaga | Co zrobiliśmy |
| --- | --- |
| Blokująca: alarm „podejrzanie dobry wynik” nie mógł zadziałać przy średniej 39% | Drugi próg (AUC). W skrypcie zapisane, że łapie tylko grube błędy. Na danych z 2009 roku z `duration` nadal może nie zadziałać (AUC 0,73), dlatego kolumnę usuwa skrypt |
| Blokująca: plik zawiera rozmowy już odbyte, a zadanie sugeruje listę osób | Zdanie w panelu „Zadanie”, w SKILL.md i w szablonie raportu |
| Blokująca: nie wiadomo, jak zapisać nowy znak braku | Przykład `-1\|999` w manualu i SKILL.md, czytelny błąd w skrypcie |
| Miesiąc zostawiony, a wskaźniki odrzucone z tego samego powodu | Miesiąc i dzień też poza rankingiem. Wyszło, że notebook z 2008 roku zyskiwał głównie na miesiącu |
| Skrypt nie sprawdzał wartości ani zmiany odsetka zgód | Pole `dozwolone` i plik `historia.csv`. Brak kolumny pozostaje informacją |
| Ścieżki w SKILL.md nie działały z głównego folderu | Pełne ścieżki |
| Skill niesprawdzony przed nowymi danymi | Próba na starym pliku po kroku 6 |
| Git pojawiał się dopiero w kroku 7 | `git init` w przygotowaniach |
| Słabe przejście do własnej analizy | Polecenie wydzielające jeden skrypt i kolejność |
| Za mocne wnioski z prób | Niepewność, prosta reguła jako punkt odniesienia, informacja o Claude Code we wstępie |

**Zostaje do sprawdzenia:** przejście w VS Code z Copilotem i w Databricks oraz filmy polecane na końcu.
