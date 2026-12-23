# Scenariusz 006: zbuduj własny skill do analizy

Status: **do akceptacji** (2026-12-23).

| | |
| --- | --- |
| Forma | strona HTML z ośmioma krokami, w układzie Confluence, oraz folder do pobrania |
| Czas czytelnika | około 90 minut, można przerwać po kroku 4 (szacunek, do sprawdzenia) |
| Po materiale czytelnik | ma w repozytorium działający skill, sprawdzony na nowych danych, i wie, jak zrobić taki do własnej analizy |
| Podstawa | [karta](karta.md), [próby](proby.md), [folder](folder/) |

Uwagi w nawiasach kwadratowych opisują stronę. Miejsca oznaczone **ZRZUT** uzupełnia Adrian po przejściu drogi w VS Code. Reszta to tekst dla czytelnika.

---

# Zbuduj skill do analizy, którą powtarzasz

[pod tytułem: Około 90 minut. Potrzebujesz VS Code z agentem (np. Copilotem), Pythona i folderu do pobrania]

Masz notebook, który działa. Przychodzi nowy plik i prosisz agenta: „dostosuj to”. Dostajesz ładny wynik. Tylko kto zdecydował, które kolumny pominąć, co znaczy 999 i na czym zmierzyć skuteczność?

Zrobiliśmy taką próbę cztery razy. Bez skilla agent radził sobie dobrze i sam wyłapał pułapkę w danych. Ale decyzje podejmował po drodze, a my dowiadywaliśmy się o nich na końcu. Ze skillem najpierw się zatrzymał i zapytał. [1]

W tym manualu zbudujesz taki skill. Ty wnosisz wiedzę, podejmujesz decyzje i sprawdzasz wynik. Agent przechodzi przez kroki.

[panel]
**Zadanie:** bank dzwoni do klientów z propozycją lokaty. Zespół zdąży zadzwonić do 500 osób. Do kogo najpierw? Dane są publiczne i prawdziwe: telefony portugalskiego banku z lat 2008 i 2009. [2] Limit 500 wymyśliliśmy.

Nie wiesz jeszcze, czym jest skill? Zacznij od strony [Czym jest skill?](../003-czym-jest-skill/artefakt/index.html).

## Zanim zaczniesz

1. Pobierz folder i otwórz `start` w VS Code jako osobny projekt. Folder `wzorzec` zostaw na później: to nasze rozwiązanie do porównania.
2. Zainstaluj biblioteki: `pip install -r requirements.txt`.
3. Uruchom `analiza_kampanii.ipynb`. Na końcu zobaczysz: 6,0% zgód w teście i 9,8% wśród pierwszych 500 osób z listy.

[ZRZUT 1: folder start otwarty w VS Code, obok wynik ostatniej komórki notebooka]

W pracy używaj tylko agenta i danych, na które pozwalają zasady Twojej firmy.

## Krok 1. Najpierw bez skilla

Otwórz nową rozmowę z agentem i wklej:

> Mam notebook analiza_kampanii.ipynb i funkcje w kampania.py. Dostosuj analizę do nowych danych dane/kampania_2009.csv i powiedz mi, do kogo dzwonić najpierw.

Gdy skończy, dopytaj:

> Wypisz w tabeli wszystkie decyzje, które podjąłeś za mnie: co pominąłeś, co założyłeś o danych, jak zmierzyłeś wynik i co zmieniłeś w plikach.

**Zapisz tę tabelę.** Wrócisz do niej w kroku 7. Trzymaj ją poza projektem. Potem rozpakuj folder `start` jeszcze raz, żeby dalej pracować na czystej kopii.

[ZRZUT 2: tabela decyzji podjętych przez agenta]

[sekcja rozwijana: „Co wyszło u nas”]
W obu próbach agent zauważył, że brak daty kontaktu zapisano jako 999 zamiast -1. W obu sam zdecydował, że pominie wskaźniki gospodarcze, i w obu zmienił wspólny plik `kampania.py`, za każdym razem inaczej. [1]

