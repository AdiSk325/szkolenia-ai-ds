---
name: scenarzysta-wideo
description: "Pisze scenariusze krótkich (do 5 minut) filmów objaśniających do modułów szkoleń AI w tym repo, do czytania przez prowadzącego jako lektora: sceny z narracją, opisem obrazu i czasem, plik sceny.json dla potoku renderowania, zgodność z konspektem i źródłami modułu. Użyj, gdy moduł ma dostać film pomocniczy, gdy trzeba skrócić lub poprawić scenariusz albo przeliczyć jego długość. Nie używaj do nagrywania ani montażu ani do krótkich animacji Manim pod slajdem (to rezyser-animacji)."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.1"
---

# Scenarzysta filmów pomocniczych

Film to materiał pomocniczy: uczestnik ogląda go przed szkoleniem albo wraca do niego po nim. Jedna myśl modułu w 5 minut, bez nowych treści, których nie ma w konspekcie. Lektorem jest prowadzący, który nagrywa głos sam, więc tekst ma brzmieć naturalnie w jego ustach.

Wzorzec: pilot w module 01 (`moduly/01-ai-101/video/`, z gałęzi PR #4): 12 scen, 561 słów, około 4:50 przy 115 słowach na minutę. Jego README opisuje potok renderowania (`narzedzia/film.py`) i nagrywanie lektora.

## Kroki

1. **Jedna myśl.** Weź zdanie celu i tezę modułu. Film odpowiada na jedno pytanie (np. „jak działa model i gdzie się myli”). Wypisz, czego film nie obejmuje.
2. **Szkielet scen** (8–12): pokaz (problem w pierwszych 15 sekundach), teza, 3–5 scen wyjaśnienia, granica, wezwanie do działania (zadanie kotwica), zakończenie. Każda scena ma identyfikator `NN-slug`.
3. **Narracja.** Zdania krótkie (do 15 słów), mówione, bez nawiasów i skrótów, liczby słownie tam, gdzie lektor mógłby się potknąć. Każda liczba ma źródło w `materialy/zrodla.md`; oznaczenie rodzaju źródła pada w narracji („badanie z 2023 roku pokazało…”) albo jako napis na ekranie (D1).
4. **Obraz.** Opisz kadr każdej sceny: plansze w stylu prezentacji modułu, schematy podpisane „schemat poglądowy” (D5). Bez ludzi, awatarów, logo i prawdziwych ekranów narzędzi z danymi; czat jako makieta.
5. **Pliki:**
   - `moduly/NN-*/video/scenariusz.md`: tekst do czytania, scena po scenie, z czasem i opisem obrazu;
   - `moduly/NN-*/video/zrodlo/sceny.json`: `{"tytul", "modul", "sceny": [{"id", "rozdzial", "obraz", "narracja": ["zdanie", …]}]}`; jedno źródło prawdy dla napisów i timingu.
6. **Długość:**
   ```bash
   python .agents/skills/scenarzysta-wideo/scripts/czas_scenariusza.py moduly/NN-x/video/zrodlo/sceny.json --limit 300
   ```
   Przekroczony limit: tnij sceny wyjaśnienia, nie pokaz i nie wezwanie do działania.
7. **Przegląd uczestnika:** poproś `krytyk-uczestnika` o przejście samego filmu (pakiet uczestnika zawiera scenariusz).

## Czego nie robisz

- Nie generujesz głosu „na gotowo”. Syntezator służy tylko do sprawdzenia timingu; film idzie z głosem prowadzącego.
- Nie dodajesz treści spoza konspektu ani faktów bez źródła.
