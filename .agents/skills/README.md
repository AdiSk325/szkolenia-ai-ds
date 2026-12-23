# Skille projektu

Dwadzieścia jeden skilli. Cztery nowe prowadzą od pytania do materiału, siedemnaście starszych pracę nad cyklem szkoleń AI: od researchu, przez opowieść, treść, ćwiczenia, grafiki, animacje i złożenie talii, po audyt i przegląd oczami uczestnika, trenera i krytyka wizualnego. Zbudowane według otwartego standardu [Agent Skills](https://agentskills.io/specification), więc działają w Claude Code, Codex, Gemini CLI i Antigravity bez zmian.

## Od pytania do materiału

Domyślna droga od 23 grudnia 2026 (potok G):

```
pytanie → bibliotekarz → dobor-formy → [decyzja trenera] → scenariusz
        → [krytyk-merytoryczny ‖ krytyk-uczestnika] → [akceptacja trenera]
        → budowniczy-stron → [krytyk-merytoryczny: strona] → ZIP, PR, [odbiór]
```

| Skill | Rola | Zostawia po sobie |
| --- | --- | --- |
| [bibliotekarz](bibliotekarz/SKILL.md) | czyta w całości transkrypcje i, za zgodą trenera, 1–3 badania | karty, [bank przykładów](../../wiedza/przyklady/README.md), strona tematu |
| [dobor-formy](dobor-formy/SKILL.md) | trzy różne propozycje, porównane z poprzednimi materiałami | karta materiału, [rejestr](../../materialy/rejestr.csv) |
| [krytyk-merytoryczny](krytyk-merytoryczny/SKILL.md) | sprawdza twierdzenia i wykonuje ćwiczenie | raport |
| [budowniczy-stron](budowniczy-stron/SKILL.md) | jeden z sześciu układów strony | `strona.md`, `artefakt/`, ZIP |

Pozostałe skille poniżej opisują moduły i prezentacje. `krytyk-uczestnika` obsługuje jedno i drugie.

## Mapa modułów

```
                         orkiestrator-szkolen
            (stan → potok → delegowanie → bramki → PR)
                                 │
   ┌──────────── wykonawcy ──────┼────────────────────┐          ┌──── bramki (czysty kontekst) ────┐
   │ architekt-opowiesci         │                    │          │ krytyk-narracji (opowieść, surowo)│
   │ research-zrodel             │ tworca-cwiczen     │          │ audytor-materialow                │
   │ redaktor-tresci             │ tworca-pptx        │  ─────▶  │ krytyk-uczestnika                 │
   │ straznik-slownika           │ scenarzysta-wideo  │  ◀─────  │ krytyk-trenera                    │
   │ identyfikacja-wizualna      │ rezyser-animacji   │          │ krytyk-wizualny (tylko obraz)     │
   │ dobor-grafik                │ skladacz-talii     │          │                                   │
   └─────────────────────────────┴────────────────────┘ raporty  └───────────────────────────────────┘
                                 │                         z ID kryteriów
                     docs/kryteria-jakosci.md  (jedno źródło reguł dla wszystkich)
```

## Potoki modułów

Opisane w [orkiestrator-szkolen/references/potoki.md](orkiestrator-szkolen/references/potoki.md): A. nowy moduł, B. przygotowanie edycji, C. poprawka, D. przegląd, E. plan pracy. Przykład potoku A:

```
research-zrodel → redaktor-tresci (konspekt) → architekt-opowiesci (szkielet)
  → [krytyk-narracji: szkielet] → akceptacja trenera → straznik-slownika → tworca-cwiczen
  → redaktor-tresci (plan slajdów ze scenorysu, notatki) → [audytor] → dobor-grafik
  → skladacz-talii (talia, kontaktówka) → [krytyk-wizualny] → [krytyk-narracji: talia] → tworca-pptx
  → [krytyk-uczestnika ‖ krytyk-trenera] → poprawki → one-pager → PR
```

## Dlaczego te dodatkowe skille

- **bibliotekarz, dobor-formy, krytyk-merytoryczny, budowniczy-stron** (2026-12-23): po sześciu materiałach baza była szeroka, ale płytka, strony wyglądały prawie tak samo, a kontrola liczb i ćwiczeń zależała od tego, czy ktoś o niej pamiętał. `bibliotekarz` nie jest trybem `research-zrodel`, bo pracuje na innych plikach i ma inny cel: głęboką lekturę zamiast weryfikacji przed edycją.

- **architekt-opowiesci** i **krytyk-narracji** (2026-12-15): kick-off v10 przeszedł wszystkie bramki (0 blokujących u audytora, krytyków uczestnika, trenera i wizualnego), a trener ocenił, że „całość się kupy nie trzyma”. Bramki oceniały slajdy i zegar, nikt nie oceniał opowieści: dwa sprzeczne przesłania, ta sama myśl pięć razy, uczestnik jako bohater dopiero w 12. minucie. Architekt pisze opowieść przed slajdami według [docs/narracja.md](../../docs/narracja.md) (Duarte, Heath, Story Spine, Minto); krytyk najpierw sam odtwarza zdanie główne i łańcuch „i dlatego”, potem ocenia według grupy N z wagami, których nie wolno obniżyć.

- **skladacz-talii** i **krytyk-wizualny**: talia kick-offu v7 wyglądała jak wygenerowana, bo nikt nie oglądał jej jako obrazu. Kryteria sprawdzały tekst, a różnorodność kadrów (A5) tylko w tabeli planu. Składacz renderuje każdy slajd i mierzy układy na obrazie; krytyk wizualny dostaje wyłącznie obrazy, więc nie ocenia treści i nie broni slajdu, który „dobrze brzmi”.
- **identyfikacja-wizualna**: styl żył w czterech miejscach (dokument, CSS, moduł Manim, talie) i rozjeżdżał się przy każdej talii. Skill ma jedną procedurę zmiany stylu w pięciu miejscach naraz i trzyma wzorce kadrów oraz akcent cyklu.
- **rezyser-animacji**: render animacji trwa minuty, a poprawki po renderze mnożą ten czas. Skill przenosi rozmowę z trenerem na scenariusz i planszę kadrów z taniego podglądu, a skrypty pilnują, żeby nic nie renderowało się przed akceptacją. To inny format niż film z lektorem (`scenarzysta-wideo`): kilkadziesiąt sekund pod slajdem, bez głosu, z muzyką.
- **straznik-slownika**: słownik jest wspólny dla wszystkich modułów i ma własne reguły (bez numerów wersji, polska nazwa pierwsza, kolumna „Moduł”). Bez właściciela rozjeżdża się z materiałami; pierwsze uruchomienie skryptu znalazło „Llama 3.1” w słowniku wbrew regule.
- **scenarzysta-wideo**: krótkie filmy są stałym elementem kursu (pilot w module 01), mają własny format (sceny, narracja dla lektora, limit 5 minut) i własny potok renderowania.
- **dobor-grafik**: obrazy generowane modelem wyglądały jak każda inna prezentacja, a piaskownica blokuje banki zdjęć. Skill rozdziela szukanie (działa wszędzie) od pobrania (komputer trenera albo poszerzona sieć), pilnuje licencji i podpisów (D7) i zostawia wybór obrazu trenerowi.
- **Weryfikacja faktów** nie jest osobnym skillem, tylko trybem `research-zrodel`: szukanie i sprawdzanie źródeł to te same umiejętności i ten sam plik `zrodla.md`, a dwa skille o prawie tym samym opisie myliłyby agenta przy wyborze.

## Gdzie leżą i jak działają w narzędziach

| Narzędzie | Skąd czyta skille | Skąd czyta instrukcje projektu |
| --- | --- | --- |
| Claude Code | `.claude/skills/` (dowiązanie do `.agents/skills/`) | `CLAUDE.md`, który importuje `AGENTS.md` |
| Codex | `.agents/skills/` | `AGENTS.md` |
| Gemini CLI | `.agents/skills/` | `AGENTS.md` (przez `.gemini/settings.json`) |
| Antigravity | `.agents/skills/` | `AGENTS.md` |

Frontmatter używa tylko pól ze specyfikacji (`name`, `description`, `license`, `compatibility`, `metadata`). Pola specyficzne dla jednego narzędzia (np. `context: fork` w Claude Code) celowo pomijamy: walidator specyfikacji je odrzuca, a izolację oceniających opisuje treść skilla i `CLAUDE.md`.

Na Windows dowiązanie `.claude/skills` wymaga `git config core.symlinks true` (i trybu dewelopera) przed klonowaniem. Bez tego Claude Code nie zobaczy skilli; pozostałe narzędzia działają bez zmian.

## Testy i walidacja

- `agentskills validate .agents/skills/<skill>` (pakiet `skills-ref`): zgodność ze specyfikacją.
- `python .github/scripts/sprawdz_skille.py`: dowiązanie, nazwy, długości, martwe linki, evals.
- Każdy skill ma `evals/evals.json`: 1–3 prośby testowe z oczekiwaniami (format skill-creatora Anthropic). Służą do sprawdzenia, czy skill włącza się na właściwe prośby i czy wynik spełnia oczekiwania, po każdej większej zmianie skilla.
- CI (`.github/workflows/skille.yml`) uruchamia to przy każdym PR i dopisuje stan cyklu do podsumowania.

## Jak dodać skill

1. Katalog `nazwa-skilla/` (małe litery, cyfry, myślniki) z `SKILL.md`; `name` równe nazwie katalogu.
2. Opis w trzeciej osobie: co robi, kiedy użyć, kiedy nie. Do 1024 znaków.
3. Reguły jakości tylko przez odwołanie do `docs/kryteria-jakosci.md`.
4. Skrypty w `scripts/` z `--help` i kodem wyjścia 1 przy błędach.
5. `evals/evals.json`, wiersz w tabeli wyżej, `python .github/scripts/sprawdz_skille.py`.
