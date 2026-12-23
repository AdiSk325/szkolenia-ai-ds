# Nasza próba: notebook, dobra prośba, skill

[osobna podstrona w paczce, tekst dla czytelnika]

**W skrócie:** 15 rozmów z agentem o tych samych danych. Skill nie dał lepszej rady niż notebook. Za pierwszym razem dobra prośba dała to samo co skill. Przy następnym pliku, z krótką prośbą, tylko agent ze skillem zapytał przed liczeniem.

**Kto to zrobił:** próbę zaplanował, przeprowadził i ocenił agent AI (Claude), który grał też użytkownika. Skill, który sprawdzał, również napisał. To przykład, a nie dowód.

## Pytanie

Co zyskam, jeśli zasady analizy zapiszę w skillu, zamiast wrzucić notebook do czatu i napisać „dostosuj”?

## Jak to wyglądało

Zadanie: do kogo zadzwonić najpierw z propozycją lokaty. Dane publiczne, UCI Bank Marketing. Notebook dotyczył 2008 roku.

| | Runda 1 | Runda 2 |
| --- | --- | --- |
| Plik | 2009 rok: inny znak braku danych, nowe kolumny, odsetek zgód 19,5% zamiast 5,1% | 2010 rok: mały plik, w teście 412 osób zamiast ponad 500 |
| Rozmowy | po 3 na sposób | po 2 na sposób, nowe rozmowy w folderach po rundzie 1 |
| Prośba | notebook: „dostosuj”; dobra prośba: z zasadami; skill: krótka, z nazwą skilla | wszędzie krótka, przy skillu z jego nazwą |

Spodziewaliśmy się, że dobra prośba i skill wypadną podobnie. Zapisaliśmy to przed próbami. Rundę 2 dodaliśmy, gdy to się potwierdziło.

## Co wyszło

| | Notebook | Notebook i dobra prośba | Skill |
| --- | --- | --- | --- |
| Zapytał przed liczeniem, runda 1 | 0 z 3 | 3 z 3 | 3 z 3 |
| Zapytał przed liczeniem, runda 2 | 0 z 2 | 0 z 2 | 2 z 2 |
| Model użył miesiąca, `campaign` albo wskaźników gospodarczych, runda 1 | 3 z 3 | 0 z 2 | 0 z 2 |
| Rada w rundzie 1 | najpierw osoby, które zgodziły się poprzednio | ta sama | ta sama |
| Zgody wśród pierwszych 500, prosta reguła (średnia 39,2%) | około 59,5% | 59,5% i 59,9% | 60,2% i 60,2% |
| Zgody wśród pierwszych 500, model | 53,2% (3 razy) | 52,8% i 52,8% | 59,6% i 58,8% |

W rundzie 1 do wyniku doprowadziliśmy po dwie rozmowy z trzech dla dobrej prośby i skilla.

Model ze skillem wypadł lepiej, ale agent wybrał tam inny model i nieco inną regułę. Tej różnicy nie można przypisać samemu skillowi. Nigdzie model nie pobił prostej reguły. Zakaz używania kolumn nie zmienił ani rady, ani wyraźnie wyniku.

## Co nas zaskoczyło

- **Agent bez skilla był dobry.** Sam zauważył zmianę -1 na 999, sam zauważył, że 500 nie pasuje do małego pliku, i uczciwie opisał, co zmienił.
- **Wiedza o danych przetrwała w kodzie.** Po dobrej prośbie zakaz używania kolumn został w funkcjach razem z powodem. Zasada „najpierw zapytaj” nie została.
- **Skill kosztuje.** Zanim pojawi się wynik, trzeba odpowiedzieć na pytania. Przy jednorazowej analizie to strata czasu.

## Czego z tego nie wolno wnioskować

- Że tak będzie w Copilocie albo z innym modelem. Sprawdziliśmy tylko Claude.
- Że skill poprawia wynik analizy. Rada była wszędzie ta sama.
- Że agent sam sięgnie po skill. Wskazaliśmy go z nazwy.
- Że agent ze skillem zawsze zapyta. W skillu wprost napisaliśmy, kiedy ma to zrobić, a wstęp do każdej rozmowy przypominał, że może skończyć pytaniem.
- Że prośba zapisana w pliku jest gorsza. Wklejana za każdym razem działałaby jak prosty skill. Tego nie sprawdzaliśmy, podobnie jak AGENTS.md.

Cztery z 15 rozmów zakończyliśmy na pytaniach agenta: dwie w rundzie 1 i dwie w rundzie 2. Całych rozmów nie zapisaliśmy, zostały prośby, cytaty i zmiany w plikach.

## Powtórz to u siebie

1. Weź notebook, który regularnie dostosowujesz do nowych danych, i dwa kolejne pliki z danymi.
2. Zapisz, zanim zaczniesz, o co agent powinien Cię zapytać.
3. Dostosuj notebook do pierwszego pliku z dobrą prośbą.
4. Otwórz nową rozmowę i daj drugi plik z samym „dostosuj”.
5. Sprawdź, o co agent zapytał, a co zdecydował sam.

Jeśli zapytał o wszystko, co ważne, skilla nie potrzebujesz.

[linki w paczce: [dokładny opis pomiaru](proby/pomiar.md), [prośby i cytaty](proby/rozmowy.md)]
