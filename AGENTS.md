# AGENTS.md

Instrukcje dla agentów AI pracujących w tym repo (Claude Code, Codex, Gemini CLI, Antigravity, Copilot). Jedno źródło prawdy: `CLAUDE.md` tylko importuje ten plik, a Gemini CLI czyta go przez `.gemini/settings.json`.

## Projekt

Repozytorium trenera, po polsku. Adrian zadaje pytanie albo stawia problem, a agent szuka wiedzy, dobiera formę i buduje materiał, który najlepiej na nie odpowiada. Cel: poszerzać wiedzę o AI i jej używanie. Odbiorcy: Adrian, znajomi i ludzie w firmie. Lista materiałów: [materialy/README.md](materialy/README.md). Źródłem prawdy są pliki w repo; eksporty (PDF, pptx) robimy z nich.

Repo jest publiczne. Nie trafiają do niego cudze teksty, dane firmowe ani wersje firmowe materiałów.

## Od pytania do materiału

Od 23 grudnia 2026 nowa praca zaczyna się od pytania, a nie od modułu ani prezentacji:

Całość prowadzi `orkiestrator-szkolen` (potok G), a kroki mają własne skille.

1. **Wiedza** (`bibliotekarz`): najpierw [wiedza/](wiedza/README.md), potem sieć. Każde źródło dostaje kartę, a temat stronę syntezy. Najciekawsze rozmowy czytamy w transkrypcji, w całości. Badania w PDF, 1–3 na temat, dopiero za zgodą trenera. Historie i analogie trafiają do [banku przykładów](wiedza/przyklady/README.md). Cudzych tekstów nie wkładamy do repo, bo jest publiczne.
2. **Forma** (`dobor-formy`): trzy różne propozycje, sprawdzone z [rejestrem](materialy/rejestr.csv), żeby nowy materiał nie był kopią poprzednich. Decyduje trener. Wybór i odrzucone pomysły zapisuje karta w [materialy/](materialy/README.md).
3. **Scenariusz:** pełna treść, krytyka w czystym kontekście (`krytyk-merytoryczny`, `krytyk-uczestnika`), poprawki. Akceptuje trener.
4. **Materiał** (`budowniczy-stron`): dopiero z zaakceptowanego scenariusza. Domyślnie prosta strona HTML z elementów, które mają odpowiednik w Confluence. Prezentacja PPTX tylko wtedy, gdy pasuje do zadania; lekki test albo ankieta HTML, gdy się przyda.

Nie przechodź do następnego kroku, dopóki poprzedni nie jest gotowy.

**Praktyka:** odbiorca wychodzi z czymś, czego użyje od jutra. W materiale dla uczestnika nie ma uwag dla trenera.

**Wersja firmowa:** Adrian dopracowuje ją sam w środowisku służbowym. Gdy coś zależy od firmy, dodaj w folderze materiału `pytania-do-agenta-firmowego.md` (tytuł: „O co zapytać firmowego agenta AI, aby zcustomizować szkolenie w środowisku służbowym”).

**Obrazy:** zamiast grafik z generatorów AI wybieraj obrazy na otwartych licencjach.

**Przykłady:** lekki przykład z codzienności (jak cukiernia w 001 i 002) pasuje do materiałów na start, ale nie wracamy do niego bez końca. Każdy materiał dostaje nowy kontekst, najlepiej wzięty z kart i stron tematów w `wiedza/`: prawdziwy przypadek, wynik badania, dane. W materiałach dla zaawansowanych i ekspertów bez lekkich metafor: konkret z ich dziedziny, który pokazuje fachowość. Tych samych pozycji w „Dalej na własną rękę” nie powtarzamy w kolejnych materiałach, jeśli da się tego uniknąć.

Moduły w `moduly/` (plan cyklu 13 szkoleń, [mapa](docs/mapa-programu.md)) są mapą tematów i zapasem treści. Kick-off 00 jest zamrożony na v11.

## Skille

Do materiałów z `materialy/` służą `bibliotekarz`, `dobor-formy`, `krytyk-merytoryczny`, `budowniczy-stron` i `krytyk-uczestnika`, a pomocniczo `straznik-slownika` i `dobor-grafik`. Pozostałe skille opisują pracę z modułami i prezentacjami.

Praca nad modułami idzie przez skille w [.agents/skills/](.agents/skills/) (standard Agent Skills; `.claude/skills` to dowiązanie do tego samego katalogu). Architektura i to, jak skille się łączą: [.agents/skills/README.md](.agents/skills/README.md).

- Nowe pytanie do materiału, prośba o cały moduł, jego edycję albo przegląd: zacznij od skilla `orkiestrator-szkolen`.
- Wąska czynność (jedno źródło, jedno ćwiczenie, jeden pptx): użyj skilla wykonawczego wprost.
- Oceniające skille (`krytyk-merytoryczny`, `audytor-materialow`, `krytyk-narracji`, `krytyk-uczestnika`, `krytyk-trenera`, `krytyk-wizualny`) uruchamiaj w czystym kontekście (subagent albo nowa sesja) i nie poprawiaj materiałów w tym samym kroku.

