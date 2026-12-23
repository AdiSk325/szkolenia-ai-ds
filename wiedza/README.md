# Baza wiedzy

Każdy materiał zaczyna się tutaj. Najpierw sprawdzamy, co już wiemy, a dopiero potem szukamy w sieci.

| Warstwa | Gdzie | Zasada |
| --- | --- | --- |
| Surówka: pobrane PDF-y, strony, transkrypcje | pliki projektu, `szkolenia-ai/baza-wiedzy/surowka/` | Nie trafia do repo (repo jest publiczne, a to cudze teksty). Nikt jej nie edytuje |
| Karty źródeł | [zrodla/](zrodla/) | Jedno źródło, jeden plik. Tylko własne streszczenie i krótkie cytaty |
| Bank przykładów | [przyklady/](przyklady/README.md) | Historie, analogie, spory i cytaty ze źródeł przeczytanych w całości, z minutą albo stroną |
| Strony tematów | [tematy/](tematy/) | Synteza: co wiemy, gdzie źródła się nie zgadzają, czego nie wiemy |
| Indeks | [indeks.csv](indeks.csv) | Generowany z nagłówków kart. Nie poprawiamy go ręcznie |

## Jak dodać źródło

1. Otwórz źródło. Karty nie piszemy z wyników wyszukiwania ani z pamięci modelu.
2. Pobierz surówkę, jeśli się da, i wpisz jej ścieżkę. Jeśli się nie da, napisz w polu `dostep`, co naprawdę zostało przeczytane.
3. Skopiuj [szablon karty](../szablony/karta-wiedzy.md) do `zrodla/<autor>-<rok>-<hasło>.md`.
4. Dopisz źródło do strony tematu i uruchom `python wiedza/skrypty/indeks.py`.

Rodzaje źródeł i ich znaczenie: [docs/zrodla-i-oznaczenia.md](../docs/zrodla-i-oznaczenia.md). Siła dowodu mówi, jak mocno źródło wspiera tezy **na swojej karcie**: mocna, średnia albo słaba.

Termin ponownego sprawdzenia: dokumentacja po 30 dniach, praktycy, benchmarki i doniesienia po 90, badania po roku. Publikacja, która się już nie zmienia, może mieć rok niezależnie od rodzaju. Lista po terminie: `python wiedza/skrypty/indeks.py --do-sprawdzenia`.

## Kiedy wiedzy wystarczy

- kluczowa teza ma dwa niezależne źródła albo dopisek „jedno źródło”;
- każde cytowane źródło zostało otwarte;
- jest przynajmniej jeden głos krytyczny;
- lista luk jest spisana;
- co najmniej jedno źródło kluczowe dla tezy przeczytano w całości, a z niego powstały wpisy w banku przykładów.

Jak to zrobić krok po kroku: skill [bibliotekarz](../.agents/skills/bibliotekarz/SKILL.md).
