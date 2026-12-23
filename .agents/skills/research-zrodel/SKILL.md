---
name: research-zrodel
description: "Szuka w internecie źródeł do modułów szkoleń AI z moduly/ (badania, raporty, dokumentacja narzędzi) i przeglądów istniejących szkoleń na dany temat, prowadzi bibliotekę bezpłatnych materiałów „Dalej na własną rękę” (materiały dostawców, kursy, podcasty, wywiady, debaty, PL i EN), a przed każdą edycją weryfikuje fakty i źródła już użyte w module. Każde źródło dostaje oznaczenie (badanie, badanie dostawcy, raport, doniesienie, dokumentacja, własny pomiar), zastrzeżenie i datę sprawdzenia. Użyj, gdy trzeba znaleźć dowód do tezy, sprawdzić liczbę, cytat albo funkcję narzędzia, porównać się z innymi szkoleniami albo odświeżyć materialy/zrodla.md. Nie używaj do pisania treści slajdów ani do budowania wiedzy pod materiał z materialy/, transkrypcji i banku przykładów (bibliotekarz)."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.2"
---

# Research i weryfikacja źródeł

Trzy tryby. Wybierz jeden na podstawie prośby; jeśli niejasne, „weryfikuj” ma pierwszeństwo przed „szukaj”, bo stare źródło na slajdzie szkodzi bardziej niż brak nowego.

Zasady oznaczeń są w [docs/zrodla-i-oznaczenia.md](../../../docs/zrodla-i-oznaczenia.md), kryteria D1–D5 w [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md). Nie przepisuj ich; stosuj.

## Tryb „szukaj”: nowe źródła i benchmark szkoleń

