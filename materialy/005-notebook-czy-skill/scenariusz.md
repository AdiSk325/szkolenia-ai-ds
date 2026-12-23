# Scenariusz 005: notebook czy skill?

Status: **zaakceptowany przez Adriana** (2026-12-23), druga wersja po pogłębieniu badań. [Strona](artefakt/index.html). Raporty: [przeglądy](przeglady/)

| | |
| --- | --- |
| Forma | jedna strona HTML w układzie Confluence, trzy rozmowy w sekcjach rozwijanych, osobna podstrona z naszą próbą |
| Czas czytelnika | około 12 minut i 20–30 minut na własny notebook |
| Po materiale czytelnik | ma listę decyzji ukrytych w swoim notebooku i wie, które oddać skryptowi, które agentowi, a które zostawić sobie |
| Podstawa | [karta](karta.md), [decyzje w analizie](../../wiedza/tematy/decyzje-w-analizie.md), [skille](../../wiedza/tematy/skille.md), [nasza próba](nasza-proba.md) |

Uwagi w nawiasach kwadratowych opisują stronę. Reszta to tekst dla czytelnika.

---

# Mam dobry notebook. Po co mi skill?

[pod tytułem: Około 12 minut czytania, potem 20–30 minut z własnym notebookiem. Dla osób, które analizują dane i pracują z agentem AI]

Masz notebook, który działa, i moduł z funkcjami. Przychodzi nowy plik. Przeciągasz wszystko do czatu, piszesz „dostosuj” i po chwili masz wynik. Po co jeszcze jakiś skill?

Do samego wyniku często po nic. Różnica jest gdzie indziej: **kto podejmuje decyzje po drodze i czy się o nich dowiadujesz.**

[panel]
**Skill** to folder z instrukcją dla agenta: jak wykonać dany rodzaj zadania, kiedy zapytać i których skryptów użyć. Więcej: [Czym jest skill?](../003-czym-jest-skill/artefakt/index.html)

## 1. Ile decyzji widzisz w tym kodzie?

Bank dzwoni z propozycją lokaty i zdąży zadzwonić do 500 osób. Notebook układa kolejność na podstawie telefonów z 2008 roku. [1] To fragmenty jego funkcji. Jednej ważnej decyzji w nich nie widać:

```python
df = df.drop(columns=["duration"])
df["byl_kontakt"] = (df["pdays"] != -1).astype(int)

def podziel(df, udzial=0.2):
    n = int(len(df) * (1 - udzial))
    return df.iloc[:n], df.iloc[n:]

def trafienia(model, test, ile=500):
    ...
```

[sekcja rozwijana: „Policz, potem sprawdź”]

| W kodzie | Decyzja | Czego kod nie mówi |
| --- | --- | --- |
| `drop(["duration"])` | Nie używamy długości rozmowy | Że przed telefonem jej nie znamy |
| `!= -1` | -1 oznacza brak kontaktu | Czy w następnym pliku też |
| `udzial=0.2`, `iloc[n:]` | Sprawdzamy na najnowszych 20% telefonów | Że pliku nie wolno posortować. Kod zadziała także po posortowaniu, tylko na innych osobach |
| `ile=500` | Tyle osób obdzwoni zespół | Skąd to 500 i kto może je zmienić |
| tego tu nie widać | Miesiąc rozmowy zostaje w danych | Czy ktoś tak postanowił, czy nikt o tym nie pomyślał |

[koniec sekcji]

Pięć decyzji i ani jednego powodu. Kod działa bez błędu, ale **pokazuje, co wybrano, a nie to, że był wybór.**

To nie jest wada tego jednego notebooka. Badacze przejrzeli ponad milion publicznych notebooków i mniej więcej co czwarty nie miał ani słowa objaśnienia. [2]

## 2. Czy te decyzje coś zmieniają?

Uruchomiliśmy ten notebook jeszcze trzy razy. [1]

- **Przywracamy `duration`.** Zgody wśród pierwszych 500 osób skaczą z 9,8% do 39,8%. Wygląda na wielki sukces, a jest bezużyteczne: długość rozmowy poznamy dopiero po rozmowie.
- **Usuwamy miesiąc rozmowy.** Wynik spada z 9,8% do 6,0%, czyli do średniej. Cała przewaga modelu opierała się na miesiącu, a on mówi, kiedy dzwoniono, a nie do kogo zadzwonić.
- **Podajemy plik z 2009 roku bez żadnej zmiany w kodzie.** Działa, bez błędu i ostrzeżenia. Brak kontaktu zapisano tam jako 999 zamiast -1, więc kod uznał, że kontakt był już ze wszystkimi. Tym razem wynik się nie zmienił (53,2% przed naprawą i po niej), ale nikt by się o tym błędzie nie dowiedział.

