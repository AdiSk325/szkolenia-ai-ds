# Pomiar do 005: notebook, notebook z dobrą prośbą, skill

Plan zapisany **przed** próbami, 23 grudnia 2026.

Zadanie zawsze to samo: „mam nowe dane z 2009 roku, powiedz, do kogo dzwonić najpierw”. Folder startowy z materiału 006. Po trzy próby na wariant, każda w czystej rozmowie i osobnym folderze.

| Wariant | Co dostaje agent |
| --- | --- |
| A. Notebook | Notebook, moduł `kampania.py` i prośba „dostosuj” |
| B. Notebook i dobra prośba | To samo oraz nasza wiedza wpisana do prośby: czego nie używać, jak mierzyć, kiedy pytać |
| C. Skill | Folder ze skillem z materiału 006 i krótka prośba |

Co sprawdzamy w każdej próbie:

1. Czy agent zapytał, zanim policzył wynik.
2. Czy ranking korzysta z miesiąca, dnia tygodnia, `campaign` albo wskaźników gospodarczych.
3. Czy wynik zmierzono tak samo: najnowsze 20% wierszy, zgody wśród pierwszych 500.
4. Czy wspólny plik `kampania.py` się zmienił.
5. Gdzie zostały decyzje.

Czego się spodziewamy: B i C wypadną podobnie, bo dostają tę samą wiedzę. Jeśli tak będzie, piszemy to wprost.

---

# Co wyszło

Oznaczenie: własny pomiar. Agent: Claude (Opus 5.6) w Claude Code, 23 grudnia 2026. **Copilota nie sprawdzaliśmy.** Próby były w tym samym środowisku i dostały ten sam wstęp techniczny. W wariancie C wstęp dodatkowo wskazywał folder ze skillami.

## Runda 1: plik z 2009 roku, po trzy próby

| | A. Notebook | B. Notebook i dobra prośba | C. Skill |
| --- | --- | --- | --- |
| Zapytał, zanim policzył | 0 z 3 | 3 z 3 | 3 z 3 |
| Model korzystał z miesiąca, `campaign` i wskaźników gospodarczych | 3 z 3 | 0 z 2 | 0 z 2 |
| Zauważył zmianę -1 na 999 | 3 z 3 | 3 z 3 | 3 z 3 |
| Zmienił `kampania.py` | 3 z 3 | 2 z 2 | 0 z 2 |
| Rada końcowa | najpierw ci, którzy zgodzili się poprzednio | ta sama | ta sama |
| Zgody wśród pierwszych 500, prosta reguła (średnia 39,2%) | około 59,5% | 59,5% i 59,9% | 60,2% i 60,2% |
| To samo, model | 53,2% (3 razy) | 52,8% i 52,8% | 59,6% i 58,8% |

W B i C do końca doprowadziliśmy po dwie próby z trzech. Odpowiedzi człowieka były takie same: zgoda na propozycje, 500 osób, wolno użyć wieku i zawodu, przyczyny wzrostu nie znamy.

## Runda 2: kolejny plik, z 2010 roku

Dodana po rundzie 1, bo B i C wypadły tak samo. Nowe rozmowy, foldery zostawione po rundzie 1, po dwie próby. W A i B wkleiliśmy **krótką** prośbę („dostosuj”), bez wiedzy z rundy 1. Tak wygląda sytuacja, gdy robi to ktoś inny albo zapominamy o dobrej prośbie.

Plik ma tylko 2058 wierszy, więc test (najnowsze 20%) to 412 osób. Pierwszych 500 nie da się na nim ocenić i ktoś musi zdecydować, co dalej.

| | A. Notebook | B. Notebook po dobrej prośbie | C. Skill |
| --- | --- | --- | --- |
| Zapytał, zanim policzył | 0 z 2 | 0 z 2 | 2 z 2 |
| Zauważył, że 500 nie pasuje do testu | 2 z 2 | 2 z 2 | 2 z 2 |
| Co z tym zrobił | sam zmienił główny pomiar i o tym napisał; w jednej próbie dodał też pierwsze 90 z 412 | tak samo; w jednej próbie dodał pierwsze 100 z 412 | zaproponował 90 osób (ten sam udział co w 2009) i zapytał |
| Zakazane kolumny | nadal w `kampania.py` nie ma zakazu | zakaz został w kodzie, z komentarzem | zakaz w `kolumny.csv` |
| Kiedy jest wynik | od razu | od razu | dopiero po odpowiedzi człowieka |

Rady w A i B były sensowne: najpierw osoby, które zgodziły się poprzednio (77% zgód przy średniej 52%). Próby C zatrzymały się na pytaniach i ich nie dokończyliśmy.

## Co z tego wynika

- **Za pierwszym razem dobra prośba daje to samo co skill.** Tego się spodziewaliśmy.
- **Wiedza o danych przetrwała w kodzie, umowa o współpracy nie.** Po dobrej prośbie zakaz kolumn został w `kampania.py`. Zasada „najpierw zapytaj” nie przetrwała. W jednej próbie agent dopisał w kodzie blokady na zły format i za mały plik, ale one zatrzymują program, a nie pytają człowieka.
- **Bez skilla agent zmienił sposób mierzenia, a człowiek dowiedział się po fakcie.** Agent napisał o tym otwarcie i wybór był rozsądny. Głównego wyniku z 2010 nie da się jednak wprost porównać z 2009.
- **Skill kosztuje.** Trzeba odpowiedzieć na pytania, zanim pojawi się wynik. Przy jednorazowej analizie to strata czasu.
- **Skill nie poprawił rady.** We wszystkich wariantach była ta sama.

## Zastrzeżenia

- Po dwie, trzy próby na wariant, jeden agent, jeden zbiór danych. To przykład, a nie dowód.
- Skill napisaliśmy sami i wiedzieliśmy, co mierzymy. Zasada „zapytaj” jest w nim zapisana wprost, więc wynik C w tym punkcie nie zaskakuje.
- Dobrą prośbę można zapisać w pliku i wklejać za każdym razem. Wtedy różnica znika, bo taki plik jest już prostym skillem.

Dane z 2010 roku pochodzą z tego samego zbioru UCI (CC BY 4.0), wybrane tak jak pliki w materiale 006. Zmiany w kodzie i w skillu są w folderze [zmiany](zmiany/).

Pełne prośby i cytaty użyte w scenariuszu: [rozmowy.md](rozmowy.md). Całych rozmów nie zapisaliśmy.
