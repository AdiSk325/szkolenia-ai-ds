# Specyfikacja talii (talia.yaml)

```yaml
tytul: "NN. Tytuł modułu"     # tytuł pliku
modul: "NN"
wersja: vK
autor: "Imię"
slajdy:
  - typ: teza                  # jeden z typów poniżej
    sekcja: Teza               # sekcja PowerPoint (dla prowadzącego, nie na slajd)
    tytul: "Myśl slajdu w jednym zdaniu, **akcent** w gwiazdkach"
    tekst: "Opcjonalny podtytuł"
    zrodlo: "Autor, rok"       # stopka
    oznaczenie: badanie        # badanie | badanie dostawcy | raport | doniesienie | dokumentacja | własny pomiar
    notatki: "Co mówię, ile to trwa, przejście"
    appendix: false            # true: slajd idzie na koniec, za slajd „Appendix”
    ciemny: true               # opcjonalnie: wymuś jasne/ciemne tło
    nadtytul: "Treść, np. miejsce i data" # opcjonalnie; nigdy nazwa bloku ani czas (S7)
```

| Typ | Kiedy | Pola dodatkowe | Domyślnie ciemny |
| --- | --- | --- | --- |
| `okladka` | pierwszy slajd: tytuł (obietnicę i czas mówi prowadzący) | `tekst` (opcjonalnie, jedno zdanie-hak) | nie |
| `sekcja` | przejście między blokami | | tak |
| `teza` | jedno zdanie do zapamiętania | `tekst` | tak |
| `liczba` | jedna liczba z badania lub pomiaru | `liczba` (np. "19%") | nie |
| `lista` | 2–4 krótkie punkty | `punkty` (lista) | nie |
| `porownanie` | 2–3 kolumny obok siebie | `kolumny`: lista `{naglowek, punkty}` | nie |
| `cwiczenie` | instrukcja do wklejenia na czat | `punkty` (kroki), `czas` (czas pracy uczestnika, opcjonalnie) | nie |
| `zrzut` | zrzut ekranu narzędzia | `obraz` (ścieżka względna do talia.yaml) | nie |
| `cytat` | wypowiedź (np. notatka prezesa) | `autor` | nie |
| `zamkniecie` | wezwanie do działania albo klamra | `tekst` | tak |

Rozmiary (pt, slajd 16:9 13,33 × 7,5 cala): okładka 66, teza 54, sekcja 60, liczba 120 + tytuł 36, lista i ćwiczenie 44 + punkty 24, porównanie 40 + 26/20, cytat 44, stopka 12, nadtytuł 14. Kontrola wymaga co najmniej 20 pt poza stopką, nadtytułem, oznaczeniem i czasem.

Nazwy kształtów (`tytul`, `punkty`, `zrodlo`, `oznaczenie`, `nadtytul`, `czas`, `zrzut-do-wstawienia`) są stałe; na nich opiera się `sprawdz_pptx.py`. Jeśli edytujesz pptx ręcznie w PowerPoint, nie zmieniaj nazw w okienku zaznaczenia.