**Idź dalej, gdy** masz listę co najmniej trzech decyzji, o które agent Cię nie zapytał. Zapytał o wszystko? Zapisz jego pytania, przydadzą się w kroku 6.

## Krok 2. Podziel notebook na trzy części

Przejrzyj notebook i `kampania.py`. Przy każdym fragmencie zapytaj: **czy tu wolno zrobić inaczej?**

| Odpowiedź | Gdzie to trafi | U nas |
| --- | --- | --- |
| Nie, zawsze tak samo | Skrypt | Podział danych, liczenie wyniku, usunięcie zakazanych kolumn |
| Tak, zależy od danych | Instrukcja: cel i granice | Wybór modelu, cechy, segmenty do pokazania |
| To było tylko dla tamtego pliku | Zostaje w notebooku | Opis kampanii z 2008 roku |

Teraz znajdź w `kampania.py` linię, w której znika kolumna `duration`. Nie ma przy niej wyjaśnienia. **Dlaczego jej tam nie ma w danych do modelu?**

[sekcja rozwijana: „Odpowiedź”]
`duration` to długość rozmowy. Kto rozmawia dłużej, częściej się zgadza, więc kolumna świetnie przewiduje wynik. Z nią wynik wśród pierwszych 500 osób skacze z 9,8% do 39,8%. [1] Tyle że przed telefonem nikt nie wie, ile potrwa rozmowa. To informacja z przyszłości.

Kod mówi, **co** zrobiono. Nie mówi, **dlaczego** i czy w nowych danych trzeba zrobić to samo. Właśnie to zapiszesz w skillu.

**Idź dalej, gdy** każdy fragment notebooka ma jedno miejsce.

## Krok 3. Niech agent zrobi z Tobą wywiad

W nowej rozmowie wklej:

> Chcę zbudować skill do analizy z notebooka analiza_kampanii.ipynb. Przeczytaj notebook, kampania.py i nagłówki pliku dane/kampania_2008.csv. Na razie niczego nie pisz.
>
> Zadawaj mi pytania pojedynczo, najwyżej osiem. Pytaj tylko o to, czego nie da się wyczytać z kodu: dlaczego coś zrobiono, co wiemy w chwili decyzji, czego nie wolno zmieniać, przy czym chcę zdecydować sam i po czym poznam, że wynik jest zły.
>
> Na końcu wypisz moje odpowiedzi w trzech grupach: zawsze tak samo, możesz wybrać, zapytaj mnie. Zapisz je w pliku notatki-do-skilla.md.

[ZRZUT 3: agent zadaje jedno z pytań]

Odpowiadaj tak, jak odpowiedziałbyś nowej osobie w zespole. W tym przykładzie nie znasz banku, więc skorzystaj z naszych odpowiedzi:

[sekcja rozwijana: „Odpowiedzi do przykładu”]

| Pytanie | Odpowiedź |
| --- | --- |
| Dlaczego test to ostatnie 20% wierszy? | Plik jest ułożony od najstarszych telefonów. Chcemy sprawdzić, czy wiedza ze starszych pomaga przy nowszych. Nie wolno go mieszać |
| Dlaczego nie ma `duration`? | Długość rozmowy znamy dopiero po telefonie |
| Czy `campaign` znamy przed telefonem? | Nie. To liczba telefonów w tej kampanii razem z ostatnim. **Notebook jej używa, a nie powinien** |
| Co znaczy -1 w `pdays`? | Nie ma liczby dni od poprzedniego kontaktu |
| Dlaczego 500? | Tylu klientów zespół zdąży obdzwonić. Może się zmienić, więc pytaj |
| Po czym poznasz zły wynik? | Jest podejrzanie dobry: ponad trzy razy lepszy niż średnia |

Zwróć uwagę na `campaign`. Pytanie „co wiemy w chwili decyzji?” znalazło błąd w notebooku, który działał bez zarzutu.

**Idź dalej, gdy** w notatkach jest co najmniej jedna rzecz, której nie było w kodzie.

## Krok 4. Napisz pierwszy SKILL.md

Copilot szuka skilli projektu w folderze `.github/skills/`. Nazwa folderu musi być taka sama jak `name` w pliku. [3] Poproś:

