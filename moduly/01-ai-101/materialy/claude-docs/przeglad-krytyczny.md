> Eksport z dokumentu w Claude: https://claude.ai/artifact/VWLGmAm4YhVvR9dN7DRZJN (stan na 12.12.2026). Wersja żywa jest pod linkiem; ten plik to kopia do pracy w repo.

# Przegląd krytyczny: AI 101, prezentacja v1

Dec 12, 2026 · @Adrian

Wersja 1 ma dobry szkielet, ale słabnie w środku: 11 minut wykładu bez sali, trzy slajdy z wielkimi liczbami z rzędu i tytuł sprzeczny z własnymi liczbami. Wszystkie poprawki z planu weszły do v2: https://claude.ai/artifact/1GWrYYje7uigtgeYGiyK9r

## Werdykt sceptyka

Wersja 1 ma dobry szkielet: pokaz w pierwszej minucie, falsyfikowalną tezę, trzy ćwiczenia i zadanie kotwicę na końcu. Słabnie w środku: blok „jak to działa” to 11 minut wykładu bez interakcji, trzy slajdy z wielkimi liczbami idą jeden po drugim, a tytuł jednego z nich przeczy własnym liczbom. Pokaz zdradza odpowiedź, zanim sala zdąży zgadnąć.

### Pięć najpoważniejszych zarzutów

1. **Pokaz zdradza puentę.** Slajd 2 pokazuje obie odpowiedzi z dopiskiem „do sprawdzenia w edytorze”, więc pytanie „która jest błędna?” nie ma już napięcia.
2. **Tytuł przeczy liczbom.** „Co piąty przypis zmyślony” stoi nad liczbami 55% i 18%. Dla starszego modelu to ponad połowa. Sceptyk z działu BI zauważy to w sekundę.
3. **Za dużo wielkich liczb z rzędu.** Halucynacje (75% i 26%), przypisy (55% i 18%) i BCG (+32% i −19 pp) to trzy slajdy o tym samym układzie w 6 minutach. Dla osoby, która raz próbowała ChatGPT, to ściana danych, a nie mapa.
4. **Jedenaście minut bez sali.** Slajdy 6–11 to sam wykład. Bohater tego modułu nie wie jeszcze, po co mu tokeny, a pierwsza aktywność przychodzi dopiero w 25. minucie.
5. **Poszarpana granica jest dwa razy.** Ćwiczenie 1 pokazuje ją na żywo na jednym akapicie (streszczenie dobrze, liczenie źle). Slajd BCG powtarza to samo na cudzych danych i z modułu 00.

## Słabości merytoryczne

- **Tokenizacja jako jedyne wyjaśnienie liczenia.** Slajd mówi „dlatego”, a badanie Fu i in. (2024) pokazuje, że błędy rosną głównie z liczbą powtarzających się liter i długością słowa. Wniosek praktyczny („licz narzędziem”) zostaje, związek przyczynowy trzeba osłabić.
- **Podział „Nie|wyk|onal|ne” jest wymyślony.** Podpis „schemat poglądowy” jest, ale trzeba dopisać wprost, że każdy model dzieli inaczej.
- **Copilot Chat a skrzynka pocztowa.** Dokumentacja Microsoftu (kwiecień 2026) mówi, że bez licencji Copilot Chat w Outlooku odpowiada na pytania o skrzynkę, kalendarz i spotkania w ograniczonym zakresie. Moduł 00 mówi „nie ma dostępu do maili”: trzeba to skorygować także tam.
- **AI Act, art. 4.** Karta źródeł modułu mówi o „obowiązku budowania kompetencji”. Od 27 lipca 2026 (Rozporządzenie 2026/1744) obowiązek brzmi łagodniej: wspierać rozwój kompetencji, bez gwarancji poziomu.
- **Badanie dostawcy.** Liczby o halucynacjach (75% i 26%) pochodzą od OpenAI o własnych modelach. Oznaczenie „badanie dostawcy” musi zostać.
- **„Model widzi tylko to, co mu dasz”.** Prawda dla samego modelu, ale Copilot Chat sam dokłada wyniki wyszukiwania. Slajd to pokazuje, notatka wyjaśnia, co trafia do Bing.

