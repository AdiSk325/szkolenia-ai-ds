# Do kogo dzwonić najpierw: kampania 2009

**Rekomendacja:** dzwoń najpierw do osób, które zgodziły się w poprzedniej kampanii, potem do emerytów, studentów oraz osób do 24 i od 60 lat; model nie dał lepszego wyniku niż ta reguła.

| | Odsetek zgód |
| --- | --- |
| Wszyscy w teście (2288) | 39,2% |
| Pierwszych 500 według prostej reguły | 60,2% (301 zgód) |
| Pierwszych 500 z listy (model) | 59,6% (298 zgód) |

Reguła i model (regresja logistyczna) zostały wybrane na danych uczących, przed oceną na teście. W obrębie grupy reguła ustawia klientów losowo. Różnica 3 zgód na 500 telefonów nie wskazuje lepszej metody. We wcześniejszych próbach na danych uczących model wypadał lepiej od reguły (7,0% do 5,8%, 10,0% do 9,2%, 34,0% do 28,7%), ale na teście tej przewagi nie było.

## Kogo jest na liście najwięcej

Liczba klientów pochodzi z listy modelu, a odsetek zgód z danych uczących (średnia: 14,5%). Grupy się nie pokrywają.

| Grupa | Na liście 500 | Zgody w danych uczących |
| --- | --- | --- |
| Zgoda w poprzedniej kampanii | 362 | 44% |
| Bez takiej zgody: emeryci, studenci, osoby do 24 i od 60 lat | 130 | 25% |
| Pozostali | 8 | – |

## Decyzje człowieka

Na wszystkie pytania odpowiedział użytkownik.

| Pytanie | Odpowiedź |
| --- | --- |
| Ile telefonów? | 500 |
| Czy wiek, zawód i inne cechy osobiste mogą decydować o kolejności? | Tak |
| Dlaczego zgód jest więcej niż w 2008? | Nie wiadomo |
| Czy pominąć `day_of_week`, `emp.var.rate`, `cons.price.idx`, `cons.conf.idx`, `euribor3m`, `nr.employed`? | Tak, wszystkie |
| Czy `pdays` = 999 to brak liczby dni? | Tak |
| Czy `poutcome` = „nonexistent” to brak wcześniejszej kampanii? | Tak |
| Czy `default` = „unknown” zostaje osobną wartością? | Tak |
| Czy przyjąć nowe nazwy w `education` bez łączenia? | Tak |
| Czy jest plik z nowymi klientami? | Nie, robimy sprawdzian metody |

## Czego ten wynik nie mówi

To sprawdzian na telefonach już wykonanych, a nie lista osób do obdzwonienia.

- **Poziom zgód się zmienia.** W danych uczących (marzec–czerwiec) było ich 14,5%, a w teście (czerwiec–grudzień) 39,2%. Nie zakładaj 60% w następnej kampanii.
- **Względem 2008 roku** zgód jest 19,5% zamiast 5,1%, a przyczyny nie znamy. Klientów z wcześniejszym kontaktem jest 32% zamiast 3%. Nie ma kolumn `balance` i `day`, a wykształcenie zapisano dokładniej.
- **Reguła korzysta z wieku i zawodu.** Użytkownik się na to zgodził, ale sprawdzian nie ocenia zgodności z przepisami ani zasadami banku.
- **Nie wiemy, czy telefon przekonał klienta.** Część osób mogła założyć lokatę i bez niego.