> Na podstawie notatki-do-skilla.md napisz .github/skills/ranking-kampanii/SKILL.md. Na górze daj name i description: co skill robi i kiedy go użyć. Niżej najwyżej 40 linii: cel, kroki po kolei, pułapki z powodami. Nie dopisuj ogólnych porad o uczeniu maszynowym. Jeśli czegoś brakuje w notatkach, wpisz DO UZUPEŁNIENIA.

Początek powinien wyglądać podobnie:

```markdown
---
name: ranking-kampanii
description: Układa kolejność telefonów w kampanii bankowej na podstawie
  danych z poprzednich telefonów. Użyj, gdy przychodzi nowy plik z kampanią
  albo ktoś pyta, do kogo dzwonić najpierw.
---
```

Przeczytaj całość i skreśl każde zdanie, które agent wiedziałby bez Ciebie.

**Sprawdź, czy skill jest widoczny:** otwórz nową rozmowę i wpisz `/`. Na liście powinna być nazwa `ranking-kampanii`.

[ZRZUT 4: lista po wpisaniu / z widoczną nazwą skilla]

[sekcja rozwijana: „Nie widzę skilla”]
Sprawdź trzy rzeczy: czy `start` jest głównym folderem otwartym w VS Code, czy plik nazywa się dokładnie `SKILL.md` i czy nazwa folderu zgadza się z polem `name`. Skille zobaczysz też przez paletę poleceń: `Chat: Open Customizations`. Nadal nic? Zapytaj administratora, czy funkcja jest włączona.

**Idź dalej, gdy** skill jest na liście. To dobre miejsce na przerwę.

## Krok 5. Zabierz dowolność tam, gdzie jej nie chcesz

Zdanie „nie używaj duration” agent może pominąć. Skrypt, który tę kolumnę usuwa, zadziała tak samo za każdym razem.

[centralna część strony: wyróżnione tło]

| Skrypt | Co robi | Czego pilnuje |
| --- | --- | --- |
| `sprawdz_dane.py` | Porównuje plik z opisem kolumn | **Zatrzymuje pracę**, gdy widzi coś, czego nie zna |
| `podziel.py` | Usuwa zakazane kolumny i oddziela najnowsze 20% | Agent nie dostaje wyniku razem z danymi testowymi |
| `ocen.py` | Liczy odsetek zgód wśród pierwszych osób z listy | Każdy model jest mierzony tak samo |

Obok leży `kolumny.csv`, najważniejszy plik w całym skillu. To Twoja wiedza w tabeli:

```text
kolumna;przed_telefonem;znak_braku;uwaga
duration;nie;;długość rozmowy, znana dopiero po telefonie
campaign;nie;;liczba telefonów w tej kampanii łącznie z ostatnim
pdays;tak;-1;dni od kontaktu w poprzedniej kampanii
```

Skopiuj z folderu `wzorzec/ranking-kampanii` podfoldery `scripts` i `assets` do swojego skilla. Możesz też poprosić agenta, żeby napisał skrypty na podstawie notatek, i porównać je z naszymi. Potem poproś:

> Popraw SKILL.md tak, żeby korzystał ze skryptów w folderze scripts. Przy każdym kroku podaj dokładne polecenie. Dopisz, że nie wolno pisać własnych wersji tych skryptów ani otwierać klucz.csv.

**Sprawdź:** uruchom dwa razy to samo polecenie z głównego folderu projektu i porównaj wyniki.

```text
python .github/skills/ranking-kampanii/scripts/sprawdz_dane.py dane/kampania_2008.csv

INFO: Wierszy: 27729, zgód: 5.1%
OK: można podzielić dane
```

**Idź dalej, gdy** dla pliku z 2008 roku widzisz „OK”.

[sekcja rozwijana: „Czy agent na pewno nie zajrzy do klucza?”]
Nie na pewno. Plik leży w tym samym folderze, a zakaz jest tylko zdaniem w skillu. Przy ważnej analizie trzymaj klucz tam, gdzie agent nie ma dostępu.

## Krok 6. Zostaw swobodę i wyznacz miejsca na pytania