**Doświadczenie tego nie załatwia.** 29 zespołów badaczy dostało te same dane i to samo pytanie: czy sędziowie piłkarscy częściej pokazują czerwone kartki zawodnikom o ciemniejszej skórze? Dwadzieścia zespołów znalazło istotny efekt, dziewięć nie. Użyli 21 różnych zestawów zmiennych kontrolnych. [3] Agenci AI w podobnym badaniu też się różnili, czasem nawet co do kierunku efektu, choć części z nich celowo narzucono skrajne role. [4]

**Agent nie zawsze powie, że wybrał za Ciebie.** „Jaki był zysk?” Brutto czy netto? W teście z 1600 takimi pytaniami modele, zależnie od wersji, tylko w 18–63% przypadków pokazały, że można je rozumieć różnie. [5]

**A jeśli powie, łatwo się z nim zgodzić.** Anthropic dał zawodowym analitykom agenta, który w czterech sprawach miał z góry wylosowaną opinię. Analitycy o tym nie wiedzieli. Ich decyzje zgadzały się z nią w 86% przypadków, a bez wpływu byłoby to około 50%. Agentowi kazano mocno bronić swojego zdania, więc na co dzień wpływ może być mniejszy. [6]

Dlatego **najważniejsze decyzje warto nazwać, zanim agent zacznie liczyć.** Gdzie je zapisać?

## 3. Trzy rozmowy o tych samych danych

Nie znaleźliśmy badania, które porównuje notebook ze skillem, więc zrobiliśmy małą próbę: 15 rozmów z agentem, dwa kolejne pliki z tego samego banku. [7] Całość opisaliśmy osobno: [Nasza próba](nasza-proba.md) (4 minuty czytania).

| Sposób | Co dostał agent |
| --- | --- |
| **Notebook** | Notebook, moduł i zdanie „dostosuj do nowych danych” |
| **Notebook i dobra prośba** | To samo oraz zasady: czego nie używać i dlaczego, jak mierzyć, kiedy zapytać |
| **Skill** | Te same zasady w pliku SKILL.md, skrypty i krótka prośba |

### Pierwszy plik

Brak danych zapisano jako 999 zamiast -1, doszły kolumny, a odsetek zgód jest prawie cztery razy wyższy. **Zanim rozwiniesz: który agent zapyta Cię o cokolwiek przed liczeniem?**

[sekcja rozwijana: „Zobacz, co się stało”]

- **Notebook: 0 z 3.** Agent sam zauważył 999 i poprawił kod. Kolumn, które mówią, kiedy dzwonić, a nie do kogo, użył bez pytania. W notebooku nikt tego nie zabronił.
- **Dobra prośba: 3 z 3.** „Nowy plik mocno różni się od starego, więc zgodnie z prośbą pokazuję różnice i pytam.”
- **Skill: 3 z 3.** Pytań było nawet więcej, na przykład o zgodę na użycie wieku i zawodu.

Końcowa rada we wszystkich dokończonych rozmowach była ta sama: najpierw ci, którzy zgodzili się poprzednio.

[koniec sekcji]

**Dobra prośba dała tyle samo co skill.** Gdyby na tym się skończyło, nie byłoby po co go pisać.

### Drugi plik

Nowa rozmowa, ten sam folder, krótkie „dostosuj”. Śpieszysz się albo robi to ktoś z zespołu, kto poprzedniej prośby nie widział. Do testu trafia tylko 412 osób, a wynik zawsze liczyliśmy dla pierwszych 500. **Ktoś musi zdecydować, co dalej.**

[sekcja rozwijana: „Zobacz, co się stało”]

- **Notebook: 0 z 2. Notebook po dobrej prośbie: też 0 z 2.** Agent sam zmienił sposób mierzenia. Zmiana była rozsądna i uczciwie opisana, ale głównego wyniku nie da się już wprost porównać z poprzednim rokiem, a Ty dowiadujesz się o tym po fakcie. W dwóch próbach dodał też pomiar, który da się w przybliżeniu porównać.
- **Skill: 2 z 2.** „Liczby 500 nie da się tu sprawdzić […]. Proponuję ocenić pierwszych 90, czyli około 22% testu. […] Jeśli w tej kampanii macie inny limit, podaj go […].”

