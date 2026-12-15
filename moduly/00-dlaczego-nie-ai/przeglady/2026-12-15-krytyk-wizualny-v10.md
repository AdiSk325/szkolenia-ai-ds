# Krytyk wizualny: moduł 00, talia v10

Data: 15.12.2026. Materiał: `slajdy/v10/kontrola/` (kontaktówka, 22 zrzuty 1920×1080, `kontrola-obrazu.md`, `uklady.json`; zrzuty z 15.12.2026 07:07, nowsze od `prezentacja-v10.html`). Wzorzec: `docs/styl-wizualny.md`, `docs/wzorce/README.md`. Każdy slajd główny oglądany w pełnej wielkości i po zmniejszeniu do 960×540. Konspektu, planu i notatek nie czytałem.

## Werdykt

Talia wygląda na zaprojektowaną: ma rytm (zdjęcie, siatka, kartka, animacja), jeden kod kolorów kubełków i rzadki akcent, ale trzy kadry w środku (11, 13, 8) to lista na pustym tle, a dwa schematy mają drobne kolizje. **Ocena: 7/10.**

## Całość (kontaktówka)

- **A5:** po czterech slajdach nie da się przewidzieć następnych: zdjęcie z kursywą, zdjęcie z pytaniem na gradiencie, dymek z tabelą, schemat w czterech kolumnach. Automat liczy 14 układów na 16 slajdów głównych; na obrazie widzę około 11 różnych kompozycji (8, 10 i 14 to ta sama „kartka z tabelą etykieta–wartość”, 11 i 13 to ta sama „lista na pustym granacie”).
- **Rytm:** zdjęcie (1, 2, 6, 9, 16), siatka (3, 4, 7, 12, 15), kartka (8, 10, 14), pusty granat (11, 13). Zdjęcia otwierają i zamykają talię, co trzyma klamrę. Najsłabszy odcinek to 11–14: pusty granat, schemat, pusty granat, kartka, wszystko bez obrazu.
- **W4:** jeden język obrazu: prawdziwe zdjęcia z gradientem z lewej albo z góry plus proste kształty na siatce. Wyjątek: obraz z generatora na slajdzie 5 (poniżej).
- **W5:** rama na 10, 14, 15 (i 18 w appendixie), zawsze jedna na kadr; kursywa na 1, 9, 10, 15, 16, zawsze jedna. Akcent jest rzadki i znaczący. Kartka trzy razy (8, 10, 14), z czego dwie w odstępie jednego slajdu.
- **Kod kubełków:** kontekst niebieski jasny, forma biel/granat, zasady koral, oczekiwanie bursztyn zgadzają się na 3, 7, 8, 10, 14 i 18. To duża poprawa wobec v9.

## Uwagi

