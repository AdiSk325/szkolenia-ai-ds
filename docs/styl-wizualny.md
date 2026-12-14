# Styl wizualny cyklu

Jeden wygląd dla talii HTML, plików pptx, animacji i handoutów. Wzorem są filmy objaśniające, w których obraz rośnie razem z myślą: ciemne tło, jeden kształt naraz, kolor niesie znaczenie, a tekst pojawia się dopiero wtedy, gdy prowadzący go mówi. Nie używamy domyślnych motywów narzędzi (PowerPoint, Google Slides, generatory prezentacji), bo wyglądają jak tysiąc innych szkoleń.

Wartości kolorów są w trzech plikach, które trzymamy w zgodzie: ten dokument, [szablony/styl/styl.css](../szablony/styl/styl.css) (talie HTML) i [szablony/styl/styl_manim.py](../szablony/styl/styl_manim.py) (animacje). Kryterium jakości: A8 w [kryteriach](kryteria-jakosci.md#a-atrakcyjność-i-narracja).

## Skąd ten styl (zastrzeżenie)

Paleta i krój jawnie opierają się na publicznej identyfikacji wizualnej Erste Group: krój Inter i kolorowa paleta na granatowym tle ([komunikat prasowy, 27.12.2022](https://www.erstegroup.com/en/news-media/press-releases/2022/12/27/new-brand-identity-erste-group), sprawdzone 14.12.2026; komunikat nie podaje wartości kolorów, więc wartości poniżej pochodzą z publicznych zestawień marki, a bursztyn, mięta i koral są nasze). Repozytorium jest prywatne, a treści i układy są pomysłem autora: to nie są oficjalne materiały Erste Group. Nie używamy logo, sygnetu „S” ani innych znaków firmowych. Każda talia ma to zastrzeżenie na slajdzie w appendixie (wzór: slajd „Autorzy grafik” w talii v7 szkolenia 00), a one-pager w stopce przy następnym wydaniu.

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

Zasady koloru:

- Na jednym kadrze najwyżej jeden kolor uzupełniający, poza kadrami porównań (wygrywa/przegrywa).
- Kolor nigdy nie jest jedynym nośnikiem informacji (U6): obok jest słowo, znak albo położenie.
- Wersja jasna (handouty, one-pagery, druk): tło białe, tekst granatowy, akcent niebieski `#2870ED`, podpisy stal.

## Typografia

- Krój: **Inter** (licencja SIL Open Font License, pliki w `moduly/01-ai-101/video/zrodlo/fonts/`). Jeden krój w całym cyklu; hierarchię robi rozmiar i grubość, nie drugi krój.
- Grubości: 400 do tekstu, 600 do słowa-klucza, 700 do jednej liczby albo puenty na kadrze.
- Rozmiary w talii 1920×1080: tytuł-zdanie 64–72 px, tekst 40–48 px, podpisy i oznaczenia źródeł 24–28 px (S2). W animacji te same proporcje.
- Wyrównanie do lewej; środek tylko dla jednego zdania albo jednej liczby na pustym kadrze.

## Układ

- Siatka 12 kolumn, margines 96 px. Dużo pustego miejsca: kadr zaczyna się prawie pusty i rośnie.
- Podział „lewa i prawa”: po lewej to, co robi człowiek (prośba, kroki, decyzja), po prawej to, co się dzieje w wyniku (odpowiedź, wykres, przestrzeń możliwości). Pilot animacji pokazuje ten układ.
- Bez logotypów, ikon z banków grafik, clipartów i obrazów generowanych przez AI. Schematy i ilustracje modeli rysujemy prostymi kształtami (kropka, linia, okrąg, strzałka) w palecie projektu.
- Zdjęcia, dzieła i podstawy memów są prawdziwe, z otwartą licencją, realistyczne i apetyczne, nie „stockowe” (uścisk dłoni, robot, świecący mózg). Autor każdego zdjęcia jest na slajdzie „Autorzy grafik” i w karcie źródeł. Dobiera je skill [dobor-grafik](../.agents/skills/dobor-grafik/SKILL.md), a trener wybiera z kontaktówki; licencje i podpisy: kryterium D7.
- Podpis „schemat poglądowy” w prawym dolnym rogu każdego naszego schematu (D5), kolorem stal.

## Ruch

- Odsłona na klik albo w animacji: element pojawia się, gdy prowadzący o nim mówi (S8). Nic nie miga dla efektu.
- Ruch ma znaczenie: coś rośnie, kurczy się, przesuwa w stronę celu. Jeśli ruch niczego nie tłumaczy, zostaje stały kadr.
- Animacje (Manim Community, open source, Python) robimy na kluczowe momenty wątku, zwykle jedną na szkolenie: kulminację albo model, który trudno opowiedzieć słowami. Klip domyślnie 45 s (decyzja trenera z 14.12.2026; dłuższy tylko na jego wyraźne słowo dla danej animacji), z motywem cyklu w tle na −32 LUFS, prowadzący mówi na żywo albo milczy pod muzyką. Najpierw scenariusz w beatach, który trener akceptuje, potem podgląd z kadrami, na końcu render: skill [rezyser-animacji](../.agents/skills/rezyser-animacji/SKILL.md). Pliki MP4 trzymamy poza repo (`.gitignore`), w repo jest skrypt sceny i scenariusz. Wzór: [pilot „Przestrzeń odpowiedzi”](../moduly/00-dlaczego-nie-ai/animacje/pilot-przestrzen-odpowiedzi/README.md).

## Katalog kadrów

Różnorodność to kryterium A5: po pierwszych czterech slajdach uczestnik nie może przewidzieć następnych dwudziestu. Plan slajdów podaje typ kadru przy każdym slajdzie głównym. Zasada: dwa kolejne slajdy główne nie mają tego samego typu, a w każdych czterech kolejnych są co najmniej trzy różne typy.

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