## Zasady, których nie łamiemy

- Kryteria jakości są w jednym pliku: [docs/kryteria-jakosci.md](docs/kryteria-jakosci.md). Raporty podają ich ID. Zmiana reguły to zmiana tego pliku (i [docs/zasady-projektowania.md](docs/zasady-projektowania.md)), nigdy kopia w skillu.
- Każde źródło ma oznaczenie (badanie, badanie dostawcy, raport, doniesienie, dokumentacja, własny pomiar), zastrzeżenie i datę sprawdzenia: [docs/zrodla-i-oznaczenia.md](docs/zrodla-i-oznaczenia.md). Nie wpisujemy liczb, cytatów ani DOI z pamięci modelu.
- Każde szkolenie i każdy one-pager kończy sekcja „Dalej na własną rękę”: pięć kategorii (oficjalne materiały dostawców, kursy i szkolenia, podcasty, wywiady i rozmowy, debaty), po polsku i po angielsku, z [biblioteki](docs/materialy-otwarte.md) (kryterium T9). Nie powielamy tego, co jest w internecie; dajemy wędkę.
- Jedna myśl na slajd, tekst co najmniej 40 px w talii HTML (20 pt w pptx).
- Najpierw zdanie główne i opowieść (`architekt-opowiesci`, bramka `krytyk-narracji`, grupa N), dopiero potem slajdy. Szkolenie to jedna opowieść w czterech aktach z artefaktem na jutro, a nie spis treści; mówienia najwyżej 15–20 minut ciągiem (kryteria A w [docs/kryteria-jakosci.md](docs/kryteria-jakosci.md)). Wygląd: [docs/styl-wizualny.md](docs/styl-wizualny.md), animacje w Manim Community. Styl jawnie opiera się na publicznej identyfikacji wizualnej Erste Group, ale materiały nie są oficjalne: zastrzeżenie z [README.md](README.md) trafia do appendixu każdej talii i stopki one-pagera; bez logo i znaków firmowych.
- Język polski. Angielskie słowo tylko, gdy jest w [docs/slownik.md](docs/slownik.md). W słowniku bez numerów wersji modeli.
- Dane w ćwiczeniach są syntetyczne albo publiczne. Żadnych danych klientów ani danych osobowych uczestników w repo.
- Decyzje, których agent nie może podjąć (licencje, zasady bezpieczeństwa firmy, wybór narzędzi), trafiają do [docs/pytania-otwarte.md](docs/pytania-otwarte.md).

## Struktura

```
moduly/NN-nazwa/
├── README.md            konspekt trenera (szablon: szablony/konspekt-trenera.md)
├── slajdy/README.md     plan slajdów; slajdy/vK/ prezentacja (HTML, PDF, pptx, notatki)
├── cwiczenia/cw-NN-*.md jedno ćwiczenie na plik (szablon: szablony/cwiczenie.md)
├── materialy/zrodla.md  karta źródeł; handouty, benchmark.md
└── przeglady/           raporty audytora i krytyków (RRRR-MM-DD-<skill>.md)
wiedza/                  baza wiedzy: karty źródeł, strony tematów, bank przykładów, indeks.csv
materialy/NNN-nazwa/     jedno pytanie: karta, scenariusz, przeglądy, artefakt
one-pagery/              opisy szkoleń i ścieżek dla uczestników
docs/                    zasady, kryteria, słownik, pytania otwarte
.agents/skills/          skille projektu
```

## Polecenia

```bash
python .agents/skills/audytor-materialow/scripts/audyt.py --stan          # stan wszystkich modułów
python .agents/skills/audytor-materialow/scripts/audyt.py --modul 01      # audyt modułu
python .agents/skills/audytor-materialow/scripts/audyt.py --zrodla        # źródła do weryfikacji
python wiedza/skrypty/indeks.py                                            # indeks bazy wiedzy (--sprawdz, --do-sprawdzenia)
python wiedza/skrypty/bank.py --wolne                                      # przykłady i analogie jeszcze nieużyte
python .agents/skills/dobor-formy/scripts/porownaj.py --historia           # czym różniły się dotychczasowe materiały
python .github/scripts/sprawdz_skille.py                                   # kontrola skilli (też w CI)
```

Python 3.9+. Skrypt pptx potrzebuje `pip install python-pptx pyyaml`; PDF materiału po szkoleniu (`szablony/styl/po_szkoleniu_pdf.py`) i strony z `budowniczy-stron` potrzebują `pip install markdown`; kontaktówka talii potrzebuje Pillow i Node z Playwright.

## Git

- Pracujemy na gałęziach i przez pull requesty z opisem po polsku. Nie scalamy bez zgody właściciela repo.
- Commit opisuje, co zmieniło się dla uczestnika albo trenera, nie tylko jakie pliki.
- Plików wideo i audio (`*.mp4`, `*.wav`) nie dodajemy do repo.
- Po zmianie w module: wpis w sekcji „Historia edycji” konspektu.