1. Zapisz pytanie badawcze w jednym zdaniu, wychodząc od tezy modułu („AI myli się w przewidywalnych miejscach: jakie są dowody i ich granice?”).
2. Szukaj od góry hierarchii dowodów: badania z opisaną metodą, potem dokumentacja dostawcy, potem raporty, na końcu doniesienia. Zapytania i miejsca: [references/gdzie-szukac.md](references/gdzie-szukac.md).
3. Każde źródło otwórz. Nie cytuj z wyników wyszukiwania ani z pamięci modelu. Zapisz: kto, kiedy, na kim i na jakim narzędziu, dokładną liczbę, link.
4. Dla każdego źródła napisz zastrzeżenie „czego NIE mówi” (inny model, inna grupa, rok, ankieta zamiast pomiaru). Jeśli badanie dotyczy innego narzędzia niż to ze szkolenia, napisz to wprost.
5. Benchmark szkoleń: znajdź 3–5 szkoleń lub kursów na ten sam temat (dostawcy narzędzi, uczelnie, firmy szkoleniowe). Dla każdego: dla kogo, ile trwa, co robi uczestnik, czym się różni od naszego modułu. Wniosek: co warto przejąć, czego unikać.
6. Wynik zapisz:
   - wiersze w `moduly/NN-*/materialy/zrodla.md` według [szablonu karty źródeł](../../../szablony/karta-zrodel.md), z datą sprawdzenia (RRRR-MM-DD albo DD.MM.RRRR);
   - benchmark w `moduly/NN-*/materialy/benchmark.md` (format w [references/gdzie-szukac.md](references/gdzie-szukac.md#format-benchmarku)).

## Tryb „wędka”: materiały na dalej

Uczestnicy mają mnóstwo szkoleń i filmów o AI. Nie konkurujemy z nimi; wskazujemy najlepsze. Wynik trafia do jednej biblioteki: [docs/materialy-otwarte.md](../../../docs/materialy-otwarte.md) (zasady wyboru na jej początku, kryteria T9 i D6).

1. Zacznij od pytania, które zostaje uczestnikowi po module („chcę ćwiczyć prompty po polsku”, „jak inni PO używają AI?”).
2. Szukaj w pięciu kategoriach: oficjalne materiały dostawców (Microsoft, Google, OpenAI, Anthropic, GitHub, Databricks i inni), kursy i szkolenia, podcasty, wywiady i rozmowy, debaty. W każdej szukaj osobno po polsku i po angielsku. Miejsca i zapytania: [references/gdzie-szukac.md](references/gdzie-szukac.md#tryb-wędka).
3. Każdą pozycję otwórz. Zapisz: kto za nią stoi, datę, długość, czy jest bezpłatna (paywall i „tylko dla członków” odpadają), czy jest aktualna (ostatni odcinek podcastu, data aktualizacji kursu).
4. Napisz zastrzeżenie: dostawca uczy własnego narzędzia, rozmowa ma rok, kurs wymaga Pythona, podcast czyta sklonowany głos.
5. Dopisz wiersz do tabeli właściwej kategorii z kolejnym ID (`MO-D…`, `MO-K…`, `MO-P…`, `MO-W…`, `MO-B…`, `MO-A…`), kolumną „Moduły” i datą sprawdzenia.
6. Jeśli po polsku nie ma dobrej pozycji, dopisz to do sekcji „Luki do uzupełnienia” z datą. Nie wstawiaj słabego materiału tylko po to, żeby był polski.
7. Przed edycją modułu sprawdź ponownie pozycje, które moduł wskazuje, a mają datę starszą niż 90 dni (`audyt.py --modul NN` zgłasza je jako D6). Martwy link albo nowy paywall: usuń pozycję i zgłoś redaktorowi, że sekcja modułu wymaga zmiany.

## Tryb „weryfikuj”: przed edycją

1. Kolejka:
   ```bash
   python .agents/skills/audytor-materialow/scripts/audyt.py --zrodla --tylko NN --dni 30
   ```
2. Dodatkowo przejrzyj notatki prowadzącego i ćwiczenia modułu: każda nazwa funkcji, licencji, limitu albo ceny to fakt o narzędziu (kryterium D3), nawet jeśli nie ma go w `zrodla.md`.
3. Dla każdej pozycji otwórz źródło i porównaj z tym, co mówi slajd. Wynik jednym słowem: **potwierdzone**, **zmienione** (podaj, co teraz), **niedostępne** (podaj zamiennik albo usuń twierdzenie), **nie da się sprawdzić**.
4. Zaktualizuj kolumnę „Sprawdzone” w `zrodla.md` i wiersz „Fakty o narzędziach sprawdzone” w konspekcie.
5. Zmienione fakty wypisz jako listę zadań dla `redaktor-tresci` (slajd, notatka) i `tworca-cwiczen` (klucz). Sam nie poprawiaj slajdów.
6. Raport zapisz w `moduly/NN-*/przeglady/RRRR-MM-DD-weryfikacja.md` w tabeli z [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md#jak-raportować).

## Pułapki, które już się zdarzyły

- Wersja robocza badania podaje inną liczbę niż opublikowana (BCG: „ponad 40%” w preprincie, 32% w Organization Science). Cytujemy wersję opublikowaną i piszemy, skąd różnica.
- Funkcje Copilot zależą od licencji i zmieniają się co kwartał (od 15.04.2026 Copilot Chat bez licencji M365 Copilot nie działa w Word, Excel i PowerPoint). Zawsze sprawdzaj w dokumentacji Microsoft Learn z datą.
- Prawo się zmienia: obowiązek z art. 4 AI Act złagodzono rozporządzeniem 2026/1744. Przy prawie podawaj akt i datę wejścia w życie.
- Badanie dostawcy o jego własnym modelu oznaczamy „badanie dostawcy”, nie „badanie”.
- Podcast z ładną okładką może nie mieć odcinka od trzech lat (tak było z jednym polskim podcastem o AI w grudniu 2026). Sprawdzaj datę ostatniego odcinka.
- Strona debaty bywa otwarta, a nagranie tylko dla członków (Munk Debates). Sprawdzaj, czy da się obejrzeć bez płacenia.

## Czego nie robisz

- Nie wymyślasz DOI, tytułów ani liczb. Jeśli nie możesz otworzyć źródła, oznacz „nie da się sprawdzić”.
- Nie oceniasz, czy teza modułu jest dobra. Dostarczasz dowody i ich granice.
