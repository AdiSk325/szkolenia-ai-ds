# Uwagi do skilli z pierwszego pełnego przebiegu (moduł 00, 2026-12-13)

Pełny cykl orkiestratora (potok A na module gotowym, z rewizją): weryfikacja źródeł, redakcja, ćwiczenie, talia, audytor, krytyk uczestnika, krytyk trenera, dwie rundy poprawek. Co nie zadziałało albo było niejasne. Poprawki skilli to osobny PR.

## Skrypty

| Skill | Problem | Propozycja |
| --- | --- | --- |
| audytor-materialow `audyt.py` | `--pakiet trener` pokazuje „Notatki: (brak)” przy każdym slajdzie: `deck_text` wywołuje `strip_html` na treści `<aside>`, a `strip_html` najpierw usuwa `<aside>` | Wyciągać tekst z `<aside>` bez ponownego usuwania znacznika; test w evals |
| audytor-materialow `audyt.py` | Starsze wersje talii (`slajdy/v3/`) nie są traktowane jak archiwum, więc P6 zgłasza fałszywe alarmy | Skanować tylko wersję z `latest_deck` |
| audytor-materialow `audyt.py` | P6 sprawdza tylko `.md`; `[data]` i `[link]` w slajdach HTML przechodzą | Skanować też `slajdy/vK/zrodlo/slides/*.html` |
| audytor-materialow `audyt.py` | Wiersz „własny pomiar” w `zrodla.md` (zbierany na szkoleniu) liczy się jako źródło do weryfikacji | Pomijać oznaczenie „własny pomiar” bez daty |
| audytor-materialow | Nic nie wykrywa nieaktualnego eksportu one-pagerów (`one-pagery.html`, `.pdf`) | Porównanie tytułów i haseł MD z HTML |
| tworca-cwiczen `sprawdz_cwiczenie.py` | „Bez uwag”, choć klucz mówi „do sprawdzenia w narzędziu” (C6 niespełnione) | Wykrywać brak daty testu w sekcji „Klucz” |
| tworca-pptx | Moduły 00 i 01 mają talie HTML (`zrodlo/`), a skill umie tylko pptx; talia HTML nie ma skilla ani kontroli S1–S2 | Skill albo tryb „talia HTML”: budowa z `zrodlo/`, eksport (`build.py`, `pdf.js`), kontrola przepełnienia i rozmiaru tekstu; skrypty eksportu przenieść z folderu projektu do repo |

## Instrukcje

| Skill | Problem | Propozycja |
| --- | --- | --- |
| orkiestrator-szkolen | Brak potoku „rewizja gotowego modułu” (przebudowa z oceną spójności z cyklem); A zakłada moduł w szkicu, C pojedynczą zmianę | Potok F: ocena spójności z mapą i modułami sąsiednimi, potem kroki A.2–A.12 |
| orkiestrator-szkolen | Nazwa raportu z drugiej rundy tego samego dnia nadpisuje pierwszy | Konwencja `RRRR-MM-DD-<skill>-runda-N.md` |
| krytyk-trenera | Brak reguły werdyktu (czy jedna blokująca = „nie poprowadzę”); liczenie czasu przy 130 słowach/min nie działa dla notatek-wskazówek; brak miejsca na tabelę trudnych sytuacji w szablonie | Dopisać regułę werdyktu, sposób liczenia dla notatek-wskazówek, sekcje w szablonie |
| krytyk-uczestnika | Pakiet to sam tekst, a U6 wymaga obrazu; skill zabrania czytać inne pliki. Persony nie pasują do modułu tylko dla liderów | Pozwolić na PDF talii do oceny U6; persony dobierane do ścieżki modułu |
| audytor, krytycy | Kolumna „Gdzie” bez formatu dla uwag w kilku plikach; brak unikalnego numeru pozycji, więc odpowiedź redakcji odwołuje się opisowo | Numer pozycji (np. `U3-1`) obok ID kryterium |
| audytor | Niejasne, jak traktować `materialy/claude-docs/` (archiwum czy obowiązujące), gdy konspekt do nich linkuje | Zasada: claude-docs to archiwum; obowiązujące materiały poza tym folderem |
| wszystkie oceniające | Krytycy w rundzie 2 wracają do pozycji odrzuconych w rundzie 1 (matematyka), bo nie czytają odpowiedzi redakcji | Celowo dobre dla czystego kontekstu; orkiestrator powinien wtedy wprost oznaczać „powtórzone, odrzucone wcześniej” |

## Co poprawiono 13.12.2026 (zmiana odbiorcy i „wędka”)

- `audyt.py`: notatki prowadzącego trafiają do pakietu trenera (regex `<aside>` naprawiony); starsze wersje prezentacji (vK < najnowszej) są traktowane jak archiwum; raporty w `przeglady/` nie są już liczone jako miejsca do uzupełnienia; nowa kontrola T9 i D6 (sekcja „Dalej na własną rękę” w konspekcie i one-pagerze, pięć kategorii, PL i EN, ID z biblioteki, wiek pozycji).
- `research-zrodel`: tryb „wędka” i miejsca wyszukiwania; `redaktor-tresci`: krok 4a; `audytor-materialow`: punkt 6 przeglądu ręcznego; `krytyk-uczestnika`: kontrola wędki i persony Paweł (zainteresowany z korporacji) i Ewa (Product Owner); `orkiestrator-szkolen`: krok 3a w potoku A i wędka w potoku B; nowe evals.
- One-pagery: eksport HTML i PDF generowany teraz z plików Markdown (`generator/onepager_md2html.py` w plikach projektu), a nie z osobnych danych.
- Nadal otwarte: brak skilla do talii HTML (tworca-pptx robi tylko pptx), brak potoku „rewizja”, brak reguły werdyktu w krytyku trenera.
