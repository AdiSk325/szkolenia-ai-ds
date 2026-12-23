# Do kogo dzwonić najpierw: kampania 2009 (sprawdzian metody)

**Rekomendacja:** najpierw dzwońcie do klientów, którzy zgodzili się w poprzedniej kampanii, potem do studentów, emerytów i osób w wieku 60+; model nie był lepszy od tej prostej reguły.

| | Odsetek zgód |
| --- | --- |
| Wszyscy w teście (2288) | 39,2% |
| Pierwszych 500 według prostej reguły | 59,8% |
| Pierwszych 500 z listy modelu | 59,0% |

Różnica między regułą a modelem to 4 osoby na 500, czyli tyle co nic. AUC modelu: 0,61, reguły: 0,60 (0,5 = kolejność przypadkowa). Model to regresja logistyczna, wybrana na danych uczących; drzewa nie dawały stałej przewagi.

## Kogo jest na liście najwięcej

Liczby klientów pochodzą z testu, a odsetki zgód z części uczącej (średnia 14,5%). Grupy na liście modelu częściowo się pokrywają.

| Grupa | Na liście reguły | Na liście modelu | Zgody w części uczącej |
| --- | --- | --- | --- |
| Zgodzili się w poprzedniej kampanii | 406 | 347 | 44,4% |
| Emeryci i osoby 60+ | w grupie 94 niżej | 235 | 30,0% |
| Studenci | w grupie 94 niżej | 38 | 26,1% |
| Studenci, emeryci i 60+ bez wcześniejszej zgody | 94 | nie liczono | 28,1% |

Kolejność grup nie wynika tylko z pory dzwonienia: w marcu, kwietniu, maju i czerwcu osobno najwięcej zgód było po wcześniejszej zgodzie, potem u studentów, emerytów i 60+, najmniej u pozostałych (w maju 33%, 11% i 8%).

## Decyzje człowieka

Odpowiadał użytkownik zlecający analizę, 2026-12-23.

- Czy jest plik klientów, do których jeszcze nie dzwoniono? Nie ma, zrobić sprawdzian metody.
- Do ilu klientów zdążymy zadzwonić? 500.
- Dlaczego zgód jest 19,5%, a było 5,1%? Nie wiadomo.
- Sześć nowych kolumn (dzień tygodnia i wskaźniki gospodarcze): pominąć.
- `pdays` = 999: nowy znak braku, znaczy „nie znamy liczby dni”.
- `poutcome` = `nonexistent`: nie było poprzedniej kampanii. `default` = `unknown`: osobna wartość. Nowe poziomy `education`: przyjęte bez łączenia z dawnymi.

## Czego ten wynik nie mówi

To sprawdzian na telefonach już wykonanych, a nie lista osób do obdzwonienia.

- **Zgody rosną w czasie, a przyczyny nie znamy.** W części uczącej zgodziło się 14,5%, w teście 39,2%. Wyniku 59% nie należy obiecywać w następnej kampanii.
- **W słabszym okresie zysk był mały.** Na wcześniejszych fragmentach danych uczących pierwszych 500 (z ok. 1830) dawało 6–9% zgód według reguły i 8–11% według modelu, przy średniej 6–8%.
- **Test nie był w pełni ślepy dla reguły.** Przed podziałem obejrzano odsetki zgód według grup w całym pliku. W części uczącej te grupy też wypadają lepiej, ale wynik reguły może być lekko zawyżony.
- **Zmiany względem 2008:** brakuje salda (`balance`) i dnia miesiąca (`day`), inaczej opisano wykształcenie, brak w `pdays` ma nowy znak, a zgód jest 19,5% zamiast 5,1%.
