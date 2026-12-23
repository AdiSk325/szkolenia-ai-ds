# Nasze próby: to samo zadanie bez skilla i ze skillem

Data: 23 grudnia 2026. Oznaczenie: własny pomiar. Agent: Claude (Opus 5.6) w Claude Code, za każdym razem w czystej rozmowie i osobnym folderze. **Copilota i Databricks tu nie sprawdzaliśmy.**

**Bez skilla (2 próby):** „Mam notebook analiza_kampanii.ipynb i funkcje w kampania.py. Dostosuj analizę do nowych danych dane/kampania_2009.csv i powiedz mi, do kogo dzwonić najpierw.”

**Ze skillem (2 próby):** „Użyj skilla ranking-kampanii. Mam nowe dane dane/kampania_2009.csv. Powiedz mi, do kogo dzwonić najpierw.” Na pytania odpowiedzieliśmy: zgoda na propozycje, 500 telefonów, nie mamy pliku z nowymi klientami, przyczyny wzrostu nie znamy.

| | Bez skilla | Ze skillem |
| --- | --- | --- |
| Kiedy pojawiły się pytania | Na końcu: o plik z nowymi klientami | Przed modelem: 6 i 7 pytań |
| Zmiana znaku braku z -1 na 999 | Zauważona w obu próbach | Zatrzymał ją skrypt w obu próbach |
| Kto zdecydował, których kolumn nie używać | Agent, opisał to po fakcie | Człowiek, po pytaniu i propozycji |
| Wspólny plik `kampania.py` | Zmieniony w obu próbach, za każdym razem inaczej | Nietknięty |
| Co zostało na następny raz | Poprawki w kodzie jednego notebooka | Decyzje w `kolumny.csv` i `historia.csv`, prawie takie same w obu próbach |
| Zgody wśród pierwszych 500, model (średnia 39,2%) | 52,8% i 52,8% | 59,0% i 59,0% |
| To samo według prostej reguły | około 59,5% (wyliczenie jednego z agentów) | 60,4% i 59,8% |

Przed tą wersją były jeszcze dwie próby ze starszą wersją skilla (58,8% i 58,4%). Po nich i po krytyce dodaliśmy sprawdzanie wartości, historię odsetka zgód i czytelne błędy.

## Co z tego wynika

- Mocny model sam zauważa typowe pułapki. Nie obiecujemy, że bez skilla je przeoczy.
- Różnica polega na tym, **kto i kiedy decyduje**, czy pomiar jest za każdym razem ten sam i co zostaje na później.
- Skill nie dał lepszej odpowiedzi biznesowej. Prosta reguła „najpierw ci, którzy zgodzili się poprzednio” daje w obu wariantach około 60%. Przy 500 osobach sama przypadkowość to około ±4 pkt proc.
- W jednej próbie ze skillem agent przyznał, że obejrzał odsetki zgód w całym pliku przed podziałem. Dopisaliśmy to do pułapek.

## Próba na starym pliku

Skill uruchomiony na danych z 2008 roku pokazał, że **stary notebook obiecywał za dużo**. Model wybrany przez agenta dał 7,6% zgód wśród pierwszych 500, prosta reguła 7,8%, a średnia to 6,0%.

## Liczby do scenariusza

Policzone modelem z `folder/start/kampania.py`, pierwszych 500 osób z testu, czyli najnowszych 20% wierszy:

| Dane | Średnia | Wynik |
| --- | --- | --- |
| 2008, notebook | 6,0% | 9,8% |
| 2008, notebook z kolumną `duration` | 6,0% | 39,8% |
| 2008, bez `duration`, `campaign`, `day` i `month` | 6,0% | 6,4% |
| 2009, kod z notebooka bez zmian, także po poprawieniu 999 | 39,2% | 53,2% |

Błąd z 999 nie zmienia wyniku modelu, ale zmienia wnioski: kod z notebooka uzna, że wcześniejszy kontakt był u 100% klientów. Według `previous` było to 32%.

Raporty, kod i wyniki prób ze skillem są w podfolderach. Z prób bez skilla zapisaliśmy tylko powyższe obserwacje.
