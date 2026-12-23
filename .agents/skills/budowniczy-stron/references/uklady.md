# Sześć układów

Zbuduj galerię i obejrzyj, zanim wybierzesz:

```bash
cd .agents/skills/budowniczy-stron
for f in assets/przyklady/*.md; do python scripts/buduj.py "$f" -o "/tmp/galeria/$(basename "$f" .md).html"; done
```

| Układ | Niesie go | Pasuje do | Nie bierz, gdy | W Confluence |
| --- | --- | --- | --- | --- |
| **artykul** | jeden mocny blok w środku | samouczek, rozbiórka, porównanie trzech rzeczy | poprzedni materiał też go miał. Tak wyglądają 001–006 | zwykła strona, panel, spis treści |
| **kroki** | wielki numer i lista kroków z boku | manual, etapy, tydzień prób | kolejność nie ma znaczenia | nagłówki z numerem, pole zadań |
| **akta** | szeryfowy tekst, dopiski na marginesie, oś zdarzeń | studium, śledztwo, wspólne czytanie | czytelnik szuka szybkiej instrukcji | układ dwóch kolumn: szeroka i wąska |
| **dwuglos** | dwa stanowiska obok siebie | spór, przed i po, porównanie dwóch rzeczy | stron jest więcej niż dwie | układ dwóch równych kolumn z kolorowymi panelami |
| **karty** | siatka krótkich sytuacji z odpowiedzią | test decyzji, mapa pojęć | karty trzeba czytać po kolei | sekcja z trzema kolumnami i rozwijane bloki |
| **kartka** | jedno zdanie na pierwszym ekranie | odpowiedź na wracające pytanie, druk na A4 | potrzebne jest ćwiczenie dłuższe niż minuta | jeden panel na górze krótkiej strony |

## Nowy układ

Dodaj go, gdy trener wybierze formę, której żaden z sześciu nie udźwignie. Potrzebne są: plik CSS w `assets/uklady/`, przykład w `assets/przyklady/`, wiersz w tabeli wyżej i wartość osi `uklad` w [osiach](../../dobor-formy/references/osie.md). Zmiana samego koloru to nie nowy układ.