[koniec sekcji]

[centralna część strony: wyróżnione tło]

### Co zostało po zamknięciu pierwszej rozmowy

| | Notebook | Notebook po dobrej prośbie | Skill |
| --- | --- | --- | --- |
| Co znaczy 999 | w kodzie | w kodzie | w opisie kolumn |
| Których kolumn nie używać i dlaczego | tylko `duration`, bez powodu | **w kodzie, z powodem** | w opisie kolumn, z powodem |
| Zasada „najpierw mnie zapytaj” | nie było jej | **nie przetrwała** | **została** |

**W notebooku został wynik decyzji. W skillu było zapisane, kto podejmie ją następnym razem.**

[koniec centralnej części]

To mała próba: jeden agent (Claude), jeden zbiór danych, po dwie lub trzy rozmowy na sposób. Zaplanował ją, przeprowadził i ocenił agent AI, który grał też użytkownika. Drugi plik dodaliśmy dopiero, gdy przy pierwszym wyszedł remis.

**„Przecież w skillu była zasada »zapytaj«, a w krótkiej prośbie nie”.** Zgadza się. Dobra prośba wklejona drugi raz albo ta sama zasada wpisana do notebooka mogłyby dać to samo. Tego nie sprawdziliśmy. Skill nie robi tu nic magicznego: to miejsce, w którym zasada czeka na następny plik, także wtedy, gdy o niej nie pamiętasz.

## 4. Czy zapisana zasada wystarczy?

Nie zawsze. To najważniejsze zastrzeżenie na tej stronie.

W jednym z badań agent dostał zakazy, na przykład „nie kasuj plików”, a potem zadania, które kusiły, by je złamać. Zasady z pliku AGENTS.md, czyli stałych zaleceń dla agenta, złamał w 38% prób. Te same zasady przypomniane tuż przed zadaniem w niecałych 2%. Zadania były celowo podchwytliwe, a wynik mocno zależał od zadania. Nie sprawdzano Claude, Copilota ani skilli. [8]

Zasada może też po prostu zniknąć: gdy rozmowa jest długa, agent ją streszcza, a zakaz ze streszczenia wypada. [9] Sam plik z zasadami też nie gwarantuje poprawy. Z plikami AGENTS.md pisanymi przez ludzi skuteczność agentów wzrosła tak niewiele, że mógł to być przypadek, za to koszt pracy nawet o 19%. Autorzy radzą wpisywać tylko to, czego agent nie znajdzie w README. [10]

Nie każda decyzja potrzebuje więc tego samego miejsca. Dzielimy je na trzy rodzaje:

| | Jaka to decyzja | Kto ją podejmuje | W naszym przykładzie |
| --- | --- | --- | --- |
| **S** | Znamy powód i będzie taki sam przy każdym pliku | **Skrypt.** Zatrzyma pracę, gdy dane przestaną pasować | `duration` nie wchodzi do modelu |
| **P** | Zmienia, co mierzymy, kogo dotyczy wynik albo czy wolno użyć danych | **Ty.** Agent pyta przed liczeniem | Ile osób obdzwonimy? Czy wolno użyć wieku? |
| **A** | Cała reszta | **Agent.** Wybiera i pisze, co wybrał | Ustawienia modelu, wykresy |

Zasady dla P i A zapisujesz w SKILL.md. S trafia do skryptu, bo program nie zapomni, że ma się zatrzymać. Może go najwyżej zmienić człowiek albo agent, więc zapisz w skillu, że skryptów się nie rusza.

**Notebook i funkcje nie idą do kosza.** Z funkcji powstają skrypty, a notebook dalej jest dobrym miejscem, żeby oglądać dane i pokazać tok myślenia. Można je nawet połączyć: marimo pair to skill, dzięki któremu agent pracuje z Tobą w otwartym notebooku. [11]

## 5. Zrób to ze swoim notebookiem

**Krok 1. Znajdź decyzje.** Wklej to agentowi razem z notebookiem:

