# Styl wizualny cyklu

Jeden wygląd dla talii HTML, plików pptx, animacji i handoutów. Wzorem są filmy objaśniające, w których obraz rośnie razem z myślą: ciemne tło, jeden kształt naraz, kolor niesie znaczenie, a tekst pojawia się dopiero wtedy, gdy prowadzący go mówi. Nie używamy domyślnych motywów narzędzi (PowerPoint, Google Slides, generatory prezentacji), bo wyglądają jak tysiąc innych szkoleń.

Wartości kolorów są w czterech plikach, które trzymamy w zgodzie: ten dokument, [szablony/styl/kadry/deck.css](../szablony/styl/kadry/deck.css) (baza każdej talii HTML, razem z [wzorcami kadrów](../szablony/styl/kadry/README.md)), [szablony/styl/styl.css](../szablony/styl/styl.css) (zmienne) i [szablony/styl/styl_manim.py](../szablony/styl/styl_manim.py) (animacje). Pilnuje ich skill [identyfikacja-wizualna](../.agents/skills/identyfikacja-wizualna/SKILL.md). Kryterium jakości: A8 w [kryteriach](kryteria-jakosci.md#a-atrakcyjność-i-narracja).

## Skąd ten styl (zastrzeżenie)

Paleta i krój jawnie opierają się na publicznej identyfikacji wizualnej Erste Group: krój Inter i kolorowa paleta na granatowym tle ([komunikat prasowy, 27.12.2022](https://www.erstegroup.com/en/news-media/press-releases/2022/12/27/new-brand-identity-erste-group), sprawdzone 14.12.2026; komunikat nie podaje wartości kolorów, więc wartości poniżej pochodzą z publicznych zestawień marki, a bursztyn, mięta i koral są nasze). To prywatny projekt w publicznym repozytorium, a treści i układy są pomysłem autora: to nie są oficjalne materiały Erste Group. Nie używamy logo, sygnetu „S” ani innych znaków firmowych. Każda talia ma to zastrzeżenie na slajdzie w appendixie (wzór: slajd „Autorzy grafik” w talii v7 szkolenia 00), a one-pager w stopce przy następnym wydaniu.

## Akcent cyklu: kreda na granacie

Sama paleta firmowa daje poprawny, ale cudzy wygląd: tak wygląda każda prezentacja w tej palecie. Nasz akcent bierze z filmów 3Blue1Brown to, co działa bez kopiowania ich wyglądu: tablicę, na której myśl rysuje się na oczach, i jeden szeryfowy wzór między bezszeryfowym tekstem. Cztery elementy, każdy delikatny i każdy z jednym zadaniem (decyzja z 14.12.2026, do potwierdzenia przez trenera):

| Element | Jak wygląda | Kiedy | Klasa w talii / klocek w Manim |
| --- | --- | --- | --- |
| **Narożniki ramy** (znak cyklu) | cztery cienkie kąty w bursztynie wokół jednej rzeczy na kadrze, jak rama aparatu | wokół najważniejszego elementu kadru: puenty, liczby, czwartego pytania. Najwyżej jedne na kadr, nie na każdym kadrze | `.rama` / `Narozniki(obiekt)` |
| **Siatka** | kropki co 64 px w jasnym niebieskim na 22% krycia, jak płaszczyzna współrzędnych w animacjach | tylko kadry z modelem, schematem albo liczbą | `section.siatka` / `siatka()` |
| **Kursywa kredą** | Source Serif 4 kursywą w kolorze kredy `#F3EEE2` | jedno słowo albo jedna puenta na kadrze, cytat w całości | `.kursywa` / `kursywa("…")` |
| **Kartka** | jasny kadr w kolorze kredy z granatowym tekstem: przełamanie granatu | najwyżej jeden na akt: teza, karta na wynos, wzór do skopiowania | `section.kartka` |

Dlaczego narożniki ramy: cały cykl uczy jednej ramy (kontekst, forma, zasady, cel), a narożniki ramy pokazują ją bez słowa. Uczestnik po kilku kadrach wie, że to, co w narożnikach, jest do zapamiętania. Tło granatowe dostało też lekkie światło (gradient od `#10285A` w lewej górnej części do `#081833` w rogach), żeby kadr nie był płaską plamą.

Czego akcent nie robi: nie dodaje dekoracji, ikon, cieni ani gradientów na kartach; nie zmienia znaczenia kolorów; nie występuje dwa razy na jednym kadrze (dwie ramy, dwie kursywy) i nie trafia na każdy kadr, bo wtedy przestaje znaczyć.

### Kolory czterech części prośby

Cztery części prośby (kontekst, forma, zasady, cel; do 15.12.2026 czwarta nazywała się „oczekiwanie”) mają w całym cyklu jeden kolor i jedną kolejność: na każdym kadrze, w karcie na wynos i w animacjach. Klasy `.k-kontekst`, `.k-forma`, `.k-zasady`, `.k-cel` (alias `.k-oczekiwanie`) w `szablony/styl/kadry/deck.css`, słownik `CZESCI` (dawniej `KUBELKI`) w `szablony/styl/komponenty_manim.py` (decyzja z 15.12.2026 po przeglądzie wizualnym v9, gdzie części prośby miały na czterech kadrach różne kolory).

| Część prośby | Na granacie | Na kartce |
| --- | --- | --- |
| kontekst | niebieski jasny `#7FB2FF` | `#1F5FD6` |
| forma | biel `#FFFFFF` | granat `#0B1F42` |
| zasady | koral `#FF7A66` | `#C2412F` |
| cel | bursztyn `#FFB547` | `#9A5B00` |

Obraz z generatora pojawia się tylko jako pokazany wynik pracy z AI, podpisany „obraz z generatora AI” (wyjątek w kryterium D7); nie zastępuje zdjęcia ani ilustracji.

Wyjątek od kolejności tylko w animacji, gdy kolejność dopisywania coś pokazuje (np. tort rośnie od formy do napisu); kolory zostają te same.

Numery kroków (`.kroki .nr`) są w kroju Inter, nie kursywą: kursywa zostaje dla jednej puenty na kadrze.

## Paleta projektu

Granat jako tło, jeden niebieski akcent, chłodne szarości. Trzy kolory uzupełniające mają stałe znaczenie i nie są dekoracją.

| Nazwa | Wartość | Do czego | Kontrast z granatem |
| --- | --- | --- | --- |
| granat | `#0B1F42` | tło slajdów i animacji | – |
| granat 2 | `#13294F` | karty, dymki, pola | – |
| granat 3 | `#1B3766` | linie siatki, obrysy | – |
| niebieski | `#2870ED` | akcent: kształty, wypełnienia, paski (nie drobny tekst) | 3,6:1 |
| niebieski jasny | `#7FB2FF` | akcent w tekście: słowo-klucz, puenta | 7,5:1 |
| stal | `#8493AD` | tekst drugiego planu, podpisy, oznaczenia źródeł | 5,2:1 |
| mgła | `#C9D3E6` | tekst główny | 10,8:1 |
| biel | `#FFFFFF` | tekst najważniejszy, liczby | 16,3:1 |
| bursztyn | `#FFB547` | cel, „to, czego potrzebujesz”, wynik uczestnika | 9,3:1 |
| mięta | `#3DD9A8` | wygrywa, działa, zrobione | 9,1:1 |
| koral | `#FF7A66` | przegrywa, ryzyko, granica | 6,4:1 |
| kreda | `#F3EEE2` | kursywa-puenta na granacie; tło kadru „kartka” (tekst granatowy, akcent `#1F5FD6`) | 14,1:1 (akcent na kartce 4,9:1) |
| atrament | `#081833` | rogi tła (gradient), zasłona pod tekstem na zdjęciu | – |

Zasady koloru:

- Na jednym kadrze najwyżej jeden kolor uzupełniający, poza kadrami porównań (wygrywa/przegrywa).
- Kolor nigdy nie jest jedynym nośnikiem informacji (U6): obok jest słowo, znak albo położenie.
- Wersja jasna (handouty, one-pagery, druk): tło białe, tekst granatowy, akcent niebieski `#2870ED`, podpisy stal.

## Typografia

- Krój: **Inter** (licencja SIL Open Font License, pliki w `moduly/01-ai-101/video/zrodlo/fonts/`). Hierarchię robi rozmiar i grubość.
- Akcent: **Source Serif 4** kursywą (SIL OFL, plik w [szablony/styl/fonts/](../szablony/styl/fonts/)), tylko klasa `.kursywa`: jedno słowo albo puenta na kadrze. Drugi krój pojawia się rzadko, dlatego coś znaczy.
- Trzy poziomy wielkości, nie dwa: wielki 120 px (jedno zdanie na kadrze), średni 56 px (tytuł-zdanie, punkt osi), tekst 40–44 px; etykiety 32 px i podpisy 24–26 px to oznaczenia, nie tekst.
- Grubości: 400 do tekstu, 600 do słowa-klucza, 700 do jednej liczby albo puenty na kadrze.
- Rozmiary w talii 1920×1080: tytuł-zdanie 64–72 px, tekst 40–48 px, podpisy i oznaczenia źródeł 24–28 px (S2). W animacji te same proporcje.
- Wyrównanie do lewej; środek tylko dla jednego zdania albo jednej liczby na pustym kadrze.

## Układ

- Margines 128 px (stopka 64 px od dołu); tyle mierzy talia i tyle trzymają wzorce kadrów. Dużo pustego miejsca: kadr zaczyna się prawie pusty i rośnie.
- Podział „lewa i prawa”: po lewej to, co robi człowiek (prośba, kroki, decyzja), po prawej to, co się dzieje w wyniku (odpowiedź, wykres, przestrzeń możliwości). Pilot animacji pokazuje ten układ.
- Bez logotypów, ikon z banków grafik, clipartów i obrazów generowanych przez AI. Schematy i ilustracje modeli rysujemy prostymi kształtami (kropka, linia, okrąg, strzałka) w palecie projektu.
- Zdjęcia, dzieła i podstawy memów są prawdziwe, z otwartą licencją, realistyczne i apetyczne, nie „stockowe” (uścisk dłoni, robot, świecący mózg). Autor każdego zdjęcia jest na slajdzie „Autorzy grafik” i w karcie źródeł. Dobiera je skill [dobor-grafik](../.agents/skills/dobor-grafik/SKILL.md), a trener wybiera z kontaktówki; licencje i podpisy: kryterium D7.
- Podpis „schemat poglądowy” w prawym dolnym rogu każdego naszego schematu (D5), kolorem stal.

## Ruch

- Odsłona na klik albo w animacji: element pojawia się, gdy prowadzący o nim mówi (S8). Nic nie miga dla efektu.
- Ruch ma znaczenie: coś rośnie, kurczy się, przesuwa w stronę celu. Jeśli ruch niczego nie tłumaczy, zostaje stały kadr.
- Animacje (Manim Community, open source, Python) robimy na kluczowe momenty wątku, zwykle jedną na szkolenie: kulminację albo model, który trudno opowiedzieć słowami. Klip domyślnie 45 s (decyzja trenera z 14.12.2026; dłuższy tylko na jego wyraźne słowo dla danej animacji), z motywem cyklu w tle na −32 LUFS, prowadzący mówi na żywo albo milczy pod muzyką. Najpierw scenariusz w beatach, który trener akceptuje, potem podgląd z kadrami, na końcu render: skill [rezyser-animacji](../.agents/skills/rezyser-animacji/SKILL.md). Pliki MP4 trzymamy poza repo (`.gitignore`), w repo jest skrypt sceny i scenariusz. Wzór: [pilot „Przestrzeń odpowiedzi”](../moduly/00-dlaczego-nie-ai/animacje/pilot-przestrzen-odpowiedzi/README.md).

## Katalog kadrów

Różnorodność to kryterium A5: po pierwszych czterech slajdach uczestnik nie może przewidzieć następnych dwudziestu. Plan slajdów podaje typ kadru przy każdym slajdzie głównym, a slajd w talii nosi go w atrybucie `data-kadr`. Każdy typ ma gotowy [wzorzec kadru](../szablony/styl/kadry/README.md), który wypełniasz, zamiast składać kadr od zera. Różnorodność mierzymy na obrazie, nie w tabeli: `skladacz-talii/scripts/kontaktowka.py` porównuje odciski układów wyrenderowanych slajdów. Zasada: dwa kolejne slajdy główne nie mają tego samego typu, a w każdych czterech kolejnych są co najmniej trzy różne typy.

| Typ | Co widać | Kiedy |
| --- | --- | --- |
| scena | jedno zdanie z codzienności albo dialog w dymkach, dużo pustego miejsca | hak, nazwanie problemu |
| pytanie | jedno pytanie do sali, odpowiedzi trafiają na czat albo do ankiety | aktywizacja co kilka minut |
| animacja | klip albo kadr ruchomy, model narasta na oczach | budowanie, kulminacja |
| schemat odsłaniany | rysunek z prostych kształtów, kolejne części na klik | model, framework |
| przed i po | dwa kadry obok siebie, ta sama rzecz dwa razy | dowód, porównanie prób |
| liczba | jedna liczba w bieli, pod nią oznaczenie źródła | historia z badań, gdy liczba jest jej puentą |
| cytat | jedno krótkie zdanie znanej osoby w bieli, na klik jedno zdanie komentarza; pod spodem oznaczenie źródła i informacja o tłumaczeniu | zaczepienie, które otwiera drzwi do wywiadu albo materiału z wędki. Rzadko: najwyżej jeden na szkolenie, tylko gdy pasuje do opowieści i źródło jest w `zrodla.md`, a materiał w sekcji „Dalej na własną rękę” |
| historia | jedno zdjęcie-symbol albo rysunek i jedno zdanie: kto, co sprawdził, co wyszło | badania opowiedziane jak historia |
| narzędzie | zrzut ekranu albo nagranie 30–90 s z jednym podświetleniem | szkolenie z narzędzia (S5) |
| wynik sali | wynik ankiety albo czatu, zbiorczo i anonimowo | sprawdzenie tezy, omówienie |
| ćwiczenie | kroki, które uczestnik wykonuje, i materiał do pracy | praktyka |
| na wynos | artefakt do skopiowania: prośba, pytania, szablon | kulminacja, zakończenie |
| mapa | wędka: kategorie materiałów jako mapa, nie lista linków | zakończenie |
| klamra | powrót do sceny z haka, zmieniona o to, czego się nauczyliśmy | ostatni kadr |
