---
name: skladacz-talii
description: "Składa talię HTML szkolenia AI w tym repo (wersję główną prezentacji) z planu slajdów i wzorców kadrów, synchronizuje ją z artefaktem Slides w Claude, eksportuje HTML, notatki prowadzącego i PDF, a potem renderuje każdy slajd, robi kontaktówkę i mierzy obraz: słowa, wielkość tekstu, przepełnienia, nachodzące teksty i różnorodność układów (A5). Oddaje kontaktówkę trenerowi do akceptacji całej talii. Użyj, gdy trzeba zbudować, przebudować, wyeksportować albo sprawdzić na obrazie talię HTML modułu. Nie używaj do pisania treści slajdów (redaktor-tresci), do pliku pptx (tworca-pptx) ani do oceny kompozycji (krytyk-wizualny)."
license: Proprietary
compatibility: "Python 3.9+ z Pillow, Node z Playwright (Chromium)"
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.0"
---

# Składacz talii

Talia HTML to wersja główna prezentacji: trener prowadzi z artefaktu Slides w Claude, a repo trzyma jej źródło i eksporty. Ten skill jest jej właścicielem. Składasz kadry z gotowych [wzorców](../../../szablony/styl/kadry/README.md), zamiast projektować każdy od zera, i **zanim ktokolwiek oceni talię, oglądasz ją jako obraz**: wszystkie slajdy obok siebie na kontaktówce.

Pliki wersji: `moduly/NN-*/slajdy/vK/`:

```
zrodlo/deck.json        kolejność, sekcje (appendix: opis zaczyna się od „Appendix”), fonty
zrodlo/deck.css         kopia szablony/styl/kadry/deck.css (+ reguły modułu na końcu)
zrodlo/slides/<id>.html jeden <section id data-kadr> na slajd, notatki w <aside>
zrodlo/zasoby.json      /_blob/<id> z artefaktu → obrazy/plik.jpg (zdjęcia z licencją, D7)
zrodlo/obrazy/          zdjęcia i plakaty animacji (bez MP4: te są w plikach projektu)
prezentacja-vK.html, prezentacja-vK.pdf, notatki-prowadzacego-vK.md
kontrola/               zrzuty slajdów, kontaktowka.jpg, uklady.json, kontrola-obrazu.md
```

## Krok 1. Plan i kadry

1. Wejście: plan slajdów (`slajdy/README.md`) z typem kadru przy każdym slajdzie głównym i szkielet fabuły tej wersji (`architekt-opowiesci`) zaakceptowany przez trenera, po bramce `krytyk-narracji`. Bez typu kadru albo bez zaakceptowanego szkieletu nie zaczynaj. Każda sekcja dostaje `data-akt` (wstęp, budowanie, kulminacja, zakończenie): kontaktówka pokazuje akt pod miniaturą.
2. Każdy slajd zaczynasz od wzorca jego typu (`szablony/styl/kadry/slides/`). Wzorzec ustala układ, ty wstawiasz treść. Akcent cyklu (narożniki ramy, siatka, kursywa, kartka) stosujesz według [identyfikacji wizualnej](../identyfikacja-wizualna/SKILL.md): najwyżej jedna rama i jedna kursywa na kadr, jedna kartka na akt.
3. Treść slajdu bierzesz z planu słowo w słowo. Czego nie ma w planie, nie dopisujesz; za długi tekst wraca do redaktora (S8), nie zmniejszasz fontu.
4. Zdjęcia tylko wybrane przez trenera z kontaktówki `dobor-grafik`, z autorem w rogu (`.autor-foto`) i na slajdzie „Autorzy grafik”. Każda talia ma w appendixie zastrzeżenie o stylu z [README](../../../README.md).

## Krok 2. Artefakt i synchronizacja