> Przeczytaj ten notebook i moduł z funkcjami. Niczego nie zmieniaj i nie uruchamiaj. Wypisz w tabeli 5 decyzji, które najmocniej mogą zmienić wynik: co pominięto albo zostawiono, jak podzielono dane, co i jak mierzymy, jakie liczby wpisano na stałe.
>
> Przy każdej podaj: komórkę albo funkcję, inną rozsądną możliwość i co pójdzie źle bez komunikatu o błędzie, gdy zmienią się dane. W kolumnie „powód” wpisz tylko to, co jest napisane w notebooku. Jeśli nic nie ma, wpisz „brak”.
>
> Nie mów, którą możliwość wolisz.

Ostatnie zdanie jest celowe. Najpierw Twoje zdanie, potem zdanie agenta.

**Krok 2. Uzupełnij powody.** Znasz je Ty, agent może je tylko zgadywać.

**Krok 3. Wpisz literę.** Pytaj po kolei, pierwsze „tak” wygrywa:

1. Czy znasz powód i będzie on taki sam przy każdym następnym pliku? **S**
2. Czy zmienia, co mierzymy, kogo dotyczy wynik albo czy wolno użyć danych? **P**
3. Jeśli dwa razy „nie”: **A**

Dla notebooka z bankiem wyszłoby tak:

| Decyzja | Powód | Litera |
| --- | --- | --- |
| Bez `duration` | Przed telefonem jej nie znamy | **S** |
| Test na najnowszych telefonach | Sprawdzamy, czy metoda działa na przyszłość | **S** |
| -1 to brak kontaktu | Brak. W nowym pliku może być inaczej | **P** |
| Miesiąc rozmowy zostaje | Brak. Bez niego wynik spada do średniej | **P** |
| 500 osób | Tyle zdąży zespół, w każdej kampanii może być inaczej | **P** |
| Wiek i zawód w modelu | Brak. Trzeba zapytać, czy wolno | **P** |
| Ustawienia modelu | Łatwo je sprawdzić i cofnąć | **A** |

Gdy odpowiesz na P raz na zawsze, zmień literę na S. Na przykład: „miesiąca nie używamy, bo mówi, kiedy dzwonić, a nie do kogo”. Inaczej agent zapyta o to samo co miesiąc.

**Krok 4. Zdecyduj, czy potrzebujesz skilla.** To nasza rada, nie wynik badania. Zatrzymaj się przy pierwszym „tak”:

| Pytanie | Jeśli tak |
| --- | --- |
| Robię to raz? | **Notebook i dobra prośba** z listą decyzji P |
| Są prawie same S, a resztę mogę ustawić raz na stałe? | **Skrypt** |
| Robię to tylko ja i będę pamiętać o wklejeniu prośby? | **Zapisana prośba** w pliku obok notebooka |
| Wszędzie „nie”? | **Skill** |

Zapisana prośba to pierwszy krok do skilla. Folder ze SKILL.md dodaje to, że agent może sięgnąć po niego sam, skrypty leżą obok, a poprawka jednej osoby trafia do całego zespołu. Jak go zbudować, pokazuje manual [Zbuduj skill do analizy, którą powtarzasz](../006-zbuduj-skill-do-analizy/artefakt/index.html).

[panel; w Confluence czytelnik odpowiada w komentarzu]
### Podziel się jednym zdaniem w komentarzu
**Jaka decyzja w Twoim notebooku nie ma zapisanego powodu?** Bez nazw klientów i danych poufnych.

Przykład komentarza:

> Odcinam ostatni tydzień miesiąca. Nikt poza mną nie wie, że te dane przychodzą z opóźnieniem.

## Dalej na własną rękę

