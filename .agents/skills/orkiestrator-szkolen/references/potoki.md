# Potoki pracy

Każdy potok to lista kroków. W nawiasie skill, który wykonuje krok. Bramka to krok oceniający, uruchamiany w czystym kontekście.

## Spis

- [A. Nowy moduł](#a-nowy-moduł)
- [B. Przygotowanie edycji](#b-przygotowanie-edycji)
- [C. Poprawka](#c-poprawka)
- [D. Przegląd](#d-przegląd)
- [E. Plan pracy](#e-plan-pracy)

## A. Nowy moduł

Wejście: numer modułu w stanie „szkic”. Wyjście: konspekt, plan slajdów, ćwiczenia z kluczem, źródła, pptx, raporty bramek, PR.

1. Benchmark i źródła (`research-zrodel`, tryb „szukaj”): jak inni uczą tego tematu, 5–10 źródeł z oznaczeniami do `materialy/zrodla.md`.
2. Konspekt (`redaktor-tresci`): zdanie „Po tym szkoleniu uczestnik…”, teza, agenda z czasami, kąt lidera, granica, kontrargument.
2a. Szkielet fabuły (`redaktor-tresci`): jedna strona, cztery akty, metafora prowadząca, artefakt na wynos (A1, A4, A6). **Czeka na akceptację trenera**; slajdy powstają dopiero po niej.
3. Pojęcia (`straznik-slownika`): nowe pojęcia do słownika, sekcja „Pojęcia ze słownika” w konspekcie.
3a. Wędka (`research-zrodel`, tryb „wędka”, potem `redaktor-tresci`): brakujące pozycje do [biblioteki](../../../../docs/materialy-otwarte.md), sekcja „Dalej na własną rękę” w konspekcie (pięć kategorii, PL i EN). Benchmark z kroku 1 mówi, czego nie powielać.
4. Ćwiczenia (`tworca-cwiczen`): po jednym na każdy cel, który da się sprawdzić na sali; test i klucz.
5. Plan slajdów i notatki (`redaktor-tresci`): `slajdy/README.md`, notatki prowadzącego.
6. **Bramka 1** (`audytor-materialow`): brak blokujących.
6a. Grafiki (`dobor-grafik`): dla kadrów typu scena, historia, cytat i mem brief, kandydaci w `materialy/grafiki.yaml`, kontaktówka; **wybór obrazu należy do trenera**. Do czasu wyboru slajd ma kadr bez obrazu, nie render zastępczy.
7. Talia (`skladacz-talii`): talia HTML ze [wzorców kadrów](../../../../szablony/styl/kadry/README.md), render każdego slajdu, kontaktówka i `kontrola/uklady.json` (W2, W4, A5 bez blokujących).
7a. **Bramka obrazu** (`krytyk-wizualny`, czysty kontekst): tylko obrazy i kontaktówka; poprawki i ponowna kontaktówka, aż brak blokujących. Potem **kontaktówka idzie do akceptacji trenera** (jedno spojrzenie na całą talię).
7b. Opcjonalnie pptx (`tworca-pptx`), gdy trener chce wersję do edycji; kontrola `sprawdz_pptx.py` bez błędów.
8. **Bramka 2** (`krytyk-uczestnika` i `krytyk-trenera`, równolegle, każdy w czystym kontekście).
9. Poprawki (`redaktor-tresci`, `tworca-cwiczen`, `skladacz-talii`, `tworca-pptx`) według raportów; powtórz tylko bramkę, która zgłosiła blokujące.
10. Opcjonalnie film (`scenarzysta-wideo`), jeśli moduł ma krótki film pomocniczy, i animacje do kluczowych slajdów (`rezyser-animacji`): scenariusze trafiają do trenera razem z planem slajdów, render dopiero po jego akceptacji.
11. One-pager (`redaktor-tresci`): `one-pagery/szkolenia/NN-*.md` zgodny z konspektem, z sekcją „Dalej na własną rękę”.
12. Historia edycji, PR.

## B. Przygotowanie edycji

Wejście: moduł gotowy, data szkolenia. Cel: nic się nie zestarzało i nic nie zostało do uzupełnienia.

1. Kolejka źródeł: `audyt.py --zrodla --tylko NN --dni 30`.
2. Weryfikacja (`research-zrodel`, tryb „weryfikuj”): każde źródło z kolejki i każdy fakt o narzędziu w notatkach; data w `zrodla.md` i w konspekcie. Pozycje wędki starsze niż 90 dni (D6) sprawdza tryb „wędka”.
3. Jeśli fakt się zmienił: poprawka slajdu, notatki i ćwiczenia (`redaktor-tresci`, `tworca-cwiczen`, `tworca-pptx`).
4. Test ćwiczeń w narzędziu, którego użyją uczestnicy (`tworca-cwiczen`, tryb „weryfikuj”); klucz z datą.
5. Miejsca do uzupełnienia (`audyt.py --modul NN`, kryterium P6): data, linki do ankiet, wyniki. Czego nie znasz, wypisz jako pytanie do człowieka.
6. **Bramka** (`krytyk-trenera`): czy da się to poprowadzić jutro.
7. Historia edycji, PR.

## C. Poprawka

1. Ustal, które pliki i które kryteria dotyczą zmiany.
2. Zmiana (jeden skill wykonawczy).
3. Skrypty kontrolne tylko dla zmienionych plików (`audyt.py --modul NN`, `sprawdz_pptx.py`, `sprawdz_cwiczenie.py`).
4. Bramka tylko wtedy, gdy zmiana dotyczy przebiegu szkolenia (agenda, ćwiczenie, teza).
5. Historia edycji, PR.

## D. Przegląd

1. `audyt.py --modul NN` (automat).
2. `audytor-materialow`, `krytyk-uczestnika`, `krytyk-trenera` i `krytyk-wizualny` (gdy talia ma render i kontaktówkę) równolegle, każdy w czystym kontekście.
3. Zestawienie: jedna tabela z raportów, posortowana po wadze, bez duplikatów (ten sam problem zgłoszony przez dwóch to jedna pozycja z dwoma ID).
4. Zapis w `przeglady/RRRR-MM-DD-zestawienie.md`. Bez poprawek, chyba że prośba je obejmuje.

## E. Plan pracy

1. `audyt.py --stan` i `audyt.py --zrodla`.
2. Przeczytaj [docs/mapa-programu.md](../../../../docs/mapa-programu.md) (kolejność modułów) i [docs/pytania-otwarte.md](../../../../docs/pytania-otwarte.md).
3. Zaproponuj 3–5 następnych kroków w kolejności: najpierw to, co blokuje najbliższą edycję, potem kolejny moduł według mapy programu. Przy każdym kroku podaj potok i szacowany nakład.
