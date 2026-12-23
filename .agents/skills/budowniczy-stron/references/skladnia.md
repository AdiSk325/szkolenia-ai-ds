# Składnia strona.md

Zwykły Markdown i kilka bloków. Na początku nagłówek:

```
---
tytul: Tytuł strony
podtytul: Około 10 minut. Dla osób, które…
uklad: akta
---
```

Tytułu nie powtarzaj w treści. Podtytuł jest opcjonalny.

## Bloki

Blok otwiera linia `::: nazwa tytuł`, a zamyka `:::`. Bloki można zagnieżdżać.

| Blok | Co robi |
| --- | --- |
| `panel` | wyróżniony akapit |
| `rdzen` | najważniejsze miejsce strony. Najwyżej jedno |
| `rozwin`, `odpowiedz` | sekcja rozwijana, tytuł jest pytaniem |
| `prosba` | tekst z przyciskiem „Kopiuj” |
| `krok` | numerowany krok, trafia do spisu |
| `dopisek` | uwaga na marginesie w układzie `akta`, gdzie indziej ramka |
| `kolumny`, `karty`, `os` | części rozdzielone linią `+++` |
| `spor` | dokładnie dwie części rozdzielone `+++` |

```
::: spor Kto ma rację?
### Pierwsza strona
Tekst.
+++
### Druga strona
Tekst.
:::
```

W układzie `akta` dopisek na marginesie działa tylko poza innymi blokami.

## Przypisy

W tekście `[1]`, na końcu `## Źródła` i lista numerowana. Skrypt sam dodaje linki w obie strony. Sekcja źródeł musi być ostatnia.