## Słabości narracyjne

- Łuk jest dobry na początku (pokaz → pewność → teza → reguła) i na końcu (zadanie kotwica → wezwanie → zdanie do zapamiętania). Środek jest listą tematów.
- Bohater (osoba, która raz próbowała ChatGPT) znika między 10. a 25. minutą i wraca dopiero w ćwiczeniu 1.
- Prostszy łuk: pokaz bez zdradzania → teza i reguła → cztery kadry „jak to działa”, każdy z pytaniem do sali → ćwiczenie 1 i wynik jako poszarpana granica → jeden dowód z zewnątrz i granica tezy → dane → zadanie kotwica.

## Słabości wizualne

- **Tabele bez oddechu.** Wiersze bez odstępów i linii, nagłówek wyśrodkowany, treść do lewej. Na ekranie online wygląda jak arkusz.
- **Puste dolne połowy.** Pokaz, ćwiczenie 1, „Firma, model, aplikacja” i ćwiczenie 2 mają tekst w górnej połowie i pustkę pod nim.
- **Trzy identyczne układy liczb** (zarzut 3).
- **Zielone, żółte, czerwone.** Każdy kafel ma nazwę koloru w tekście, więc osoby z daltonizmem nie tracą informacji. Zostaje.

## Słabości formalne

- Tekst na slajdach głównych ma co najmniej 40 px; appendix ma 28–32 px, zgodnie z zasadą z modułu 00.
- Każda liczba ma oznaczenie rodzaju źródła na slajdzie i pełne źródło w notatkach.
- Minuty w notatkach nakładają się (ćwiczenie 1 do 40. minuty, wynik od 37.).
- Link do arkusza cyklu jest tylko w notatce, a nie na slajdzie ćwiczenia 3.

## Czego uczy ta krytyka

- Pytanie do sali działa tylko wtedy, gdy slajd nie zawiera odpowiedzi.
- Tytuł slajdu z liczbą sprawdzamy na liczbach z tego samego slajdu.
- Jedno badanie na jeden mechanizm. Gdy mechanizm pokazało już ćwiczenie, badanie idzie do appendixu.
- W module dla początkujących każde 3–4 minuty wykładu kończą się pytaniem do sali.

## Plan poprawek

Wszystkie punkty weszły do v2.

### Kształt

- [x] Slajd BCG do appendixu; wynik ćwiczenia 1 dostaje tytuł o poszarpanej granicy na jednym akapicie
- [x] Pokaz bez zdradzania: na slajdzie dwie prośby i „która odpowiedź jest błędna?”; odpowiedzi tylko na nagraniu
- [x] „Firma, model, aplikacja” zostaje, z pytaniem do sali

### Treść

- [x] Tytuł „Co piąty przypis zmyślony” → „Zmyślone przypisy: od połowy do co piątego”
- [x] Tokeny: „to jeden z powodów” zamiast „dlatego”; dopisek „każdy model dzieli inaczej”
- [x] Pytanie do sali w notatce każdego kadru „jak to działa”; słupki przewidywania odsłaniane na klik
- [x] Link do arkusza cyklu na slajdzie ćwiczenia 3
- [x] Minuty w notatkach bez nakładania
- [x] Copilot w Outlooku w appendixie; korekta do modułu 00 zgłoszona
- [x] AI Act: nowe brzmienie art. 4 w karcie źródeł i na slajdzie appendixu

### Forma

- [x] Tabele: odstępy w wierszach, linie między wierszami, nagłówki do lewej
- [x] Puste dolne połowy wypełnione większym tekstem i kadrami
