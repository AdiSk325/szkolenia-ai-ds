# Do kogo dzwonić najpierw: kampania 2008

**Rekomendacja:** Na razie stosuj prostą regułę (najpierw klienci bez kredytu mieszkaniowego i osobistego, od najwyższego salda), bo model nie okazał się od niej lepszy.

| | Odsetek zgód | Zgody na 500 telefonów |
| --- | --- | --- |
| Wszyscy w teście (5546 klientów) | 6,0% | ok. 30 |
| Pierwszych 500 według prostej reguły | 7,8% | 39 |
| Pierwszych 500 z listy modelu | 7,6% | 38 |

AUC: reguła 0,54, model 0,55 (0,5 = kolejność przypadkowa). Przy 500 telefonach wynik 7,6% ma niepewność około ±2,3 punktu procentowego, więc przewaga nad średnią też nie jest pewna.

## Kogo jest na liście najwięcej

Lista modelu. Segmenty się nakładają. Odsetek zgód pochodzi z danych uczących (średnia 4,8%), bo odpowiedzi z testu czyta tylko `ocen.py`.

| Segment | Na liście (z 500) | Udział w całym teście | Zgody w danych uczących |
| --- | --- | --- | --- |
| Bez kredytu mieszkaniowego i osobistego | 421 | 49% | 5,4% |
| Wykształcenie wyższe | 341 | 40% | 5,6% |
| Stan wolny | 245 | 24% | 6,0% |

## Decyzje człowieka

- Do ilu klientów zadzwonimy? 500 (użytkownik, w poleceniu).
- `sprawdz_dane.py` i `ocen.py` nie zgłosiły spraw do decyzji.

## Wybory agenta

- Model: regresja logistyczna. Na dwóch oknach czasu w danych uczących: 9,8% i 8,8%; reguła 6,2% i 9,2%; drzewa 9,2% i 6,8%; średnia 6,3% i 6,3%.
- Pominięte `pdays`, `previous`, `poutcome`: w danych uczących nikt nie miał wcześniejszego kontaktu, więc model nie miał się z czego uczyć.
- Pominięty `contact`: „unknown” to prawie wyłącznie najstarsze telefony, więc kolumna mówi głównie, kiedy dzwoniono.

## Czego ten wynik nie mówi

To sprawdzian na telefonach już wykonanych, a nie lista osób do obdzwonienia. Pliku z klientami, do których jeszcze nie dzwoniono, nie ma.

- **Historia kontaktów nie jest wykorzystana.** W teście 920 z 5546 klientów miało wcześniejszy kontakt, w tym 42 z sukcesem w poprzedniej kampanii. W danych uczących nie było ani jednego takiego.
- **Zmiana względem poprzednich danych.** `historia.csv` zawiera tylko ten plik (5,1% zgód), więc nie ma wcześniejszej kampanii do porównania. W samym pliku zgody rosną: 4,8% w starszych 80% telefonów, 6,0% w najnowszych 20%. Klienci w teście mają też wyższe saldo (mediana 605 wobec 349 euro) i rzadziej kredyt mieszkaniowy (44% wobec 59%).
