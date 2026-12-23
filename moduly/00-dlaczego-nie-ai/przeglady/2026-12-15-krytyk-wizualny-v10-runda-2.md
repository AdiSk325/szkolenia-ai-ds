# Krytyk wizualny: moduł 00, talia v10, runda 2

Data: 15.12.2026. Materiał: `slajdy/v10/kontrola/` (kontaktówka, 22 zrzuty 1920×1080, `kontrola-obrazu.md`, `uklady.json`; zrzuty z 15.12.2026 07:14, nowsze od `prezentacja-v10.html` z 07:14:27). Wzorzec: `docs/styl-wizualny.md`, `docs/wzorce/README.md`. Każdy slajd główny oglądany w pełnej wielkości i po zmniejszeniu do 960×540. Konspektu, planu i notatek nie czytałem. Punkt odniesienia: raport rundy 1 (`2026-12-15-krytyk-wizualny-v10.md`).

## Werdykt

Talia ma teraz czysty rytm (zdjęcie, siatka, animacja, kartka) bez pustych list w środku i z kartką najwyżej raz na akt; zostały drobne kolizje na dwóch schematach (12, 14) i margines kadru animacji 7, żadna nie blokuje. **Ocena: 8/10** (runda 1: 7/10).

## Co się zmieniło od rundy 1

| Uwaga z rundy 1 | Stan |
| --- | --- |
| W4, 5. `koszt`: obraz z generatora | rozwiązane: styl dopuszcza teraz obraz z generatora jako pokazany wynik pracy z AI z podpisem; kadr tak go podpisuje |
| W3, 11. `cwiczenie`: pusta prawa połowa | rozwiązane: po prawej karta „nowa rozmowa” z czterema kubełkami w kolorach kodu |
| W3/W1, dawny 13. `wygrywa-odpuszczam` | rozwiązane w części głównej (kadr przeniesiony do appendixu jako 17); w appendixie bez zmian, patrz niżej |
| W3, 8. `prompt-spotkanie`: pusty dół kartki | częściowo: wiersze rozłożone na wysokość, kadr na granacie; tytuł dalej jako drobna etykieta |
| W5, kartka trzy razy | rozwiązane: kartka na 10 i 13 |
| W2/W3, 4. `komunikacja` | częściowo: źródło w jednym wierszu; strzałki dalej ciasno przy tekście |
| W2, 12. `zostac` | nierozwiązane |
| W3, 7. `przestrzen` | nierozwiązane |
| W2, 14. `wedka` (w rundzie 1: 15) | nierozwiązane |
| W1, 15. `klamra` (w rundzie 1: 16) | rozwiązane: kursywa w osobnym wierszu, „Jedno zadanie dziennie…” niżej i mniejsze |
| W5, 9. `riemann` | nierozwiązane |
| W3, 18; W4, 20; W6, 21–22 (appendix) | bez zmian |

## Całość (kontaktówka)

- **A5:** 15 slajdów głównych, automat liczy 13 układów; na obrazie widzę około 12 różnych kompozycji. Po czterech slajdach nie da się przewidzieć następnych. Motyw „cztery kolorowe etykiety kubełków w pionie” wraca na 3, 8, 10, 11 i 13; to celowy kod, ale 8, 11 i 13 (w odstępie pięciu slajdów) wyglądają jak ta sama lista z kolorowymi nagłówkami w innej oprawie.
- **Rytm:** zdjęcie (1, 2, 6, 9, 15), siatka (3, 4, 7, 12, 14), kartka (10, 13), granat bez siatki (8, 11), kadr animacji z kartą i obrazem (5). Nie ma już odcinka „pusty granat, schemat, pusty granat”. Zdjęcia otwierają i zamykają talię.
- **W4:** jeden język obrazu: prawdziwe zdjęcia z gradientem plus proste kształty na siatce; obraz z generatora na 5 podpisany zgodnie z wyjątkiem w stylu. Wyjątek w appendixie: karty z kolorowym paskiem na 20.
- **W5:** ramy na 10, 13, 14 (i 18 w appendixie), zawsze jedna na kadr; kursywa na 1, 9, 10, 14, 15, zawsze jedna. Kartka dwa razy. Akcent rzadki, ale ramy zagęszczają się na końcu (13 i 14 sąsiadują), a na kartce rama jest niebieska, na granacie bursztynowa.
- **Kod kubełków** spójny na 3, 7, 8, 10, 11, 13 i 18.

## Uwagi

