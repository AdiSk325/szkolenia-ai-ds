# Krytyk wizualny: moduł 00, talia v8

Data: 14.12.2026. Materiał: `slajdy/v8/kontrola/` (kontaktówka i 22 zrzuty z 14.12.2026, 21:27, nowsze niż `prezentacja-v8.html` z 21:24), [styl-wizualny.md](../../../docs/styl-wizualny.md), [teczka wzorców](../../../docs/wzorce/README.md). Każdy kadr oglądany w 1920×1080 i zmniejszony do 960×540. Konspektu, planu i notatek nie czytałem.

## Werdykt

To wygląda jak zaprojektowana talia, a nie wynik generatora: rytm ciemne, zdjęcie, schemat, kartka trzyma się do końca, a narożniki ramy znaczą puentę. Psują ją trzy rzeczy: niebieska pigułka powtórzona na trzech z pierwszych sześciu kadrów, kadry animacji (5, 7, 13) w innym języku niż reszta talii i dwa płaskie kadry (14, 20), które wracają do wzorca „tekst w kolumnach” i „karta z paskiem”.

**Ocena: 7/10.**

## Całość (kontaktówka)

- **A5:** po czterech slajdach nie da się przewidzieć następnych. Automat liczy 15 układów na 17 slajdów głównych; na obrazie widzę około 12 naprawdę różnych kompozycji (5 i 7 to jeden kadr, 12 i 15 to ta sama lista z numerami na dwóch tłach). Nigdzie ten sam układ trzy razy z rzędu.
- **Rytm:** zdjęcie (1, 2), schemat na siatce (3), granat (4), animacja (5), zdjęcie w ramce (6), animacja (7), kartka (8), zdjęcie (9), siatka (10), kartka (11), granat (12), animacja (13), granat (14), kartka (15), siatka (16), zdjęcie (17). Dobry, bez szarej masy; najsłabszy odcinek to 12–14, trzy granatowe kadry tekstowo-schematyczne pod rząd.
- **W4:** zdjęcia mówią jednym językiem (ciepłe, realne, z gradientem pod tekstem), bez renderów 3D. Wyłamują się kadry animacji: płaski granat bez światła, cieńszy krój, wyśrodkowany tekst.
- **W5:** akcent jest rzadki i znaczący na większości kadrów. Szwy: dwie kursywy na kadrze 4, kursywa użyta jako numeracja na 12 i 15, trzy kartki (8, 11, 15) przy dwóch z nich (11 i 15) oddalonych o cztery slajdy.

## Uwagi