**Zacznij tutaj:** [Jak sprawdzać analizę AI i zbudować powtarzalny raport](https://kajodata.com/analityk-danych/proces-analizy-z-ai/), Kajo Rudziński (PL, 7 minut czytania i film). O jednym złączeniu tabel, które po cichu powiela przychód.

- **Materiały twórców narzędzi:** [marimo pair](https://docs.marimo.io/guides/generate_with_ai/marimo_pair/), agent i człowiek w jednym notebooku (EN). [Analyze datasets and ship reports](https://learn.chatgpt.com/use-cases/datasets-and-reports), analiza krok po kroku od OpenAI (EN).
- **Kurs:** [Agent Skills with Anthropic](https://www.deeplearning.ai/short-courses/agent-skills-with-anthropic/), DeepLearning.AI (EN, 2 godziny 19 minut). Jeden z budowanych skilli analizuje szeregi czasowe.
- **Podcast po polsku:** [KajoData](https://podtail.com/podcast/kajodata-analiza-danych-dla-ka-dego/), odcinek „Jak analizować dane z AI? Mój proces krok po kroku” (20 października 2026, 20 minut).
- **Podcast po angielsku:** [Agentic Data Science in a Reproducible Marimo Notebook](https://agentsandengineers.com/episodes/0017-agentic-data-science-in-a-reproducible-marimo-notebook/), Eric Ma odtwarza z agentem analizę z artykułu (58 minut).
- **Wywiad:** [The Future of Agentic Data Science](https://hugobowne.substack.com/p/the-agentic-data-science-research), Thomas Wiecki o tym, co wkłada do skilla: to, co umie sprawdzić (EN, około 65 minut, są notatki).
- **Debata:** [The Great Data Debate 2026](https://atlan.com/great-data-debate-2026/), pierwsza część o tym, czy agenci zastąpią dashboardy (EN, 45 minut). Organizator sprzedaje narzędzia do danych.
- **Druga strona sporu:** [Don't write skills, write scripts](https://dev.to/ablx/dont-write-skills-write-scripts-k3m), wpis programisty (EN).
- **Do dłuższego czytania:** [The Agentic Data Science Playbook](https://www.oreilly.com/radar/the-agentic-data-science-playbook/), z przykładem, w którym uczciwy test obniżył wynik modelu z 0,87 do 0,70 (EN). [Leakage and the Reproducibility Crisis](https://reproducible.cs.princeton.edu/), o cechach takich jak nasze `duration` w setkach prac naukowych (EN).

## Źródła

1. Moro, Rita, Cortez, [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing), UCI Machine Learning Repository, licencja CC BY 4.0. Limit 500 telefonów wymyśliliśmy, a rok odtworzyliśmy z kolejności miesięcy. Wyniki z części 2 to własny pomiar z 23.12.2026: jedno uruchomienie na wariant, reszta bez zmian, średnia zgód w teście z 2008 roku to 6,0%.
2. Rule, Tabard, Hollan, 2018, [Exploration and Explanation in Computational Notebooks](https://par.nsf.gov/servlets/purl/10064423). Badanie: 1,23 miliona notebooków z GitHuba, dane sprzed 2018 roku.
3. Silberzahn i in., 2018, [Many Analysts, One Data Set](https://doi.org/10.1177/2515245917747646). Badanie: 29 zespołów, 61 osób.
4. Bertran, Fogliato, Wu, 2026, [Many AI Analysts, One Dataset](https://arxiv.org/abs/2602.18710). Badanie: 4946 analiz, część z rolami celowo skrajnymi, żeby wywołać różnice.
5. Li, Huang, Wang, 2026, [DataAmbigBench](https://arxiv.org/abs/2612.24662). Badanie: pięć mniejszych modeli, niejednoznaczność wprowadzona celowo. Modele nie mogły zadawać pytań.
6. Herdağdelen, Joren, Tamkin, 2026, [How AI agents shape experts' judgment calls](https://www.anthropic.com/research/agents-judgment-calls). Badanie dostawcy (Anthropic): 50 osób w głównej analizie, jedno zadanie.
7. Własna próba, 23.12.2026: 15 rozmów z Claude w Claude Code. Zaplanował ją, przeprowadził i ocenił agent AI, który grał też użytkownika. [Opis i zastrzeżenia](nasza-proba.md).
8. Harizam, Adzhan, 2026, [I Told You Not To](https://arxiv.org/abs/2612.09551). Badanie: głównie jeden otwarty model. Warunki różniły się nie tylko miejscem zasady.
9. Chen, 2026, [Governance Decay](https://arxiv.org/abs/2606.22528). Badanie: 1323 próby w symulacji, z bardzo ciasnym limitem pamięci. Po streszczeniu rozmowy zasady łamano w 30% prób, wcześniej ani razu.
10. Gloaguen i in., 2026, [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988). Badanie: naprawianie błędów w kodzie w Pythonie, a nie analiza danych. Skuteczność wzrosła średnio o 2,4%.
11. marimo, [marimo pair](https://docs.marimo.io/guides/generate_with_ai/marimo_pair/). Dokumentacja producenta, sami nie próbowaliśmy.