| ID | Ocena | Slajd | Co widać | Propozycja |
| --- | --- | --- | --- | --- |
| W4 | ważne | 5. `koszt` | Obraz z generatora (zielony tort z dinozaurem) obok prawdziwych zdjęć; podpisany „obraz z generatora AI”, fotorealistyczny, więc nie razi, ale łamie zasadę „bez obrazów generowanych przez AI” ze stylu. | Decyzja trenera: jeśli obraz jest dowodem (wynik AI), zostawić z podpisem i dopisać wyjątek do `docs/styl-wizualny.md`; jeśli nie, zastąpić schematem kartki zamówienia bez zdjęcia. |
| W2 | ważne | 12. `zostac` | Słowo „odpuść” stoi na grocie osi pionowej (litera „o” dotyka linii); „schemat poglądowy” wciśnięty tuż pod „łatwo sprawdzić →”, dwa podpisy stalą sklejają się w prawym dolnym rogu. | Odsunąć etykietę „odpuść” o ~24 px w prawo od osi; podnieść oś X albo przenieść „łatwo sprawdzić” pod koniec osi, żeby podpis D5 miał własny wiersz. |
| W3 | ważne | 11. `cwiczenie` | Trzy krótkie kroki w lewej 45% kadru, prawa połowa pusta; zdanie-tytuł mały, brak materiału do pracy. Na pół ekranu wygląda jak domyślny slajd z listą. | Wzorzec „ćwiczenie”: kroki po lewej, po prawej materiał (zarys okna czatu z jednym zdaniem i czterema pustymi kubełkami w kolorach kodu). |
| W3 / W1 | ważne | 13. `wygrywa-odpuszczam` | Dwie listy po cztery wiersze w górnych 65% kadru, dolna trzecia pusta; tytuł jako drobna niebieska etykieta nad treścią (wzór „etykieta nad tekstem”). Brak punktu skupienia: obie kolumny mają tę samą wagę. | Wyśrodkować blok pionowo, dać tytuł-zdanie w 56–64 px zamiast etykiety i jedno słowo-puentę; rozważyć połączenie z kadrem 12, który pokazuje to samo rozróżnienie. |
| W3 | uwaga | 8. `prompt-spotkanie` | Cztery wiersze w górnej połowie, potem ~40% pustej kartki, puenta przyklejona do dołu. Kadr wygląda na niedokończony. | Rozłożyć: cztery wiersze bliżej środka z większym interlinią albo prompt w ramce-kartce i puenta tuż pod nim. |
| W5 | uwaga | 8, 10, 14 | Kartka trzy razy, w tym 8 i 10 w odstępie jednego slajdu; 10 i 14 to ta sama kompozycja „etykieta–wartość na kremowym tle”. Kremowa karta na 5 dokłada czwarty kremowy akcent. | Zostawić kartkę na 10 (teza) i 14 (na wynos); 8 przenieść na granat (np. wzorzec „na wynos” w dymku czatu). |
| W2 / W3 | uwaga | 4. `komunikacja` | Strzałki stoją tuż przy „Poproszę” i „tort”, kolumny mają nierówne odstępy; „„Sto / lat”” łamie się w środku cytatu; pas między schematem a puentą pusty. Stopka źródła w dwóch wierszach 24–26 px. | Wyrównać kolumny do siatki 4×, zawęzić tekst w ostatniej kolumnie albo poszerzyć ją, żeby cytat nie pękał; skrócić podpis źródła do jednego wiersza. |
| W3 | uwaga | 7. `przestrzen` | Ramka „prośba” zaczyna się ~70 px od góry i od lewej (margines 128 px nie trzymany); etykieta „kontekst” na innej linii bazowej niż tekst obok. | Przesunąć ramkę do marginesu 128 px i wyrównać etykietę do linii bazowej tekstu (to kadr animacji, poprawka w scenie Manim). |
| W2 | uwaga | 15. `wedka` | Promienie mapy przechodzą przez kursywę „Twoje zadanie” wewnątrz ramy; „Copilot / Chat” i „Terence / Tao” łamią się po jednym słowie. | Zaczynać linie na krawędzi ramy, nie w środku; poszerzyć pola tekstu albo skrócić nazwy, żeby nie było sierot. |
| W1 | uwaga | 16. `klamra` | „Jedno zadanie dziennie. Trzy próby.” stoi w jednej linii z kursywą, jak dopisek; dwa style obok siebie rozmywają, co jest puentą. Ostrze noża wchodzi w koniec tej linii. | Kursywa sama w swoim wierszu; „Jedno zadanie dziennie…” niżej, mniejsze, po lewej, na spokojnej części zdjęcia. |
| W5 | uwaga | 9. `riemann` | Trzy kolory znaczeniowe naraz (mięta na „76 tys.”, bursztyn na kropce, niebieski jasny w puencie); zdjęcie tablicy przyciemnione prawie do jednolitego granatu, z jaśniejszym szarym pasem ściany u góry (~140 px), który wygląda jak błąd kadrowania. | Jeden kolor uzupełniający (mięta); kadrować zdjęcie bez pasa ściany i zostawić tablicę jaśniejszą po prawej stronie, gradient tylko pod tekstem. |
| W6 | uwaga | 21, 22 (appendix) | Tekst 28–30 px, tabele gęste; na pół ekranu do przeczytania z trudem. Dla appendixu akceptowalne. | Bez zmian albo podział „Źródła” na dwa slajdy, jeśli mają być pokazywane. |
| W4 | uwaga | 20. `cykl` (appendix) | Pięć kart z kolorowym paskiem po lewej i małą etykietą numeru: wzór generatora z listy rubryki; „z / AI” i „Gdzie się / myli” łamią się nierówno. | Schody bez kart: pięć stopni jako linie na siatce, rama na ostatnim stopniu zamiast bursztynowego paska. |
| W3 | uwaga | 18. `rama-matematyki` (appendix) | Etykieta „zasady” wewnątrz ramy jest ~16 px niżej niż pozostałe trzy etykiety; dolne 40% kadru puste. | Wyrównać etykiety do jednej linii (rama poza przepływem), blok przesunąć do środka pionu. |

Blokujących nie ma: nic nie wychodzi poza kadr, nie ma trzech takich samych układów z rzędu, tekst główny jest czytelny na 960×540.

## Trzy kadry, które działają

1. **1. `tort`:** prawdziwe, apetyczne zdjęcie żyje po lewej, kursywa kredą na gradiencie po prawej, jeden punkt skupienia. Wzór otwarcia; nie dokładać etykiet.
2. **3. `zamowienie`:** chaotyczny dymek myśli kontra niebieska pigułka „Poproszę tort.” i porządek czterech kubełków po prawej. Kontrast chaosu i porządku widać bez czytania; kolory kubełków ustawiają kod na resztę talii.
3. **10. `jedna-rama`:** kartka z czystą tabelą i jedną ramą wokół puenty z jedną kursywą. Akcent użyty dokładnie tak, jak opisuje styl. Nie dokładać koloru ani drugiej ramy.

Wyróżnienie: 2. `czat-tort` i 6. `mail-teams` poprawnie realizują wzorzec „zdjęcie żyje po prawej, tekst na gradiencie po lewej”.

## Co zmienić najpierw

Dać obraz i punkt skupienia kadrom 11 i 13 (oraz rozluźnić 8), bo to jedyne miejsca, w których talia wraca do domyślnej listy na pustym tle; drobne kolizje na 12 i 15 poprawić przy tej samej okazji.

Poza zakresem: kadry 12 i 13 pokazują to samo rozróżnienie (zostań/odpuść) dwa razy z rzędu.
