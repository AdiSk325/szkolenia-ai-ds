# Do kogo dzwonić najpierw: kampania 2009

**Rekomendacja:** dzwoń najpierw do klientów, którzy zgodzili się w poprzedniej kampanii, potem do studentów i emerytów; model nie okazał się lepszy od tej prostej reguły.

| | Odsetek zgód |
| --- | --- |
| Wszyscy w teście (2288 najnowszych telefonów) | 39,2% |
| Pierwszych 500 według prostej reguły | 60,4% (302 zgody) |
| Pierwszych 500 z listy modelu | 59,0% (295 zgód) |

Reguła: 2 punkty za zgodę w poprzedniej kampanii (`poutcome` = `success`), 1 punkt za zawód student lub emeryt. Przy remisie decyduje kolejność w pliku. Model: regresja logistyczna. AUC obu: 0,61 (0,5 = kolejność przypadkowa). Różnica 7 zgód na 500 mieści się w przypadkowych wahaniach.

Na wcześniejszych telefonach (trzy sprawdziany na części uczącej) model wypadał lepiej od reguły: 8,4% wobec 6,4%, 10,2% wobec 8,8% i 30,2% wobec 24,6% zgód w pierwszej 500. Na najnowszych przewaga zniknęła.

## Kogo jest na liście najwięcej

Lista modelu; odsetek zgód pochodzi z części uczącej (średnia 14,5%), a nie z testu.

| Segment | Na liście 500 | Odsetek zgód |
| --- | --- | --- |
| Zgoda w poprzedniej kampanii | 346 | 44,4% (z 284 osób) |
| Studenci i emeryci bez takiej zgody | 123 | 28,0% (z 542 osób) |
| Pozostali | 31 | – |

## Decyzje człowieka

Odpowiedział użytkownik; „tak” oznacza zgodę na propozycję agenta.

- Plik z klientami, do których nie dzwoniono? Nie ma, robimy sprawdzian metody.
- Ile telefonów? 500.
- Nowe kolumny (`day_of_week` i pięć wskaźników gospodarczych)? Nieużywane: tak.
- `pdays` = 999 jako znak braku obok -1? Tak.
- Nowe wartości `education` bez łączenia w stare grupy, `poutcome` = `nonexistent` jako brak udziału w poprzedniej kampanii? Tak.
- `default` = `unknown` jako osobna wartość używana w rankingu? Tak.
- Dlaczego zgód jest 19,5%, a było 5,1%? Nie wiadomo.

## Czego ten wynik nie mówi

To sprawdzian na telefonach już wykonanych, a nie lista osób do obdzwonienia.

- Przyczyna wzrostu zgód z 5,1% do 19,5% jest nieznana. W teście jest ich 39,2%, a w części uczącej 14,5%. Nie zakładaj, że następna kampania też da około 60%.
- Względem 2008: brak salda (`balance`), inny podział wykształcenia, inny znak braku w `pdays`, nowa wartość `default` = `unknown`.
- Pierwszeństwo wynika z historii zgód, a nie z tego, czy telefon zmienił decyzję klienta.
- Zawód i wiek wpływają na kolejność. Czy wolno tak dobierać klientów, powinien potwierdzić zespół zgodności.
