---
name: bibliotekarz
description: "Buduje wiedzę pod pytanie, na które odpowie materiał z materialy/: sprawdza, co już jest w wiedza/, szuka szeroko, a potem schodzi głęboko w kilka najciekawszych źródeł. Zdobywa transkrypcje rozmów, wywiadów i wystąpień, czyta je w całości i wyciąga z nich przykłady, analogie, historie i spory do banku wiedza/przyklady/, z minutą nagrania. Proponuje 1–3 badania w PDF i po zgodzie trenera czyta je w całości. Zapisuje karty źródeł i strony tematów. Użyj, gdy pada nowe pytanie do materiału, gdy trzeba pogłębić temat, przeczytać transkrypcję albo badanie, znaleźć świeży przykład lub analogię. Nie używaj do źródeł modułów w moduly/, biblioteki „Dalej na własną rękę” i weryfikacji przed edycją (research-zrodel) ani do wyboru formy (dobor-formy)."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.0"
---

# Bibliotekarz

Baza ma być głęboka tam, gdzie stoi na niej materiał, a nie tylko szeroka. W grudniu 2026 miała 123 karty, ale większość powstała ze streszczeń stron, a prawie żadnego nagrania nikt nie wysłuchał ani nie przeczytał. Dlatego kolejne źródło na tej samej głębokości jest mniej warte niż jedno przeczytane do końca.

Zasady kart, rodzaje źródeł i terminy sprawdzenia: [wiedza/README.md](../../../wiedza/README.md) i [docs/zrodla-i-oznaczenia.md](../../../docs/zrodla-i-oznaczenia.md). Kryteria: grupa M w [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md). Nie przepisuj ich tutaj.

## Krok 1. Co już wiemy

1. Zapisz pytanie jednym zdaniem i dopisz, kto pyta.
2. Przejrzyj `wiedza/tematy/`, `wiedza/indeks.csv` i bank przykładów:
   ```bash
   python wiedza/skrypty/bank.py --szukaj "słowo"
   ```
3. Wypisz, czego brakuje: dowodu, głosu przeciw, przykładu z życia, polskiego źródła. Szukasz tylko tego.

## Krok 2. Szeroko

Znajdź 10–20 kandydatów. Szukaj po polsku i po angielsku, także głosów krytycznych. Przy każdym zanotuj: kto, kiedy, jak długie i czy jest pełny tekst albo transkrypcja. Kart jeszcze nie pisz.

## Krok 3. Wybierz to, co przeczytasz w całości

Z kandydatów wybierz **co najmniej jedną rozmowę albo wystąpienie** i **1–3 badania**. Pierwszeństwo ma źródło, które:

- niesie główną tezę materiału albo jej przeczy;
- opowiada o czymś, co ktoś sam zrobił, a nie o trendach;
- nie jest kolejną osobą, którą już cytowaliśmy w ostatnich materiałach.

Resztę potraktuj zwykłym odczytem strony i zapisz to uczciwie w polu `dostep`.

**Badania wymagają zgody trenera.** Zanim pobierzesz PDF do pełnej lektury, pokaż najwyżej trzy propozycje. Przy każdej podaj tytuł, link, liczbę stron i jedno zdanie: co ta lektura może zmienić w materiale. Czekając na odpowiedź, pracuj nad rozmowami. Strony streszczenia (np. arXiv) możesz czytać bez pytania.

## Krok 4. Zdobądź transkrypcję

Idź po kolei według [references/transkrypcje.md](references/transkrypcje.md) i zatrzymaj się na pierwszym sposobie, który daje pełny tekst. Gdy żaden nie zadziała, wpisz w karcie „tylko opis odcinka” i nie bierz stamtąd przykładów ani cytatów.

Surowy tekst zapisz w plikach projektu: `szkolenia-ai/baza-wiedzy/surowka/transkrypcje/`. **Do repo nie trafia nigdy**, bo repo jest publiczne. Napisy z filmu zamień na czytelny tekst z minutami:

```bash
python .agents/skills/bibliotekarz/scripts/transkrypcja.py napisy.vtt -o rozmowa.txt
```

## Krok 5. Czytaj całość

Przeczytaj tekst od początku do końca, partiami. Nie wyszukuj w nim słów kluczowych i nie proś narzędzia o streszczenie: najlepsze fragmenty bywają dygresjami, których streszczenie nie pokaże.

Szukaj trzech rzeczy:

1. **Tez** do karty źródła: co rozmówca twierdzi i na jakiej podstawie.
2. **Materiału do opowiadania**: zdarzeń, porównań, sporów, zaskakujących rad, trafnych sformułowań.
3. **Pęknięć**: gdzie rozmówcy się nie zgadzają, wahają albo mówią coś, czego nie sprawdzili.

Badanie czytaj razem z metodą i ograniczeniami. Oprócz wyniku szukaj w nim zadań, które dostali uczestnicy, cytatów z ich wypowiedzi i pojedynczych przypadków. To często lepszy przykład niż liczba ze streszczenia.

## Krok 6. Zapisz

1. **Karta źródła** według [szablonu](../../../szablony/karta-wiedzy.md). W `dostep` wpisz, co naprawdę przeczytano („pełna transkrypcja, 75 min”), w `surowka` ścieżkę.
2. **Bank przykładów**: plik `wiedza/przyklady/<id karty>.md`. Format i miara dobrego wpisu są w [wiedza/przyklady/README.md](../../../wiedza/przyklady/README.md). Zwykle 5–10 wpisów z godziny rozmowy; słabych nie dopisuj dla liczby.
3. **Strona tematu**: dopisz nową tezę tam, gdzie zmienia obraz, a nie na końcu listy.
4. Sprawdź:
   ```bash
   python wiedza/skrypty/indeks.py
   python wiedza/skrypty/bank.py --sprawdz
   python wiedza/skrypty/bank.py --cytaty /mnt/project-files
   ```
   Ostatnie polecenie porównuje każdy cytat z surowym tekstem, a w rozmowach także minutę. Podaj katalog plików projektu; ścieżkę do źródła bierze z karty. Cytat, którego nie ma w tekście, usuń albo popraw.

## Krok 7. Oddaj

Napisz krótko: co przeczytano w całości, co tylko ze streszczenia, trzy najciekawsze rzeczy z banku, najmocniejszy głos przeciw i luki. Następny krok to `dobor-formy`.

## Pułapki, które już się zdarzyły

- **Kto to powiedział?** Transkrypcje często nie podpisują rozmówców. Gdy z kontekstu nie wynika to jasno, przypisz zdanie rozmowie, a nie osobie.
- **Piękna analogia, wątpliwy fakt.** W rozmowie o programowaniu z agentami pada porównanie do stali z okrętów podwodnych sprzed bomb atomowych. Mówiący plótł daty i sam to przyznał. Fakt pod analogią sprawdź osobno, zanim trafi do materiału.
- **Reklamy w transkrypcji.** Bloki sponsorów wyglądają jak rekomendacje rozmówcy. Pomiń je.
- **Automatyczne napisy przekręcają nazwy** („clawed” zamiast „Claude”). Cytując, popraw oczywistą nazwę własną w nawiasie kwadratowym albo wybierz inny fragment.
- **Mocne zdanie, słabe dane.** W badaniu o lęku przed AI autorzy piszą, że 23 z 28 osób zaznaczyły co najmniej 4 w skali do 7. Środek skali to 4, a powyżej było tylko 11 osób. Porównuj wnioski z tabelą.
- **Film polecony, którego nikt nie obejrzał.** Bez transkrypcji karta mówi to wprost.

## Czego nie robisz

- Nie wklejasz do repo pełnych tekstów ani długich fragmentów.
- Nie obchodzisz zabezpieczeń stron: logowania, paywalla, blokady robotów.
- Nie wybierasz formy i nie piszesz scenariusza.