| ID | Ocena | Slajd | Co widać | Propozycja |
| --- | --- | --- | --- | --- |
| W2 | ważne | 12. `zostac` | „odpuść” stoi tuż przy osi pionowej (litera „o” ok. 5 px od linii), a pole „odpuść” zaczyna się na wysokości grota osi i go przykrywa; „schemat poglądowy” wciśnięty tuż pod „łatwo sprawdzić →”, dwa podpisy stalą sklejają się w prawym dolnym rogu; strzałka „↑” przy „drogi błąd” dubluje grot osi. | Odsunąć pola od osi o ~24 px i zacząć je poniżej grota; „łatwo sprawdzić” przenieść na koniec osi X, żeby podpis D5 miał własny wiersz; usunąć „↑” z etykiety. |
| W2 | uwaga | 14. `wedka` | Promienie mapy krzyżują się za kursywą „Twoje zadanie” wewnątrz ramy; „Copilot / Chat” i „Terence / Tao” łamią się po jednym słowie; koniec promienia dotyka etykiety „wywiad”. | Zaczynać promienie na krawędzi ramy; poszerzyć pola tekstu albo skrócić nazwy, żeby nie było sierot; skrócić promienie o ~24 px przed etykietą. |
| W3 | uwaga | 7. `przestrzen` | Karta „prośba” i pasek „czy AI wie…” zaczynają się ~60–70 px od lewej i od góry (margines 128 px nie trzymany); „kontekst” na innej linii bazowej niż tekst obok. | Przesunąć elementy do marginesu 128 px i wyrównać etykietę do linii bazowej (poprawka w scenie Manim). |
| W3 | uwaga | 5. `koszt` | Karta zamówienia zaczyna się ~56 px od lewej krawędzi, inaczej niż reszta talii; podpis „schemat poglądowy” na kadrze z obrazem, nie ze schematem. | Karta i obraz na marginesie 128 px; „schemat poglądowy” usunąć albo zostawić tylko „obraz z generatora AI”. |
| W5 | uwaga | 9. `riemann` | Trzy kolory znaczeniowe naraz (mięta na „76 tys.”, bursztyn na kropce, niebieski jasny w puencie); szary pas ściany u góry (~140 px) wygląda jak błąd kadrowania. | Jeden kolor uzupełniający (mięta); kadrować zdjęcie bez pasa ściany. |
| W1 / A5 | uwaga | 8. `prompt-spotkanie` | Tytuł jako drobna niebieska etykieta nad listą (wzór „etykieta nad tekstem”, powtórzony na 13 i 17); kadr bez obrazu wygląda jak 11 i 13 w innej oprawie. | Tytuł-zdanie 56–64 px zamiast etykiety albo prompt w dymku czatu (wzorzec „na wynos” w oknie rozmowy), żeby odróżnić kadr od 13. |
| W5 | uwaga | 10, 13 (kartka) i 14 | Rama na kartce niebieska, na granacie bursztynowa; styl opisuje tylko bursztyn. Ramy na trzech z sześciu ostatnich kadrów (10, 13, 14), 13 i 14 obok siebie. | Dopisać kolor ramy na kartce do `docs/styl-wizualny.md` albo użyć ciemnego bursztynu `#9A5B00`; rozważyć zdjęcie ramy z 13 albo 14. |
| W3 | uwaga | 13. `na-wynos` | Blok kończy się na ~73% wysokości, dolna ćwierć pusta; rama wokół „gotowe, gdy ___.” rozpycha ostatni wiersz, więc odstępy między wierszami nierówne. | Przesunąć blok niżej o ~80 px i dać ramie zapas w odstępie, żeby wiersze miały równy rytm. |
| W2 | uwaga | 15. `klamra` | „Jedno zadanie dziennie. Trzy próby.” w mgle wchodzi na krawędź blatu tortu (jaśniejsza, ruchliwa część zdjęcia); na 960×540 czytelne, ale słabsze niż reszta tekstu. | Wydłużyć gradient w dół o ~60 px albo podnieść ten wiersz bliżej kursywy. |
| W2 | uwaga | 4. `komunikacja` | Strzałki stoją 10–20 px od „Poproszę” i „tort”, odstępy kolumn nierówne; „na” zostaje na końcu wiersza w ostatniej kolumnie. | Wyrównać kolumny do siatki czterech równych pól; przenieść „na” do następnego wiersza. |
| W3 / W1 | uwaga | 17. `wygrywa-odpuszczam` (appendix) | Drobna etykieta zamiast tytułu, dwie listy w górnych 60%, dolna część pusta. | Tytuł-zdanie i wyśrodkowanie bloku w pionie, jeśli slajd ma być pokazywany. |
| W3 | uwaga | 18. `rama-matematyki` (appendix) | Etykieta „zasady” w ramie ~16 px niżej niż trzy pozostałe; dolne 40% puste. | Wyrównać etykiety do jednej linii, blok do środka pionu. |
| W4 | uwaga | 20. `cykl` (appendix) | Pięć kart z kolorowym paskiem po lewej i małym numerem: wzór generatora z rubryki; „zespół z / AI” łamie się nierówno. | Schody jako linie na siatce, rama na ostatnim stopniu zamiast bursztynowego paska. |
| W6 | uwaga | 21, 22 (appendix) | Tekst 28–30 px, gęste tabele; na pół ekranu do przeczytania z trudem. Dla appendixu akceptowalne. | Bez zmian albo podział „Źródła” na dwa slajdy, jeśli mają być pokazywane. |

Blokujących nie ma: nic nie wychodzi poza kadr, nie ma trzech takich samych układów z rzędu, tekst główny jest czytelny na 960×540.

## Trzy kadry, które działają

1. **1. `tort`:** prawdziwe, apetyczne zdjęcie po lewej, kursywa kredą na gradiencie po prawej, jeden punkt skupienia. Nie dokładać etykiet.
2. **10. `jedna-rama`:** kartka z czystą tabelą i jedną ramą wokół puenty z jedną kursywą. Akcent dokładnie według stylu; nie dokładać koloru.
3. **15. `klamra`:** teraz trzy wyraźne poziomy (zdanie, wielkie zdanie, kursywa) nad prawdziwym zdjęciem, które wraca do tortu z otwarcia. Nie dokładać ramy.

Wyróżnienie: 11. `cwiczenie` po poprawce ma kroki po lewej i materiał po prawej, czyli wzorzec „ćwiczenie” w czystej postaci; 3. `zamowienie` dalej ustawia kod kolorów na resztę talii.

## Co zmienić najpierw

Rozsunąć schemat 12 (oś, pola, dwa podpisy w rogu), bo to ostatnia kolizja na slajdzie głównym; przy tej samej okazji promienie na 14 i margines kadru 7.

Poza zakresem: brak.
