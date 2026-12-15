# Zestawienie: kick-off v9 przez cały potok skilli (2026-12-15)

Potok D (przegląd) na v9 jako wejście do potoku A dla v10. Raporty w czystym kontekście: [audytor](2026-12-15-audytor-materialow-v9.md), [krytyk uczestnika](2026-12-15-krytyk-uczestnika-v9.md), [krytyk trenera](2026-12-15-krytyk-trenera-v9.md), [krytyk wizualny](2026-12-15-krytyk-wizualny-v9.md). Wynik: 0 blokujących, około 30 ważnych. Kolumna „v10” mówi, co z tym zrobiono.

## Niezgodności z architekturą skilli (proces)

| Skill / reguła | Co było w v9 | v10 |
| --- | --- | --- |
| `skladacz-talii` krok 2: ręczne zmiany trenera w artefakcie kopiujesz do `zrodlo/` | Slajdy `riemann` i `wedka` w artefakcie miały przesunięcia trenera, których nie było w repo (sumy SHA różne) | Talia v10 zbudowana z plików artefaktu |
| `orkiestrator` potok A, krok 2a: slajdy po zaakceptowanym szkielecie | Szkielet v7 „do akceptacji”, opisywał nagranie pokazu i trzy próby; v8–v9 powstały bez szkieletu | [szkielet-fabuly-v10.md](../materialy/szkielet-fabuly-v10.md) do akceptacji |
| Potok C, krok 4: bramka, gdy zmiana dotyczy przebiegu | Slajd 4 zmieniony (v9) bez bramek | Pełne bramki na v9 i v10 |
| Krok 4 orkiestratora: po dwóch rundach pozostałe pozycje do „Pytań otwartych” | Ważne z 14.12 (ściąga, one-pager, stara kolejność prób) nie trafiły ani do poprawek, ani do pytań | Poprawione; reszta w „Pytaniach otwartych” konspektu |
| Decyzja trenera 15.12 06:23 „bez żartów” | Slajd 4 nadal z memem o Janie („7 lat bez alkoholu”) | Slajd 4 „komunikacja”: model na historii Zosi |
| `rezyser-animacji`: 45 s domyślnie | Slajd 5 grał klip v1 (93 s), notatka opisywała scenariusz v3 | Klip v4 45 s z przymiarkami tortu (podgląd), notatka zgodna |
| D7 i `identyfikacja-wizualna`: bez obrazów z generatorów | Zaakceptowany scenariusz v3 zalecał obraz z generatora; kryteria nie znały wyjątku | Wyjątek dopisany w D7, `styl-wizualny.md`, `grafiki.py` (`generator-trenera`), wpis w `grafiki.yaml` |
| `identyfikacja-wizualna`: jedna kursywa, rama co 3–4 kadr | Kursywa na 12 z 17 kadrów, rama na 7, numery kroków kursywą we wzorcu | Kursywa na 4 kadrach głównych, rama na 3; `.kroki .nr` w Inter we wzorcu |
| Kod kubełków | Cztery kolory i dwie kolejności na slajdach 3, 8, 10, 11; kod istniał tylko w Manim | Klasy `.k-*` we wzorcu i sekcja „Kod kubełków ramy” w stylu |
| A5 (plan slajdów) | Pary 3–4 i 10–11 tego samego typu; trzy plakaty animacji identyczne (zdanie na granacie) | Typy przestawione, `rama-matematyki` w appendixie, plakaty z klatką klipu |

## Treść i prowadzenie

| ID | Waga | Co | v10 |
| --- | --- | --- | --- |
| U2, A4, R3, T1 | ważne | Trzy wersje kolejności prób i trzy zapisy ramy (ćwiczenie, czat, ściąga, mail ćwiczeniowy, one-pager, materiał po szkoleniu) | Jedna wersja: dwie próby na sali, trzecia w tygodniu; ta sama karta w czterech linijkach wszędzie |
| A2 | ważne | Mówienia ok. 19 min, 8 min bez pytania do sali | Ok. 14 min mówienia; pytanie przy mailu, ankieta „który kubełek pomijacie”, czat przy granicy |
| P2, S4 | ważne | Minuty w notatkach się nie składały; ankiety „przed” i „po” poza agendą | Jedna oś czasu 0:00–0:28 + 2 min zapasu, w agendzie i w notatkach |
| A3, S6 | ważne | „Zacznij od sceny” vs „Dzień dobry” w czacie o 0:00 | Ankieta i powitanie dwie minuty przed startem |
| S8, P1 | ważne | Pytanie slajdu 2 („jaki tort chcecie zjeść”) nie prowadziło do mostu „przeciętny” | „Co upiecze cukiernik, który usłyszy tylko »Poproszę tort.«?” |
| P5, C7 | ważne | Plan B ćwiczenia na nieistniejących zrzutach; ryzyka opisywały talię z nagraniem | Plan B: dwie próby na żywo na mailu ćwiczeniowym; ryzyka przepisane pod v10 |
| P7 | ważne | Piątkowa ankieta bez tekstu i miejsca zapisu | Blok 6 tekstów do czatu, wiersz w „Pomiarze” |
| D1, D4, P3 | ważne | Stopka Riemanna bez oznaczeń; cytat Tao niesprawdzony z nagraniem | Oznaczenia i „skrót, tłum. własne”; sprawdzenie nagrania w pytaniach otwartych |
| D2 | ważne | Brak źródła o licencji na podsumowanie spotkań w Teams | Wiersz w zrodla.md (Microsoft Learn, sprawdzone 15.12.2026) |
| P1, R3 | ważne | Konspekt wskazywał v8; dwa materiały po spotkaniu | Konspekt na v10; jeden materiał `po-szkoleniu`, ściąga oznaczona jako zastąpiona |
| U3 | ważne | Nikt nie prosił o zalogowanie się do Copilot Chat przed ćwiczeniem | One-pager „Przygotuj” i powitanie w czacie |
| C6, C4 | ważne | Ćwiczenie nietestowane w Copilot Chat | Bez zmian: wymaga trenera (pytania otwarte) |
| W3 | ważne | Slajd 14 (zostaję/odpuszczam) nierówny, pusty dół; powtarzał animację | Do appendixu jako plan B animacji |

Drobne pozycje z raportów: poprawione, gdy dotyczyły slajdów v10 (D5 „schemat poglądowy”, przejście slajdu 13, wiersze zrodla.md, appendix „Źródła” tylko ze źródłami v10, „Na pytania z sali”, U7 dobrowolne wklejanie w 2c, T9 polskie pozycje w one-pagerze).
