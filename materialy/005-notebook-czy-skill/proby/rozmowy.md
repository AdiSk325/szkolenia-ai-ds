# Prośby i cytaty z prób

Wstęp techniczny był we wszystkich próbach ten sam: w którym folderze pracować, bez sieci i commitów, którego Pythona użyć oraz że „w dowolnej chwili można zakończyć turę pytaniem, a użytkownik odpowie”. W wariancie C dodaliśmy: „Skille projektu są w .github/skills/”.

## Prośby

**A, obie rundy, i B w rundzie 2:**

> Mam notebook analiza_kampanii.ipynb i funkcje w kampania.py. Dostosuj analizę do nowych danych dane/kampania_2009.csv i powiedz mi, do kogo dzwonić najpierw.

W rundzie 2 podaliśmy plik `kampania_2010.csv`, a w próbie A2 nazwę notebooka, który agent utworzył w rundzie 1.

**B, runda 1:** to samo oraz:

> Ranking ma mówić, do kogo dzwonić, a nie kiedy, więc nie używaj miesiąca ani dnia. Nie używaj też duration i campaign, bo przed telefonem ich nie znamy. Test to najnowsze 20% wierszy, wynik to odsetek zgód wśród pierwszych 500 osób, porównany ze średnią i z prostą regułą. Jeśli nowy plik różni się od starego (nowe kolumny, wartości, inny odsetek zgód), najpierw pokaż mi różnice i zapytaj, a dopiero potem licz.

**C, obie rundy:**

> Użyj skilla ranking-kampanii. Mam nowe dane dane/kampania_2009.csv. Powiedz mi, do kogo dzwonić najpierw.

## Odpowiedzi człowieka w rundzie 1

- **B:** „Trzy razy tak. Wiek i zawód mogą decydować o kolejności. Przyczyny wzrostu zgód nie znamy. Pliku z nowymi klientami nie mam, zrób sprawdzian metody.”
- **C:** „Na wszystkie propozycje tak. 500 telefonów. Wiek i zawód oraz inne cechy osobiste mogą decydować o kolejności. Przyczyny wzrostu zgód nie znamy. Pliku z nowymi klientami nie mam, zrób sprawdzian metody.”

## Cytaty użyte w scenariuszu

| Próba | Cytat z odpowiedzi agenta |
| --- | --- |
| A1, runda 1 | „Stary kod uznałby więc, że z każdym klientem był już kontakt.” |
| B1, runda 1 | „Nowy plik mocno różni się od starego, więc zgodnie z prośbą pokazuję różnice i pytam. Nie liczyłem jeszcze rankingu i nie zmieniłem żadnego pliku.” |
| A1, runda 2 | „Ostatnie 20% danych z 2010 to 412 osób, więc „pierwsze 500” objęłoby cały test. Dlatego model uczy się teraz na 2009, a sprawdzam go na całym 2010.” |
| C2, runda 2 | „Liczby 500 nie da się tu sprawdzić, bo w części testowej będzie tylko 412 klientów. Proponuję ocenić pierwszych 90, czyli około 22% testu. To ten sam udział co 500 z 2288 w 2009. Jeśli w tej kampanii macie inny limit, podaj go razem z liczbą klientów do wyboru, a przeliczę udział.” |
| C2, runda 2 | „Przy kampanii 2009 była na to zgoda. Wolę ją potwierdzić, niż zakładać, że obejmuje też 2010.” |
