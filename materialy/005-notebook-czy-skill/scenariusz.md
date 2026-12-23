# Scenariusz 005: notebook czy skill?

Status: **po krytyce i poprawkach, do akceptacji** (2026-12-23), w formie „trzy rozmowy obok siebie”. Raport: [przeglądy](przeglady/2026-12-23-krytyka-scenariusza.md)

| | |
| --- | --- |
| Forma | jedna strona HTML w układzie Confluence, rozmowy w sekcjach rozwijanych |
| Czas czytelnika | około 10 minut i 10 minut na własny notebook |
| Po materiale czytelnik | wie, czy jego analiza zostaje w notebooku, dostaje zapisaną prośbę czy skill, i ma wypisane, czego notebook nie mówi |
| Podstawa | [karta](karta.md), [pomiar](proby/README.md), [prośby i cytaty](proby/rozmowy.md) |

Uwagi w nawiasach kwadratowych opisują stronę. Reszta to tekst dla czytelnika.

---

# Mam dobry notebook. Po co mi skill?

[pod tytułem: Około 10 minut czytania, potem 10 minut z własnym notebookiem. Dla osób, które analizują dane i pracują z agentem AI]

Masz notebook, który działa, i moduł z funkcjami. Przychodzi nowy plik. Przeciągasz wszystko do czatu, piszesz „dostosuj” i po chwili masz wynik. Po co pisać jeszcze jakiś SKILL.md?

Sprawdziliśmy to w 15 rozmowach z agentem, na prawdziwych danych. **Skill nie dał lepszej rady niż notebook.** Dał coś innego, i widać to było dopiero przy drugim pliku. [1]

[panel]
**Zadanie:** bank dzwoni z propozycją lokaty i zdąży zadzwonić do 500 osób. Do kogo najpierw? Mamy notebook z analizą telefonów z 2008 roku. Przychodzi plik z 2009, a potem z 2010. Dane są publiczne, limit 500 wymyśliliśmy. [2]

Nie wiesz, czym jest skill? To folder z instrukcją dla agenta: jak wykonać dany rodzaj zadania, kiedy zapytać i których skryptów użyć. Więcej: [Czym jest skill?](../003-czym-jest-skill/artefakt/index.html)

## 1. Pierwszy plik: trzy sposoby

W pliku z 2009 roku zmieniły się kolumny, brak danych zapisano jako 999 zamiast -1, a zgód jest prawie cztery razy więcej. Agent dostał to zadanie na trzy sposoby:

| Sposób | Co dostał agent |
| --- | --- |
| **Notebook** | Notebook, moduł i zdanie „dostosuj do nowych danych” |
| **Notebook i dobra prośba** | To samo oraz zasady: których kolumn nie używać i dlaczego, jak mierzyć wynik, kiedy najpierw zapytać |
| **Skill** | Te same zasady w pliku SKILL.md, skrypty i krótka prośba |

**Zanim rozwiniesz: który agent zapyta Cię o cokolwiek, zanim zacznie liczyć?**

[sekcja rozwijana: „Zobacz, co się stało”]

**Notebook.** Agent od razu podał wynik. Sam zauważył 999 i poprawił kod:

> Stary kod uznałby więc, że z każdym klientem był już kontakt.

Model jednak dalej korzystał z miesiąca rozmowy, choć ranking miał mówić, do kogo dzwonić, a nie kiedy. W notebooku nikt tego nie napisał, a agent nie zapytał.

**Notebook i dobra prośba.** Agent porównał pliki i się zatrzymał:

> Nowy plik mocno różni się od starego, więc zgodnie z prośbą pokazuję różnice i pytam. Nie liczyłem jeszcze rankingu i nie zmieniłem żadnego pliku.

**Skill.** To samo, tylko pytań było więcej, na przykład o zgodę na użycie wieku i zawodu.

| | Notebook | Dobra prośba | Skill |
| --- | --- | --- | --- |
| Zapytał przed liczeniem | 0 z 3 prób | 3 z 3 | 3 z 3 |
| Końcowa rada | najpierw ci, którzy zgodzili się poprzednio | ta sama | ta sama |

Próby „dobra prośba” i „skill” doprowadziliśmy do końca po dwie z trzech. Model wypadł lepiej ze skillem (około 59% zgód wobec 53%), ale w żadnym wariancie nie pobił prostej reguły.

[koniec sekcji]

**Za pierwszym razem dobra prośba dała to samo co skill.** Gdyby na tym się skończyło, nie byłoby po co pisać skilla.