- Nowa wersja to nowy artefakt Slides (stara zostaje do porównania). Typ Slides wymaga `deck.json` z `"v":5`, `lists`, `format` i `deck.css`; obrazy wgrywasz jako zasoby i wpisujesz `/_blob/<id>` do slajdu i do `zasoby.json`.
- Trener poprawia talię w artefakcie komentarzami i ręcznie. **Zanim zmienisz cokolwiek, pobierz aktualne pliki** (`list_files`, `read_file` z `paths`) do katalogu, który odwzorowuje ścieżki artefaktu (`project/deck.json`, `project/slides/<id>.html`), i uruchom:
  ```bash
  python .agents/skills/skladacz-talii/scripts/porownaj_z_artefaktem.py /tmp/artefakt moduly/NN-x/slajdy/vK/zrodlo --zapisz
  ```
  Różnica to ręczna zmiana trenera: `--zapisz` przenosi ją do `zrodlo/` i dopisuje wpis do `kontrola/synchronizacja.md`. Nowa wersja talii zaczyna się od tej synchronizacji na poprzedniej (w v9 ręczne poprawki trenera w dwóch slajdach nie trafiły do repo). Audyt zgłasza talię bez `synchronizacja.md`.
- Wideo: MP4 nie ma w repo. Nowy artefakt wymaga ponownego wgrania klipów z plików projektu; w `zasoby.json` wpisz je jako `"<blob>": "pliki-projektu:szkolenia-ai/<moduł>/<plik>.mp4"`, żeby następna wersja wiedziała, skąd je wziąć.

## Krok 3. Eksport i kontrola obrazu

```bash
S=.agents/skills/skladacz-talii/scripts
python $S/skladaj.py moduly/NN-x/slajdy/vK/zrodlo vK moduly/NN-x/slajdy/vK          # HTML + notatki
node   $S/pdf.js moduly/NN-x/slajdy/vK/prezentacja-vK.html moduly/NN-x/slajdy/vK/prezentacja-vK.pdf
python $S/kontaktowka.py moduly/NN-x/slajdy/vK/prezentacja-vK.html moduly/NN-x/slajdy/vK/kontrola --zrodlo moduly/NN-x/slajdy/vK/zrodlo
```

`kontaktowka.py` renderuje każdy slajd z odsłonami widocznymi, składa `kontaktowka.jpg` i pisze `kontrola-obrazu.md` z ID kryteriów: S2 (tekst główny < 40 px, coś poza slajdem), S8 (słowa), W2 (nachodzące teksty), A5 (układy zmierzone na obrazie: odcisk siatki 8×6 z tekstem dużym, tekstem i obrazem; dwa kolejne slajdy główne nie mogą mieć tego samego układu, w każdych czterech kolejnych co najmniej trzy różne; prawie identyczny obraz dwóch slajdów głównych także niesąsiednich, np. plakaty animacji). `audyt.py` czyta `uklady.json` dla A5.

**Sam obejrzyj kontaktówkę**, zanim oddasz talię dalej: pusta dolna połowa, tekst na ruchliwej części zdjęcia, ta sama kompozycja trzy razy z rzędu, za mały tekst. Blokujące z `kontrola-obrazu.md` poprawiasz przed bramkami.

## Krok 4. Bramka i akceptacja

1. Bramka obrazu: `krytyk-wizualny` w czystym kontekście dostaje tylko `kontrola/`, plansze kadrów animacji i teczkę wzorców. Poprawiasz według raportu, powtarzasz kontrolę.
2. Bramka opowieści na gotowej talii: `krytyk-narracji` w trybie „talia” (czysty kontekst). Talia, która ładnie wygląda, ale nie niesie zdania głównego, nie idzie do trenera.
3. Trener akceptuje **kontaktówkę całej talii**, nie pojedyncze slajdy. Dopiero potem PR. MP4 i duże pliki zostają poza repo (`.gitignore`).

## Czego nie robisz

- Nie zmieniasz treści ani kolejności opowieści bez planu; nie dodajesz slajdów „dla porządku”.
- Nie przyciemniasz całego zdjęcia na granat (zdjęcie ma żyć po jednej stronie, tekst na gradiencie) i nie mieszasz rysunku 3D, zdjęć i kart w jednym kadrze.
- Nie nadpisujesz ręcznych zmian trenera w artefakcie; nie scalasz PR bez jego zgody.
