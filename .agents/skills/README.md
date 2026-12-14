# Skille projektu

Jedenaście skilli, które prowadzą pracę nad cyklem szkoleń AI: od researchu, przez treść, ćwiczenia i prezentację, po audyt i przegląd oczami uczestnika i trenera. Zbudowane według otwartego standardu [Agent Skills](https://agentskills.io/specification), więc działają w Claude Code, Codex, Gemini CLI i Antigravity bez zmian.

## Mapa

```
                         orkiestrator-szkolen
            (stan → potok → delegowanie → bramki → PR)
                                 │
   ┌──────────── wykonawcy ──────┼──────────────────┐            ┌──── bramki (czysty kontekst) ────┐
   │ research-zrodel             │ tworca-cwiczen   │            │ audytor-materialow                │
   │ redaktor-tresci             │ tworca-pptx      │  ───────▶  │ krytyk-uczestnika                 │
   │ straznik-slownika           │ scenarzysta-wideo│  ◀───────  │ krytyk-trenera                    │
   │                             │ rezyser-animacji │            │                                   │
   └─────────────────────────────┴──────────────────┘  raporty   └───────────────────────────────────┘
                                 │                         z ID kryteriów
                     docs/kryteria-jakosci.md  (jedno źródło reguł dla wszystkich)
```

| Skill | Rola | Skrypty | Wynik |
| --- | --- | --- | --- |
| [orkiestrator-szkolen](orkiestrator-szkolen/SKILL.md) | wybiera potok, deleguje, pilnuje bramek | (używa `audyt.py --stan`) | gałąź, PR, wpis w historii edycji |
| [research-zrodel](research-zrodel/SKILL.md) | nowe źródła, benchmark szkoleń, weryfikacja faktów przed edycją | (używa `audyt.py --zrodla`) | `materialy/zrodla.md`, `benchmark.md` |
| [redaktor-tresci](redaktor-tresci/SKILL.md) | konspekt, agenda, plan slajdów, notatki, one-pagery | | konspekt i materiały |
| [tworca-cwiczen](tworca-cwiczen/SKILL.md) | tworzy i weryfikuje ćwiczenia, klucze | `sprawdz_cwiczenie.py` | `cwiczenia/cw-*.md` |
| [tworca-pptx](tworca-pptx/SKILL.md) | pptx z planu slajdów, kontrola pliku | `plan_do_specyfikacji.py`, `buduj_pptx.py`, `sprawdz_pptx.py` | `slajdy/vK/*.pptx` |
| [scenarzysta-wideo](scenarzysta-wideo/SKILL.md) | scenariusze filmów do 5 minut | `czas_scenariusza.py` | `video/scenariusz.md`, `sceny.json` |
| [dobor-grafik](dobor-grafik/SKILL.md) | prawdziwe grafiki z otwartą licencją do slajdów, memów i animacji, kontaktówka do wyboru | `grafiki.py` | `materialy/grafiki.yaml`, `materialy/grafiki/` |
| [rezyser-animacji](rezyser-animacji/SKILL.md) | animacja Manim do slajdu: scenariusz w beatach → akceptacja trenera → podgląd z kadrami → render z muzyką; domyślnie 45 s | `sprawdz_scenariusz.py`, `podglad.py`, `muzyka_pod_klip.py` | `animacje/<slug>/scenariusz.md`, `scena.py`, MP4 w plikach projektu |
| [straznik-slownika](straznik-slownika/SKILL.md) | żywy słownik pojęć | `sprawdz_slownik.py` | `docs/slownik.md` |
| [audytor-materialow](audytor-materialow/SKILL.md) | bramka: kompletność i spójność | `audyt.py` | `przeglady/*-audyt.md` |
| [krytyk-uczestnika](krytyk-uczestnika/SKILL.md) | bramka: szkolenie oczami uczestnika | (używa `audyt.py --pakiet uczestnik`) | `przeglady/*-krytyk-uczestnika.md` |
| [krytyk-trenera](krytyk-trenera/SKILL.md) | bramka: próba generalna trenera zastępczego | (używa `audyt.py --pakiet trener`) | `przeglady/*-krytyk-trenera.md` |

## Jak to działa

**Stopniowe ujawnianie (progressive disclosure).** Agent na starcie zna tylko nazwy i opisy skilli (około 100 tokenów każdy). Pełny `SKILL.md` (do 500 linii, tu każdy poniżej 100) wczytuje dopiero, gdy prośba pasuje do opisu. Szczegóły (`references/`), szablony (`assets/`) i skrypty (`scripts/`) czyta lub uruchamia dopiero w kroku, który ich potrzebuje. Dlatego opisy mówią, kiedy skilla użyć i kiedy nie.

**Jedno źródło reguł.** Kryteria jakości są w [docs/kryteria-jakosci.md](../../docs/kryteria-jakosci.md), z identyfikatorami (T1, D3, S2, C4…). Wykonawcy według nich piszą, bramki według nich oceniają i raportują ID. Żaden skill nie kopiuje reguł, więc zmiana reguły to zmiana jednego pliku.

**Jeden parser modułu.** `audytor-materialow/scripts/audyt.py` zna strukturę modułu i jest używany przez orkiestratora (`--stan`), research (`--zrodla`) i krytyków (`--pakiet`). Skrypty innych skilli sprawdzają tylko swój typ pliku (pptx, ćwiczenie, słownik, scenariusz).

**Skrypty jako pętla zwrotna.** To, co da się sprawdzić deterministycznie (czas agendy, rozmiar fontu, oznaczenie źródła, daty, linki), sprawdza skrypt, a nie model. Skill uruchamia skrypt, poprawia, uruchamia ponownie. Model zajmuje się tym, czego skrypt nie zobaczy.

**Ocena oddzielona od wykonania.** Bramki tylko oceniają i działają w czystym kontekście (subagent albo nowa sesja), widząc tylko to, co widzi ich persona: krytyk uczestnika dostaje slajdy bez notatek i ćwiczenia bez klucza. Raporty trafiają do `moduly/NN-*/przeglady/`, a poprawki robią wykonawcy według ID.

**Autonomia z hamulcami.** Orkiestrator może przejść cały potok sam, ale: najwyżej dwie rundy poprawek na bramkę, decyzje firmowe trafiają do `docs/pytania-otwarte.md`, praca kończy się pull requestem bez scalania.

## Potoki

Opisane w [orkiestrator-szkolen/references/potoki.md](orkiestrator-szkolen/references/potoki.md): A. nowy moduł, B. przygotowanie edycji, C. poprawka, D. przegląd, E. plan pracy. Przykład potoku A:

```
research-zrodel → redaktor-tresci (konspekt) → straznik-slownika → tworca-cwiczen
  → redaktor-tresci (plan slajdów, notatki) → [audytor] → tworca-pptx
  → [krytyk-uczestnika ‖ krytyk-trenera] → poprawki → one-pager → PR
```

## Dlaczego te dodatkowe skille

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