## 2. Drugi plik: co zostało z pierwszej rozmowy?

Przychodzi plik z 2010 roku. Nowa rozmowa, ten sam folder. Tym razem piszesz krótko: „dostosuj do nowych danych”. Śpieszysz się albo robi to ktoś z zespołu, kto poprzedniej prośby nie widział.

Nowy plik jest mały. Do testu trafia 412 osób, a wynik zawsze liczyliśmy dla pierwszych 500. **Ktoś musi zdecydować, co z tym zrobić.**

[sekcja rozwijana: „Zobacz, co się stało”]

**Notebook, także po dobrej prośbie.** We wszystkich czterech próbach agent sam zmienił sposób mierzenia i podał wynik:

> Ostatnie 20% danych z 2010 to 412 osób, więc „pierwsze 500” objęłoby cały test. Dlatego model uczy się teraz na 2009, a sprawdzam go na całym 2010.

To rozsądny pomysł i agent uczciwie o nim napisał. W dwóch próbach dodał nawet krótszą listę na samej końcówce roku. Tyle że głównego wyniku nie da się wprost porównać z 2009, a Ty dowiadujesz się o zmianie po fakcie.

**Skill.** W obu próbach agent się zatrzymał:

> Liczby 500 nie da się tu sprawdzić, bo w części testowej będzie tylko 412 klientów. Proponuję ocenić pierwszych 90, czyli około 22% testu. To ten sam udział co 500 z 2288 w 2009. Jeśli w tej kampanii macie inny limit, podaj go […].

Zapytał też, czy zgoda na użycie wieku i zawodu z poprzedniej kampanii nadal obowiązuje. Na tych pytaniach próby zakończyliśmy.

[koniec sekcji]

[centralna część strony: wyróżnione tło]

### Co zostało po zamknięciu rozmowy

W naszych próbach, po dwie na sposób:

| | Notebook | Notebook po dobrej prośbie | Skill |
| --- | --- | --- | --- |
| Wiedza o danych (co znaczy 999) | została w kodzie | została w kodzie | została w opisie kolumn |
| Których kolumn nie używać | tylko `duration`, bez wyjaśnienia | **została w kodzie**, z powodem | została w opisie kolumn, z powodem |
| Zasada „najpierw mnie zapytaj” | nikt jej nie zapisał | **nie przetrwała** | **została** |
| Jak zapadła decyzja o pomiarze na małym pliku | agent zdecydował i powiedział po fakcie | agent zdecydował i powiedział po fakcie | agent zapytał człowieka przed liczeniem |

**Notebook pamięta, co policzono. Dobra prośba działa w jednej rozmowie. Skill przypomina o zasadach przy każdym kolejnym pliku.**

[koniec centralnej części]

**„To zapiszę tę prośbę w pliku i będę ją wklejać”.** Bardzo dobrze. To już najprostszy skill. Folder ze SKILL.md dodaje trzy rzeczy: agent może sięgnąć po niego sam, skrypty leżą obok, a poprawka jednej osoby trafia do wszystkich, którzy korzystają z tego samego repozytorium.

**„To dopiszę zasady do AGENTS.md”.** Dobre miejsce na zasady całego projektu, bo agent czyta ten plik w każdej rozmowie. Skill jest dla zasad jednego rodzaju zadania. Tego wariantu nie sprawdzaliśmy.

## 3. Czego to nie dowodzi

- **To mała próba:** jeden agent (Claude), jeden zbiór danych, po dwie lub trzy rozmowy na sposób. W Copilocie może być inaczej.
- **Skill napisaliśmy sami** i jest w nim wprost napisane, kiedy przerwać i zapytać. Nic dziwnego, że agent pytał. O to właśnie chodzi: tę zasadę trzeba gdzieś zapisać.
- **Skill kosztuje.** Najpierw odpowiadasz na pytania, dopiero potem masz wynik. Trzeba go też napisać i poprawiać.
- **Nie znaleźliśmy badania**, które porównuje te trzy sposoby.

Najbliższy znany nam pomiar pochodzi z Anthropic, twórcy skilli, więc czytaj go ostrożnie. Ich agent dostał dostęp do tysięcy plików SQL, także z notebooków, i trafność odpowiedzi prawie się nie zmieniła. W około 80% błędnych przypadków właściwa odpowiedź w tych plikach była. Brakowało wskazówki, z czego i jak skorzystać. [3]

## 4. Dlaczego zwykłym językiem, a nie w kodzie?

Kod i tak zostaje. Zwykłym językiem zapisujesz to, czego kod nie załatwi:

| Kto | Co robi | W naszym przykładzie |
| --- | --- | --- |
| **Skrypt** | To, co ma być zawsze takie samo | Wykrywa, że odsetek zgód się podwoił, i przerywa pracę |
| **Agent**, według SKILL.md | To, co zależy od sytuacji | Szuka możliwych przyczyn, pokazuje je i proponuje, co dalej |
| **Ty** | To, za co odpowiadasz | Czy znamy przyczynę? Ile osób obdzwonimy? Czy wolno użyć wieku? |

Zwykły `assert` też zatrzyma program. Nie powie jednak, kogo zapytać, co zaproponować i gdzie zapisać odpowiedź. **Notebook i funkcje nie idą więc do kosza:** z nich powstają skrypty. Agent przechodzi przez powtarzalne kroki, a Ty podejmujesz decyzje i sprawdzasz wynik.

## 5. Teraz Twój notebook

Wybierz jedną analizę i odpowiedz po kolei. Zatrzymaj się przy pierwszym „tak”:

| Pytanie | Jeśli tak |
| --- | --- |
| Czy robię to raz? | **Notebook i dobra prośba.** Skill byłby stratą czasu |
| Czy zawsze przebiega tak samo i nie ma w niej nic do oceny? | **Skrypt** |
| Czy robię ją tylko ja, a błąd łatwo zauważę i poprawię? | **Zapisana prośba** w pliku obok notebooka |
| Trzy razy „nie”? | **Skill** |

Wyszła prośba albo skill? Wklej to agentowi razem z notebookiem:

> Przeczytaj ten notebook i moduł z funkcjami. Niczego nie zmieniaj. Wypisz w tabeli:
>
> 1. decyzje, przy których nie ma wyjaśnienia, dlaczego je podjęto,
> 2. miejsca, które przestaną działać albo dadzą zły wynik bez błędu, gdy zmienią się dane,
> 3. decyzje, o które następnym razem powinieneś mnie zapytać.
>
> Przy każdym punkcie podaj komórkę albo funkcję. Nie zgaduj powodów. Wpisz „do wyjaśnienia”.

Uzupełnij powody. Znasz je Ty, agent ich nie odgadnie. To najtrudniejsza część skilla. Jak zrobić z niej działający skill, pokazuje manual [Zbuduj skill do analizy, którą powtarzasz](../006-zbuduj-skill-do-analizy/artefakt/index.html).

[panel; w Confluence czytelnik odpowiada w komentarzu]
### Podziel się jednym zdaniem
**Czego ktoś obcy nie wyczyta z Twojego notebooka?** Bez nazw klientów i danych poufnych.

Przykład komentarza:

> Że dane za ostatni tydzień miesiąca zawsze przychodzą z opóźnieniem i trzeba je odciąć.

## Dalej na własną rękę

**Zacznij tutaj:** [How I Use Claude Code as a Data Scientist](https://www.youtube.com/watch?v=w2vRlfDEhyE), Ryan & Matt Data Science (EN, 36 minut). Dziesięć zadań, od poznawania danych po test A/B.

- **Kiedy co wybrać:** [AGENTS.md vs Skills vs MCP servers](https://opensource.posit.co/blog/2026-07-03_ai-newsletter), Posit (EN).
- **Druga strona sporu:** [Don't write skills, write scripts](https://dev.to/ablx/dont-write-skills-write-scripts-k3m), wpis programisty (EN).
- **Jak robią to twórcy:** [How we use skills](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/), Anthropic (EN).
- **Po polsku:** [Skille w Claude Code: jeden plik zamiast promptu wklejanego dziesiąty raz](https://www.youtube.com/watch?v=99A3cpaJ2wI), Kacper Sieradziński (17 minut).

## Źródła

1. Własny pomiar, 23.12.2026: 15 rozmów z agentem Claude w Claude Code. Dziewięć na danych z 2009 roku, po trzy na sposób, i sześć na danych z 2010, po dwie na sposób. Cytaty pochodzą z odpowiedzi agenta, skróty zaznaczyliśmy. Cztery rozmowy zakończyliśmy na pytaniach agenta: dwie przy pierwszym pliku i dwie przy drugim.
2. Moro, Rita, Cortez, [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing), UCI Machine Learning Repository, licencja CC BY 4.0. Rok odtworzyliśmy z kolejności miesięcy.
3. Cherry i in., Anthropic, 2026, [How Anthropic enables self-service data analytics with Claude](https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude). Badanie dostawcy: własny produkt i własny, nieopublikowany test.