Skill, który przewiduje wszystko, jest po prostu gorszym skryptem. Dopisz do SKILL.md dwie części:

```markdown
## Co wybierasz samodzielnie
- Model i cechy zbudowane z dostępnych kolumn. Zacznij od czegoś
  prostego i porównuj na danych uczących, a nie na teście.
- Segmenty, które warto pokazać, i sposób opowiedzenia wyniku.

## Kiedy przerywasz i pytasz
- Pojawia się kolumna albo wartość, której nie ma w opisie.
- ocen.py wypisuje „UWAGA”.
- Odsetek zgód zmienił się ponad dwukrotnie.
Podaj, co widzisz, jakie są możliwości i co proponujesz.
Nie wybieraj po cichu.
```

Ostatnia linia jest warta więcej niż strona porad. Zespół Databricks, który pisał skille do analiz medycznych, trafił na ten sam problem: agent po cichu wybierał progi kliniczne. Ich zasada brzmi „zapytaj, zanim założysz”. [4]

**Idź dalej, gdy** o każdej decyzji z tabeli z kroku 1 wiesz, czy należy do skryptu, do agenta czy do Ciebie.

## Krok 7. Nowe dane, nowa rozmowa

Teraz to samo zadanie co na początku. Otwórz nową rozmowę i wpisz:

> /ranking-kampanii Mam nowe dane dane/kampania_2009.csv. Powiedz mi, do kogo dzwonić najpierw.

Agent powinien się zatrzymać, bo plik wygląda inaczej:

```text
INFO: Nie ma kolumn z opisu: balance, day
INFO: Wierszy: 11440, zgód: 19.5%
DO DECYZJI: Kolumna pdays: nie ma znaku braku -1.
  Najczęstsza wartość to 999 (93% wierszy). Czy to nowy znak braku?
DO DECYZJI: Nieznana kolumna euribor3m (np. 1.811, 1.799, 1.778).
  Czy znamy ją przed telefonem?
…
STOP: zapytaj człowieka i zapisz odpowiedzi w assets/kolumny.csv
```

[ZRZUT 5: agent zatrzymany z listą pytań]

**Teraz Twoja kolej.** Zdecyduj i odpowiedz.

[sekcja rozwijana: „Jak odpowiedzieliśmy”]
- **999 to nowy znak braku?** Tak. Ale u 2921 klientów z 999 inna kolumna pokazuje wcześniejszy kontakt. 999 znaczy więc „nie wiadomo, ile dni minęło”.
- **Dzień tygodnia?** Tak, sami planujemy telefony.
- **Wskaźniki gospodarcze?** Nie. Mówią, kiedy dzwoniono, a nie który klient jest chętny.
- **Odsetek zgód wzrósł z 5% do 19,5%.** Uczymy tylko na danych z 2009 roku i piszemy w raporcie, że nie znamy przyczyny.

Możesz zdecydować inaczej. Ważne, że to Twoja decyzja i że zostaje zapisana.

Po odpowiedziach agent kończy pracę sam. Porównaj oba przebiegi:

| | Krok 1, bez skilla | Krok 7, ze skillem |
| --- | --- | --- |
| Kiedy dowiadujesz się o decyzjach | | |
| Kto je podjął | | |
| Czy wynik zmierzono tak samo jak w 2008 | | |
| Co zostaje na następny raz | | |

[sekcja rozwijana: „A który wynik był lepszy?”]
U nas model bez skilla dał 52,8% zgód wśród pierwszych 500 osób, a ze skillem 58,8% i 58,4%, przy średniej 39,2%. **Nie traktuj tego jako dowodu, że skill poprawia model.** To po dwie próby, a agent bez skilla znalazł prostą regułę o podobnym wyniku. [1] Skill dał co innego: pytania przed pracą, ten sam pomiar i nietknięty wspólny kod.

### Najważniejsze pięć minut

Czy musiałeś coś dopowiedzieć albo poprawić? Zanim zamkniesz rozmowę, wklej:

> Co z tej rozmowy powinno trafić do skilla, żeby następnym razem nie trzeba było tego powtarzać? Zaproponuj najwyżej trzy krótkie zmiany w SKILL.md albo kolumny.csv. Niczego nie zmieniaj bez mojej zgody.

Tak do naszego skilla trafiła uwaga o 999. Nie wymyśliliśmy jej przy biurku, wyszła w próbie.

**Idź dalej, gdy** dopisałeś do skilla co najmniej jedną rzecz i zapisałeś go w Git.

## Krok 8. Ten sam skill w Databricks

[ramka: krok dla osób z dostępem do Databricks]

Asystent w Databricks, Genie Code, czyta ten sam format. [5]

1. Otwórz repozytorium w Databricks jako folder Git.
2. W ustawieniach skilli Genie Code wybierz dodanie folderu z obszaru roboczego i wskaż `.github/skills`, czyli folder **nad** skillem, a nie sam skill.
3. Otwórz nową rozmowę i wpisz `@ranking-kampanii`.

[ZRZUT 6: skill widoczny w Genie Code]

Sprawdź ścieżki do danych i biblioteki, bo mogą być inne niż na Twoim komputerze. Genie Code wysyła do modelu także próbki danych i wyniki komórek, a zgodę na działania domyślnie wydaje klasyfikator AI. [6] Zanim użyjesz danych służbowych, zobacz, jak jest to ustawione u Was.

## Teraz Twoja analiza

Wybierz notebook, który uruchamiasz co najmniej raz na kwartał na nowych danych. Przejdź kroki 2, 3 i 4. Skrypty dodaj dopiero wtedy, gdy zobaczysz, co agent robi za każdym razem inaczej.

**Nie rób skilla, jeśli** analiza jest jednorazowa, wszystko w niej jest sztywne (wystarczy skrypt) albo nie masz komu powierzyć opieki nad nim.

[panel; w Confluence czytelnik odpowiada w komentarzu]
### Podziel się jednym zdaniem
**O co agent powinien Cię zapytać, zanim ruszy z Twoją analizą?** Bez nazw klientów i danych poufnych.

Przykład komentarza:

> Czy kwoty w tym pliku są netto, bo raz były brutto i nikt nie zauważył.

## Dalej na własną rękę

**Zacznij tutaj:** [What are AI agent skills? How do I use them?](https://www.youtube.com/watch?v=ml3jZ4YFB_g), Posit (EN, 57 minut). Skill dla analityków budowany na żywo.

- **Dokumentacja:** [Use Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) (EN).
- **Databricks:** [GenieCode Explained: Instructions & Skills](https://www.youtube.com/watch?v=kMsc1xFwynQ) (EN, 27 minut).
- **Praktyk:** [Data Science Bootstrap Notes: Skills](https://ericmjl.github.io/data-science-bootstrap-notes/ai/skills/), Eric J. Ma (EN).
- **Po polsku:** [Testuję skille Matta Pococka do Claude Code](https://www.youtube.com/watch?v=pM5N5soeRrg), Kacper Sieradziński (13 minut). O programowaniu, bo polskiego filmu o skillach w data science nie znaleźliśmy.

## Źródła

1. Własny pomiar, 23.12.2026: cztery próby z jednym agentem (Claude w Claude Code), po dwie na wariant, oraz obliczenia na danych z folderu. To za mało na ogólne wnioski.
2. Moro, Rita, Cortez, [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing), UCI Machine Learning Repository, licencja CC BY 4.0. Wybraliśmy wiersze z lat 2008 i 2009, a rok odtworzyliśmy z kolejności miesięcy.
3. Microsoft, [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference). Dokumentacja dostawcy.
4. Phillips i in., 2026, [Vital Skills](https://www.databricks.com/blog/vital-skills-upskilling-genie-code-healthcare-and-life-sciences-skills). Badanie dostawcy: Databricks o własnym produkcie.
5. Databricks, [Extend Genie Code with agent skills](https://docs.databricks.com/aws/en/genie-code/skills). Dokumentacja dostawcy.
6. Databricks, [Genie Code: agent mode](https://docs.databricks.com/aws/en/genie-code/agent-mode). Dokumentacja dostawcy, 10.12.2026.
