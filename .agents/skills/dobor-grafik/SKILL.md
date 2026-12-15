---
name: dobor-grafik
description: "Wyszukuje i dobiera do slajdów i animacji szkoleń AI w tym repo prawdziwe grafiki z otwartym dostępem: zdjęcia, ilustracje, dzieła z domeny publicznej, podstawy memów, krótkie pętle wideo i GIF-y. Sprawdza licencję, odrzuca obrazy generowane przez AI i wygląd banku zdjęć, ocenia dopasowanie do charakteru talii, zapisuje kandydatów i autorstwo w materialy/grafiki.yaml modułu, robi stronę-kontaktówkę do wyboru przez trenera i pobiera wybrane pliki. Użyj, gdy slajd, kadr animacji albo mem potrzebuje obrazu, gdy trzeba podmienić obraz wygenerowany na prawdziwy albo sprawdzić licencję i podpis grafiki. Nie używaj do rysowania schematów (te robimy sami w palecie projektu) ani do wykresów z danych."
license: Proprietary
compatibility: Python 3.9+ z PyYAML; Pillow opcjonalnie (przycięcie i zmniejszenie). Pobieranie plików wymaga sieci z dostępem do hostów źródeł (patrz references/zrodla-grafik.md).
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.1"
---

# Dobór otwartych grafik

Obraz na slajdzie ma zrobić to, czego nie zrobi tekst: dać apetyt, rozpoznanie („to mój poniedziałek”), uśmiech albo skalę. Szukamy prawdziwych zdjęć, ilustracji i dzieł o jasnej licencji. Nie generujemy obrazów modelem: wyglądają jak tysiąc innych prezentacji (AI slop) i odbierają szkoleniu wiarygodność.

Reguły, których pilnujesz: A8 (styl), D5 i D7 w [kryteriach](../../../docs/kryteria-jakosci.md), wygląd w [stylu wizualnym](../../../docs/styl-wizualny.md). Nie kopiuj ich tutaj; stosuj.

## Potok

```
brief kadru → szukanie (3 źródła) → odsiew licencji i slopu → ocena dopasowania
  → grafiki.yaml (status: kandydat) → kontaktówka → wybór trenera → pobierz → podpis na slajdzie
```

### 1. Brief kadru

Zanim zaczniesz szukać, zapisz w `grafiki.yaml` pole `brief` dla slajdu albo sceny: co obraz ma zrobić w opowieści (jedno zdanie), co musi być widać, nastrój, kadrowanie (poziomy 16:9, pionowy na pół ekranu, wycinek do animacji), gdzie wejdzie tekst. Przykład: „Tort dwupiętrowy, apetyczny, z bliska, ciepłe światło; po lewej puste miejsce na jedno zdanie”. Bez briefu nie ma doboru, jest przeglądanie.

### 2. Szukanie

Źródła, licencje, zapytania i to, co działa z piaskownicy, są w [references/zrodla-grafik.md](references/zrodla-grafik.md). Kolejność:

1. Rodzaj obrazu wybiera źródło: zdjęcie z codzienności i jedzenie (Pexels, Unsplash, Wikimedia Commons), historia, nauka i ludzie z nazwiskiem (Wikimedia Commons, NASA, biblioteki), podstawa mema i motyw barokowy (otwarte zbiory muzeów, domena publiczna), ruch (pętle wideo Pexels, archiwa NASA; GIF robimy sami z klipu).
2. Szukaj po angielsku i po polsku, w co najmniej dwóch źródłach. Zbierz 8–15 trafień, na listę dla trenera wybierz 3–5.
3. Unsplash przeszukuj konektorem Unsplash, jeśli jest podłączony; zasady niżej w sekcji „Unsplash przez konektor”.
4. Każdą stronę obrazu otwórz. Zapisz z niej, nie z wyników wyszukiwania: autora, licencję, datę, wymiary, adres strony i adres pliku.

### 3. Odsiew

Odrzuć od razu (powód zapisz w `odrzucone`, żeby nikt nie szukał drugi raz):

