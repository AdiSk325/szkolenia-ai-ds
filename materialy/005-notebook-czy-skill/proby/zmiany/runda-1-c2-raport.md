# Do kogo dzwonić najpierw: kampania 2009

**Rekomendacja:** najpierw dzwoń do klientów, którzy zgodzili się w poprzedniej kampanii, a wolne miejsca do 500 wypełnij emerytami, studentami i osobami od 60. roku życia.

| | Odsetek zgód |
| --- | --- |
| Wszyscy w teście (2288 telefonów) | 39,2% |
| Pierwszych 500 według prostej reguły | 60,2% (301 zgód) |
| Pierwszych 500 z listy modelu | 58,8% (294 zgody) |

Przy przypadkowej kolejności byłoby około 196 zgód na 500 telefonów. Model nie wypadł lepiej niż reguła. Różnica 7 zgód mieści się w przypadku, więc polecamy regułę, bo jest prostsza.

Na wcześniejszych telefonach (trzy sprawdziany w części uczącej) model wypadał lepiej od reguły o 1,0–4,6 punktu procentowego. Model i regułę ustalono przed obejrzeniem testu i potem ich nie zmieniano.

## Kogo jest na liście najwięcej

Odsetki zgód pochodzą ze starszych telefonów (część ucząca, średnia 14,5%), a nie z testu.

| Segment | Na liście reguły | Na liście modelu | Zgody w części uczącej |
| --- | --- | --- | --- |
| Zgodzili się w poprzedniej kampanii (`poutcome` = success) | 406 | 364 | 44,4% (284 klientów) |
| Pozostali emeryci, studenci i osoby 60+ | 94 | 136 | 28,1% (609 klientów) |

Reguła objęła wszystkich 406 klientów z pierwszego segmentu i 94 z 570 z drugiego. Wewnątrz segmentów kolejność jest losowa, ze stałym ziarnem. Obie listy mają 385 wspólnych klientów.

## Decyzje człowieka

Na wszystkie pytania odpowiedział użytkownik.

| Pytanie | Odpowiedź |
| --- | --- |
| Skąd wzrost zgód z 5,1% do 19,5%? | przyczyna nieznana |
| Czy cechy osobiste (m.in. wiek i zawód) mogą decydować o kolejności? | tak |
| Ile telefonów? | 500 |
| Czy użyć dnia tygodnia i pięciu wskaźników gospodarczych? | nie, mówią kiedy dzwoniono |
| Czy `pdays` = 999 to znak braku? | tak, obok -1; o kontakcie mówi `previous` |
| Nowe wartości `education` | zostają bez łączenia ze starymi grupami |
| `default` = unknown | osobna grupa |
| `poutcome` = nonexistent | nie było wcześniejszej kampanii |
| Czy jest plik z nowymi klientami? | nie, robimy sprawdzian metody |

## Czego ten wynik nie mówi

To sprawdzian na telefonach już wykonanych, a nie lista osób do obdzwonienia.

- **Poziom zgód może się nie powtórzyć.** Wzrósł z 5,1% (2008) do 19,5% (2009), a w samym 2009 z 14,5% w części uczącej do 39,2% w teście. Przyczyny nie znamy.
- **Zmienił się skład klientów.** Osoby ze zgodą z poprzedniej kampanii to 3% części uczącej i 18% testu. Jeśli w nowym pliku będzie ich mało, zysk będzie mniejszy. W trzech wcześniejszych sprawdzianach reguła dała 5,2% przy średniej 5,6%, 10,0% przy 8,3% oraz 29,2% przy 22,1%.
- **Lista opiera się także na wieku i zawodzie.** Zgodę na to wyraził użytkownik; zgodności z przepisami i zasadami banku nie sprawdzano.
- **Dane różnią się od 2008.** Nie ma `balance` i `day`, doszło sześć kolumn, zmienił się podział wykształcenia i znak braku w `pdays`. Model uczył się tylko na 2009.