| ID | Ocena | Slajd | Co widać | Propozycja |
| --- | --- | --- | --- | --- |
| W4, A5 | ważne | 1 `tort`, 3 `zamowienie`, 6 `mail-teams` | Ta sama niebieska pigułka z białym pogrubionym tekstem na trzech z sześciu pierwszych kadrów; na 1 jest tytułem szkolenia, czyli wprost wzór „pigułka jako jedyny element” z rubryki. | Zostaw pigułkę jako dymek prośby na 3 i 6 (tam jest znaczeniem: to pisze człowiek), a na 1 postaw tytuł tekstem 120 px na gradiencie, bez tła. |
| W4 | ważne | 5 `koszt`, 7 `przestrzen`, 13 `zostac` | Kadry animacji mają płaski granat bez gradientu światła, cieńszy krój niż talia i wyśrodkowane zdanie na pustym tle (5, 7); 5 i 7 na kontaktówce są bliźniakami. Podpis „schemat poglądowy” siedzi ok. 50 px od krawędzi, nie na marginesie talii. | Ujednolić kadr startowy klipów ze stylem talii (tło z gradientem, grubość 600, wyrównanie do lewej na marginesie 128 px), a kadry 5 i 7 rozróżnić pierwszym kształtem zamiast samego zdania. |
| W2, W3 | ważne | 13 `zostac` | Etykieta „dowód z maszynowym sprawdzeniem ★” zaczyna się w lewej górnej ćwiartce i przechodzi przez granicę do prawej; „mail do zespołu” i „liczby do raportu” startują na samej linii podziału, więc nie wiadomo, w której ćwiartce są. Legenda strzałki na dole wchodzi w strefę stopki obok „schemat poglądowy”, a macierz zaczyna się tuż pod górną krawędzią. | Każdą etykietę zmieścić w jej ćwiartce z odstępem od linii podziału; macierz zmniejszyć do marginesów 128 px, legendę strzałki przenieść nad oś albo usunąć. |
| W1, W3 | ważne | 14 `wygrywa-odpuszczam` | Dwie kolumny zwykłego tekstu, oba nagłówki w tym samym niebieskim, brak punktu skupienia; dolne 45% kadru puste. Po wyrazistej macierzy z 13 ten kadr wygląda jak notatka. | Nagłówki w mięcie i koralu (kadr porównania na to pozwala), większe pozycje 56 px rozłożone na całą wysokość, jedna rama wokół pozycji, która ma zostać w pamięci. |
| W5 | ważne | 4 `kubelki` | Dwie kursywy szeryfowe na jednym kadrze (tekst na karteczce po lewej i napis na torcie po prawej) plus karteczka w kolorze kredy: trzy sygnały akcentu naraz, kursywa przestaje znaczyć. | Tekst na karteczce zapisać zwykłym Interem (to „wejście”), a kursywę zostawić tylko na napisie na torcie (to „wynik”). |
| W4, A5 | ważne | 20 `cykl` (appendix) | Pięć kart z kolorowym paskiem po lewej i drobną etykietą numeru: dokładnie wzór generatora z rubryki i z pary `rama-matematyki` w teczce wzorców. Piąta karta wystaje ponad linię tytułu; „AI” i „myli” zostają same w ostatnim wierszu. | Schody jako oś z kropkami na siatce (jak oś czasu na 9), jedna rama na kroku „05 · 12”, bez pasków. |
| W6, W3 | ważne | 21 `zrodla` (appendix) | Tabela 26 px (na pół ekranu ok. 13 px) ściśnięta w górnych 55% kadru, z ciasnym interliniowaniem; wiersze zawijane w pierwszej kolumnie („(17 / mln i 76 tys. linii)”) rozjeżdżają się z kolumną „Typ”. Dół kadru pusty. | Rozłożyć tabelę na całą wysokość z większym odstępem między wierszami i tekstem 32 px, albo podzielić na dwa kadry. |
| W4 | uwaga | 6 `mail-teams` | Laptop i filiżanka na stoliku w kawiarni to najbardziej „bankowe” zdjęcie w talii; zdjęcie w ramce z zaokrąglonymi rogami odstaje od pozostałych, które są pełnokadrowe. | Rozważyć zrzut prawdziwego okna czatu (schemat w palecie) zamiast zdjęcia stockowego. |
| W2 | uwaga | 2 `czat-tort` | Gradient po lewej jest za słaby w środkowym pasie: pytanie stoi na tarcie z malinami i krawędzi szklanej półki, która przecina „zamówienie”. Na 960×540 nadal czytelne, ale niespokojne. | Mocniejsza zasłona atramentu w lewej połowie albo zdjęcie przesunięte tak, żeby tarta wypadła po prawej. |
| W3 | uwaga | 8 `prompt-spotkanie` | Pas pustki między listą (do ok. 55% wysokości) a puentą przy dolnej krawędzi; cztery kolory etykiet na jednym kadrze. | Puentę podnieść bliżej listy albo listę rozsunąć; kolorowanie etykiet zostawić tylko, jeśli to stały kod ramy w całym cyklu. |
| W5 | uwaga | 8, 11, 15 (`kartka`) | Trzy kartki w talii; 11 i 15 są cztery slajdy od siebie. Bez planu nie sprawdzę, czy to jedna kartka na akt. | Potwierdzić podział na akty; jeśli 11 i 15 są w jednym akcie, jedną z nich przenieść na granat. |
| W5 | uwaga | 12 `cwiczenie`, 15 `na-wynos` | Cyfry 1–4 w szeryfowej kursywie; na 12 jest do tego kursywa w puencie na dole: kursywa robi za numerację i traci rolę „jednej puenty”. Prawa połowa kadru 12 pusta. | Cyfry w Interze 600 w niebieskim jasnym; na 12 w prawej połowie np. miniatura czatu albo licznik trzech prób. |
| W1 | uwaga | 16 `wedka` | Ładna mapa, ale osierocone słowa („Chat”, „Tao”), a blok „debata” schodzi poniżej dolnego marginesu 128 px. | Węższe łamanie nazw i podniesienie dolnego bloku do marginesu. |
| W5 | uwaga | 17 `klamra` | Rama z kursywą plus zdanie w bursztynie obok: dwa sygnały „to ważne” w jednym rzędzie. | Zdanie „Jedno zadanie dziennie…” w mgle albo bieli, bursztyn zostaje tylko w narożnikach. |
| W6 | uwaga | 18 `sep-app` | Napis „Na pytania z sali” w stali na pustym granacie, słaby kontrast na pół ekranu. | Biel albo mgła; to kadr przejścia, ale ma być widoczny. |
| W6 | uwaga | 22 `autorzy-grafik` (appendix) | Tekst 26 px, czytelny na pół ekranu tylko z bliska; dół kadru pusty. | Jak 21: większy odstęp i 28–32 px. |

Pozycji blokujących brak: nic się nie nakłada, nic nie wychodzi poza kadr, żaden slajd główny nie jest nieczytelny na 960×540, nigdzie ten sam układ trzy razy z rzędu.

## Trzy kadry, które działają (nie psuć przy poprawkach)

1. **9 `riemann`**: zdjęcie tablicy żyje pod gradientem, cytat jest jedyną kursywą, oś czasu z kropkami prowadzi oko z góry na dół, a jedna liczba w mięcie jest punktem skupienia. Wzorcowe wykonanie lekcji z teczki.
2. **3 `zamowienie`**: czysty podział lewa i prawa (prośba człowieka, wynik), siatka uzasadniona schematem, jedna rama wokół całej struktury, etykiety w kolorze wyrównane do jednej linii.
3. **17 `klamra`**: trzy poziomy wielkości czytelne od razu (średni, wielki, kursywa w ramie), prawdziwe zdjęcie z ręką i nożem domyka scenę z kadru 1, tekst na spokojnej, przyciemnionej górze zdjęcia.

Mocne są też 10 `rama-matematyki` i 11 `jedna-rama`: tabela bez kart, jedna rama na puencie.

## Co zmienić najpierw

Ujednolicić kadry animacji ze stylem talii i poprawić macierz na 13, a potem zdjąć pigułkę z kadru 1 i przerobić 14 na prawdziwe porównanie; to cztery zmiany, po których talia ma jeden język od początku do końca.
