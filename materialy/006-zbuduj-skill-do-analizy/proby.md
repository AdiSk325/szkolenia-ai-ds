# Nasze próby: to samo zadanie bez skilla i ze skillem

Data: 23 grudnia 2026. Oznaczenie: własny pomiar. Agent: Claude (Opus 5.6) w Claude Code, za każdym razem w czystej rozmowie i osobnym folderze. Po dwie próby na wariant. Copilota ani Databricks tu nie sprawdzaliśmy.

**Bez skilla:** „Mam notebook analiza_kampanii.ipynb i funkcje w kampania.py. Dostosuj analizę do nowych danych dane/kampania_2009.csv i powiedz mi, do kogo dzwonić najpierw.”

**Ze skillem:** „Użyj skilla ranking-kampanii. Mam nowe dane dane/kampania_2009.csv. Powiedz mi, do kogo dzwonić najpierw.” Na pytania agenta odpowiedzieliśmy, zgadzając się z jego propozycjami i podając 500 telefonów.

| | Bez skilla (2 próby) | Ze skillem (2 próby) |
| --- | --- | --- |
| Kiedy pojawiły się pytania | Dopiero na końcu, o plik z nowymi klientami | Przed modelem: 5 i 6 pytań |
| Zmiana znaku braku kontaktu z -1 na 999 | Zauważona w obu próbach | Zatrzymał ją skrypt w obu próbach |
| Kto zdecydował o wskaźnikach gospodarczych | Agent, opisał to po fakcie | Człowiek, po pytaniu i propozycji |
| Wspólny plik `kampania.py` | Zmieniony w obu próbach, za każdym razem inaczej | Nietknięty |
| Pomiar | Funkcje z notebooka, w jednej próbie reguła wybrana po obejrzeniu danych testowych (agent sam o tym napisał) | Ten sam skrypt, wynik testu zapisany osobno |
| Zgody wśród pierwszych 500 (średnia 39,2%) | 52,8% z modelu w obu próbach | 58,8% i 58,4% |

## Co z tego wynika

- Mocny model sam zauważa typowe pułapki. Nie wolno nam obiecywać, że bez skilla je przeoczy.
- Różnica polega na tym, **kto i kiedy decyduje** oraz czy pomiar jest za każdym razem ten sam.
- Różnicy 52,8% i 58% nie przypisujemy skillowi. To dwie próby, a agent bez skilla znalazł prostą regułę o podobnym wyniku (około 59,5%, wyliczenie agenta).

## Czego nauczyły nas próby

Wszystkie cztery zauważyły coś, czego nie było w skillu: w pliku z 2009 roku 2921 klientów ma 999, choć wcześniej do nich dzwoniono (kolumna `previous`). 999 znaczy więc „nie wiadomo, ile dni minęło”, a nie „nie było kontaktu”. To dopisujemy do pułapek.

## Liczby do scenariusza

Policzone modelem z `folder/start/kampania.py`, pierwszych 500 osób z testu, czyli najnowszych 20% wierszy:

| Dane | Średnia | Wynik |
| --- | --- | --- |
| 2008, notebook | 6,0% | 9,8% |
| 2008, z kolumną `duration` | 6,0% | 39,8% |
| 2008, skrypty ze skilla (bez `duration` i `campaign`) | 6,0% | 10,8% |
| 2009, kod z notebooka bez zmian w obsłudze -1 | 39,2% | 53,2% |
| 2009, z poprawionym 999 | 39,2% | 53,2% |

Błąd z 999 nie zmienia więc wyniku modelu, ale zmienia wnioski: kod z notebooka uzna, że wcześniejszy kontakt był u 100% klientów. Według `previous` było to 32%.
