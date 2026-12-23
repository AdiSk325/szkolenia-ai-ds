# Sprawdzenie strony 006: dwa przejścia drogi i krytyka

Data: 23 grudnia 2026. Oceniali agenci w czystym kontekście, bez znajomości naszych uzasadnień. Każdy grał naraz czytelnika i agenta, więc to nie zastępuje próby w VS Code.

| Kto | Co zrobił | Wynik |
| --- | --- | --- |
| Pierwsze przejście | Kroki 0–7 z pobranej paczki | Da się dojść do końca. Skrypty mogły się wywrócić na Windows bez polskiej strony kodowej, brakowało zapisów w git |
| Krytyk treści i czytelnik | Liczby, źródła, linki, język | Brak uwag blokujących, 6 ważnych |
| Drugie przejście, po poprawkach | Kroki 0–7 jeszcze raz | Brak uwag blokujących, 4 ważne, poprawione po próbie |

## Co poprawiliśmy

- **Skrypty** nie kończą się błędem, gdy system nie zna polskich znaków. Sprawdzone przez wymuszenie kodowania cp1252 na Linuksie, nie na prawdziwym Windows.
- **Prośba w kroku 5** mówi teraz, gdzie zapisać wyniki, raport i decyzje oraz że oceniamy prostą regułę i model.
- **Zapis w git** jest na końcu kroków 4–7.
- **Krok 7** pokazuje cały zapis decyzji, razem z `historia.csv`, i każe ponownie sprawdzić oba pliki.
- **Wniosek o wyniku:** usunęliśmy argument „to tylko przypadek”, bo różnicy 6 punktów nie tłumaczył. Teraz piszemy, dlaczego nie przypisujemy jej skillowi.
- **Prosta reguła** jest opisana dokładnie. Dla 2008 roku odtworzyliśmy 7,8%.
- **Foldery skilli** zależą od agenta: Copilot, Claude i Codex mają różne.
- **Krok 8** podaje nazwy przycisków z dokumentacji Databricks.

## Czego nie sprawdziliśmy

- Copilota w VS Code, w tym listy po wpisaniu `/`, i Windows z PowerShell.
- Databricks. Krok 8 pochodzi z dokumentacji.
- Dokładnej długości dwóch filmów (Databricks, Sieradziński) i ich pełnej treści.
- Czy całość mieści się w 2 godzinach.
- Ostatnich poprawek po drugim przejściu nie przeszedł już nikt od początku do końca. Sprawdziliśmy skrypty, wygląd i linki wewnętrzne.
