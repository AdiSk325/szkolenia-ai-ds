# Folder startowy: kampania telefoniczna banku

Bank dzwonił do klientów i proponował lokatę. Notebook układa kolejność telefonów: do kogo zadzwonić najpierw, skoro zespół zdąży obdzwonić tylko 500 osób.

| Plik | Co zawiera |
| --- | --- |
| `analiza_kampanii.ipynb` | Analiza kampanii z 2008 roku |
| `kampania.py` | Funkcje używane w notebooku |
| `dane/kampania_2008.csv` | 27 729 telefonów, maj–grudzień 2008 |
| `dane/kampania_2009.csv` | 11 440 telefonów, marzec–grudzień 2009. To są „nowe dane” |

Uruchomienie: `pip install -r requirements.txt`, potem otwórz notebook.

## Skąd są dane

Zbiór [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing), UCI Machine Learning Repository, S. Moro, P. Rita, P. Cortez, [licencja CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Dane są publiczne i nie pozwalają rozpoznać klientów.

**Co zmieniliśmy:** z dwóch plików zbioru wybraliśmy wiersze z 2008 roku (`bank-full.csv`) i z 2009 roku (`bank-additional-full.csv`). Rok odtworzyliśmy z kolejności miesięcy, bo pliki są ułożone według daty, ale jej nie zawierają. Wartości i kolumn nie zmienialiśmy. Limit 500 telefonów jest wymyślony na potrzeby ćwiczenia.