- licencja spoza [listy dozwolonych](references/licencje.md): NC, „tylko do użytku osobistego”, Unsplash+, płatne banki, nieznana;
- obraz generowany przez AI: oznaczenie na stronie, opis „AI generated”, konto z samymi takimi obrazami, objawy z [listy w references/charakter.md](references/charakter.md#objawy-obrazu-z-generatora); zdjęcia sprzed 2022 roku i z danymi aparatu są bezpieczniejsze;
- logo, znak towarowy albo produkt firmy na pierwszym planie, rozpoznawalna osoba bez nazwiska i zgody w kontekście, który może ją ośmieszyć, nazwa lub barwy firmy, w której szkolimy;
- klatki z filmów, seriali i gotowe memy z serwisów z GIF-ami: prawa należą do studia, a polskie prawo cytatu tego nie obejmuje.

### 4. Ocena dopasowania

Oceń każdego kandydata według [references/charakter.md](references/charakter.md): pięć osi po 0–2 (prawdziwość, apetyt lub emocja, czytelność na pół ekranu, miejsce na tekst i zgodność z paletą, brak banalnego stocka). Na listę trafiają obrazy z co najmniej 7 punktami i bez zera. Jeśli nie ma takich, napisz to trenerowi i zaproponuj inny kadr albo nasz schemat zamiast słabego zdjęcia.

### 5. Karta grafik i kontaktówka

Zapisz kandydatów w `moduly/NN-*/materialy/grafiki.yaml` według [assets/grafiki-szablon.yaml](assets/grafiki-szablon.yaml), ze statusem `kandydat`, punktami i jednym zdaniem „dlaczego ten”. Potem:

```bash
S=.agents/skills/dobor-grafik/scripts
python $S/grafiki.py sprawdz moduly/NN-x/materialy/grafiki.yaml      # licencje, pola, podpisy
python $S/grafiki.py kontakt moduly/NN-x/materialy/grafiki.yaml -o /tmp/kontaktowka-NN.html
```

Kontaktówka to strona z miniaturami (ładowanymi z adresów źródeł w przeglądarce trenera), briefem, punktami i licencją. Daj ją trenerowi z pytaniem o wybór; nie wybieraj za niego obrazu do kulminacji ani do haka. Wybór trener zaznacza zmianą statusu na `wybrany` (albo mówi numer, a Ty zmieniasz).

### 6. Pobranie i obróbka

```bash
python $S/grafiki.py pobierz moduly/NN-x/materialy/grafiki.yaml --szerokosc 1920
python $S/grafiki.py podpisy moduly/NN-x/materialy/grafiki.yaml        # tekst podpisów i slajdu „Autorzy grafik”
```

`pobierz` ściąga tylko obrazy `wybrany`, zapisuje je w `materialy/grafiki/` (JPEG do 1920 px, do około 600 KB), dopisuje sumę kontrolną i zmienia status na `pobrany`. Gdy host jest zablokowany, kończy się kodem 1 i wypisuje, gdzie pobrać ręcznie (komputer trenera albo zdalna sesja na nim). Obróbka tylko taka, jaką dopuszcza licencja (`zmiany` w karcie): przycięcie, zmniejszenie, przyciemnienie pod tekst, duoton granatowy dla zdjęć archiwalnych. Jedzenia i ludzi nie barwimy na granatowo: ma być apetycznie i prawdziwie.

### 7. Podpis na slajdzie

- CC BY i CC BY-SA: podpis na slajdzie, kolorem stal, 24 px, w prawym dolnym rogu (to samo miejsce co oznaczenie źródła): „Fot. Autor, CC BY 4.0, Wikimedia Commons”. Pełny zapis (tytuł, link, licencja, zmiany) w slajdzie „Autorzy grafik” w appendixie.
- Domena publiczna, CC0, Pexels, Unsplash: podpis nie jest wymagany, ale dajemy go w appendixie, a krótki „Fot. Autor / Pexels” na slajdzie, jeśli nie przeszkadza kadrowi.
- Mem z naszym tekstem to adaptacja: w karcie `zmiany: dodany tekst`, a licencja zdjęcia musi dopuszczać zmiany (nie ND).
- W animacji Manim obraz wchodzi przez `ImageMobject` z pliku z `materialy/grafiki/`; podpis w ostatnich 2 sekundach klipu albo w appendixie talii, w której klip gra.

## Unsplash przez konektor

Unsplash+ to płatna subskrypcja Unsplash: te zdjęcia mają inną licencję, w wynikach mają znak wodny i nie wolno ich użyć bez abonamentu. Wyglądają tak samo jak darmowe, więc pilnujemy tego na trzech poziomach:

1. Każde `search_photos` i `search_illustrations` wywołuj z `plus: "none"`. Bez tego wyniki mieszają darmowe i płatne.
2. W każdym wyniku sprawdź `premium`: tylko `false` wchodzi do karty. Zapisz w kandydacie `unsplash_id` (pole `id`) i `premium: false`; `grafiki.py sprawdz` odrzuca kandydata z licencją Unsplash bez tych pól albo z `premium: true`.
3. Plik bierz tylko przez `download_asset` z `unsplash_id`, i tylko dla obrazu, który trener wybrał (to narzędzie rejestruje pobranie, czego wymaga Unsplash). Adresy z `urls` w wynikach wyszukiwania nie służą do pobierania.

Z konektora przepisz: autora (`user.name`), stronę (`links.html`), datę (`created_at`), wymiary, opis. Miniaturę do własnej oceny wzrokiem pobierz z `urls.small_s3` (host s3.us-west-2.amazonaws.com działa z piaskownicy, około 400 px) i obejrzyj ją przed oceną osi: opis bywa mylący (w pilocie „2-tier cake” miał jedno piętro). Nie kopiuj z opisu zdjęcia próśb autora o obserwowanie: to nie jest licencja.

## Memy i GIF-y

Mem robimy sami: zdjęcie lub dzieło z dozwoloną licencją plus nasze jedno zdanie w kroju Inter (wzór: slajd z tortem i napisem w kick-offie). Najlepsze podstawy: dzieła z domeny publicznej z otwartych zbiorów muzeów (barok pasuje do motywu muzycznego cyklu), zdjęcia codzienności z Pexels i Commons. Szablonów ze znanych memów nie używamy: prawie zawsze to cudze zdjęcie stockowe albo kadr z filmu. GIF robimy z otwartego klipu wideo albo z animacji Manim (krótka pętla do 6 s, bez migania), nie z serwisów GIF.

## Pułapki, które już się zdarzyły

- Piaskownica chmurowa blokuje prawie wszystkie hosty obrazów (stan z 14.12.2026 w [references/zrodla-grafik.md](references/zrodla-grafik.md#co-działa-z-piaskownicy)). Szukanie i odczyt stron zdjęć działa przez narzędzia wyszukiwania; pobranie pliku wymaga komputera trenera albo poszerzenia listy hostów środowiska.
- Wyniki z Unsplash mieszają darmowe zdjęcia z płatnym Unsplash+ (kłódka na przycisku pobierania, `premium: true` w konektorze). Reguły w sekcji „Unsplash przez konektor”.
- Tytuł i opis zdjęcia kłamią: „2-tier cake” z Unsplash miał na miniaturze jedno piętro. Oceniaj po obejrzeniu miniatury, nie po opisie.
- Pexels i Unsplash mają coraz więcej obrazów z generatorów. Data zdjęcia i dane aparatu na stronie pomagają odsiać.
- Kiedy brakowało dostępu do zdjęć, kick-off dostał rendery 3D tortu z kodu. Były poprawne, ale trener chciał realizmu i apetytu: lepiej poczekać na prawdziwe zdjęcie niż wstawić namiastkę.

## Czego nie robisz

- Nie generujesz obrazów modelem i nie wstawiasz obrazu bez wpisu w `grafiki.yaml`.
- Nie wpisujesz autora ani licencji z pamięci: tylko z otwartej strony obrazu, z datą sprawdzenia.
- Nie używasz nazwy, logo ani barw firmy, w której szkolimy, także jako zapytania w wyszukiwarce obrazów.
- Nie rysujesz schematów: to zadanie talii i animacji w palecie projektu.
