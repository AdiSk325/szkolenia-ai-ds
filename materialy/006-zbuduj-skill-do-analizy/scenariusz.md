# Scenariusz 006: zbuduj własny skill do analizy

Status: **zaakceptowany przez Adriana** (2026-12-23), poprawiony po [próbie i krytyce strony](przeglady/2026-12-23-krytyka-strony.md). Wcześniej: [krytyka scenariusza](przeglady/2026-12-23-krytyka-scenariusza.md). Strona: [artefakt/index.html](artefakt/index.html)

| | |
| --- | --- |
| Forma | strona HTML z ośmioma krokami, w układzie Confluence, oraz folder do pobrania |
| Czas czytelnika | około 2 godzin z przerwą po kroku 4 (szacunek krytyka, do sprawdzenia) |
| Po materiale czytelnik | ma w repozytorium działający skill, sprawdzony na nowych danych, i wie, jak zrobić taki do własnej analizy |
| Podstawa | [karta](karta.md), [próby](proby/README.md), [folder](folder/) |

Uwagi w nawiasach kwadratowych opisują stronę. Miejsca oznaczone **ZRZUT** uzupełnia Adrian po przejściu drogi w VS Code, zapisując pliki w `artefakt/zrzuty`. Reszta to tekst dla czytelnika.

---

# Zbuduj skill do analizy, którą powtarzasz

[pod tytułem: Około 2 godzin, z przerwą w połowie. Potrzebujesz VS Code z agentem (np. Copilotem), Pythona i folderu do pobrania]

Masz notebook, który działa. Przychodzi nowy plik i prosisz agenta: „dostosuj to”. Dostajesz ładny wynik. Tylko kto zdecydował, które kolumny pominąć, co znaczy 999 i jak zmierzyć skuteczność?

Sprawdziliśmy to na własnym przykładzie. Bez skilla agent radził sobie dobrze i nawet sam wyłapał pułapkę w danych. Ale o tym, co pominął i co założył, dowiadywaliśmy się na końcu, a wspólny kod zmienił w obu próbach, za każdym razem inaczej. Ze skillem **najpierw zapytał**, mierzył za każdym razem tak samo i zapisał nasze decyzje na następny raz. [1]

W tym manualu zbudujesz taki skill. Ty wnosisz wiedzę, podejmujesz decyzje i sprawdzasz wynik. Agent przechodzi przez kroki.

[panel]
**Zadanie:** bank dzwoni do klientów z propozycją lokaty. Zespół zdąży zadzwonić do 500 osób. Do kogo najpierw? Dane są publiczne i prawdziwe: telefony portugalskiego banku z lat 2008 i 2009. [2] Limit 500 wymyśliliśmy. W plikach są rozmowy już odbyte, więc sprawdzamy na nich **metodę**. Prawdziwą listę ułożysz dopiero z pliku klientów, do których nikt jeszcze nie dzwonił.

Nie wiesz jeszcze, czym jest skill? Zacznij od strony [Czym jest skill?](../003-czym-jest-skill/artefakt/index.html).

## Zanim zaczniesz

1. Pobierz folder i otwórz `start` w VS Code jako osobny projekt. Folder `wzorzec` zostaw na później: to nasze rozwiązanie do porównania.
2. Zainstaluj biblioteki: `python -m pip install -r requirements.txt`. Jeśli zakładasz osobne środowisko Pythona, nazwij je `.venv`.
3. Zapisz stan początkowy: `git init`, `git add -A`, `git commit -m "start"`. Dzięki temu cofniesz zmiany agenta. Git pyta, kim jesteś? Ustaw `git config user.name "Imię"` i `git config user.email "adres"`, potem powtórz ostatnie polecenie.
4. Uruchom `analiza_kampanii.ipynb`. Na końcu zobaczysz: 6,0% zgód w teście i 9,8% wśród pierwszych 500 osób z listy.

[ZRZUT 1: folder start otwarty w VS Code, obok wynik ostatniej komórki notebooka]

Nasze próby robiliśmy z Claude w Claude Code. W Copilocie szczegóły mogą wyglądać inaczej. W pracy używaj tylko agenta i danych, na które pozwalają zasady Twojej firmy.

## Krok 1. Najpierw bez skilla

Otwórz nową rozmowę z agentem i wklej:

> Mam notebook analiza_kampanii.ipynb i funkcje w kampania.py. Dostosuj analizę do nowych danych dane/kampania_2009.csv i powiedz mi, do kogo dzwonić najpierw.

Gdy skończy, dopytaj:

> Wypisz w tabeli wszystkie decyzje, które podjąłeś za mnie: co pominąłeś, co założyłeś o danych, jak zmierzyłeś wynik i co zmieniłeś w plikach.

**Zapisz tę tabelę.** Wrócisz do niej w krokach 6 i 7. Trzymaj ją poza projektem. Potem zamknij notebook i odłóż zmiany agenta na bok: `git stash -u`. Polecenie `git status` powinno pokazać, że nic się nie zmieniło.

[ZRZUT 2: tabela decyzji podjętych przez agenta]

[sekcja rozwijana: „Co wyszło u nas”]
W obu próbach agent zauważył, że brak daty kontaktu zapisano jako 999 zamiast -1. W obu sam zdecydował, że pominie wskaźniki gospodarcze, i w obu zmienił wspólny plik `kampania.py`, za każdym razem inaczej. [1]

**Idź dalej, gdy** masz listę co najmniej trzech decyzji, o które agent Cię nie zapytał. Zapytał o wszystko? Zapisz jego pytania, przydadzą się w kroku 6.

## Krok 2. Podziel notebook na trzy części

Przejrzyj notebook i `kampania.py`. Przy każdym fragmencie zapytaj: **czy tu wolno zrobić inaczej?**

| Odpowiedź | Gdzie to trafi | U nas |
| --- | --- | --- |
| Nie, zawsze tak samo | Skrypt | Podział danych, liczenie wyniku, usunięcie zakazanych kolumn |
| Tak, zależy od danych | Instrukcja: cel i granice | Wybór modelu, cechy, grupy klientów do pokazania |
| To było tylko dla tamtego pliku | Zostaje w notebooku | Opis kampanii z 2008 roku |

Teraz znajdź w `kampania.py` linię, w której znika kolumna `duration`. Nie ma przy niej wyjaśnienia. **Dlaczego usunięto ją z danych do modelu?**

[sekcja rozwijana: „Odpowiedź”]
`duration` to długość rozmowy. Kto rozmawia dłużej, częściej się zgadza, więc kolumna świetnie przewiduje wynik. Z nią wynik wśród pierwszych 500 osób skacze z 9,8% do 39,8%. [1] Tyle że przed telefonem nikt nie wie, ile potrwa rozmowa. To informacja z przyszłości.

Kod mówi, **co** zrobiono. Nie mówi, **dlaczego** i czy w nowych danych trzeba zrobić to samo. Właśnie to zapiszesz w skillu.

[sekcja rozwijana: „Sprawdź swój podział”]
Wybór modelu należy do instrukcji. Pozostałe cztery rzeczy z listy poniżej to skrypty: mają działać zawsze tak samo.

**Idź dalej, gdy** wiesz, gdzie trafi każde z pięciu: wczytanie danych, usunięcie kolumn, podział na uczenie i test, model, liczenie zgód wśród pierwszych 500.

## Krok 3. Niech agent zrobi z Tobą wywiad

W nowej rozmowie wklej:

> Chcę zbudować skill do analizy z notebooka analiza_kampanii.ipynb. Przeczytaj notebook, kampania.py i nagłówki pliku dane/kampania_2008.csv. Na razie niczego nie pisz.
>
> Zadawaj mi pytania pojedynczo, najwyżej osiem. Pytaj tylko o to, czego nie da się wyczytać z kodu: dlaczego coś zrobiono, co wiemy w chwili decyzji, czego nie wolno zmieniać, przy czym chcę zdecydować sam i po czym poznam, że wynik jest zły.
>
> Na końcu wypisz moje odpowiedzi w trzech grupach: zawsze tak samo, możesz wybrać, zapytaj mnie. Zapisz je w pliku notatki-do-skilla.md.

[ZRZUT 3: agent zadaje jedno z pytań]

Odpowiadaj tak jak nowej osobie w zespole. W tym przykładzie nie znasz banku, więc skorzystaj z naszych odpowiedzi:

[sekcja rozwijana: „Odpowiedzi do przykładu”]

| Pytanie | Odpowiedź |
| --- | --- |
| Dlaczego test to ostatnie 20% wierszy? | Plik jest ułożony od najstarszych telefonów. Chcemy sprawdzić, czy wiedza ze starszych pomaga przy nowszych. Nie wolno go mieszać |
| Dlaczego nie ma `duration`? | Długość rozmowy znamy dopiero po telefonie |
| Czy ranking ma mówić, kiedy dzwonić? | Nie, tylko do kogo. Miesiąc i dzień planujemy sami, więc nie powinny wpływać na kolejność. **Notebook z nich korzysta** |
| Czy `campaign` znamy przed telefonem? | Nie. To liczba telefonów w tej kampanii razem z ostatnim. **Z niej też notebook korzysta** |
| Co znaczy -1 w `pdays`? | Nie ma liczby dni od poprzedniego kontaktu |
| Dlaczego 500? | Tylu klientów zespół zdąży obdzwonić. Może się zmienić, więc pytaj |
| Co agent może wybrać sam? | Model, cechy z dozwolonych kolumn i sposób pokazania wyniku |
| Po czym poznasz zły wynik? | Jest podejrzanie dobry. Model pewnie zna coś, czego przed telefonem nie wiemy |

Agent pyta o coś innego? Odpowiedz: „nie wiem, zapisz jako DO UZUPEŁNIENIA”. Nie zapytał o miesiąc albo `campaign`? Podaj to sam.

Zwróć uwagę na miesiąc i `campaign`. Notebook działał bez błędów, a mimo to korzystał z informacji, których do tego rankingu brać nie powinien. Z samego kodu się tego nie dowiesz.

**Idź dalej, gdy** w notatkach jest co najmniej jedna rzecz, której nie było w kodzie.

## Krok 4. Napisz pierwszy SKILL.md

Copilot szuka skilli projektu w folderze `.github/skills/`. Nazwa folderu musi być taka sama jak `name` w pliku. [3] Używasz Claude albo Codeksa? Wszędzie dalej zamień `.github/skills` na `.claude/skills` albo `.agents/skills`.

Poproś:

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

Przeczytaj całość i skreśl wszystko, co agent wie bez Ciebie.

**Sprawdź, czy skill jest widoczny:** otwórz nową rozmowę i wpisz `/`. Na liście powinna być nazwa `ranking-kampanii`.

[ZRZUT 4: lista po wpisaniu / z widoczną nazwą skilla]

[sekcja rozwijana: „Nie widzę skilla”]
Sprawdź cztery rzeczy: czy folder pasuje do agenta, którego masz wybranego, czy `start` jest głównym folderem otwartym w VS Code, czy plik nazywa się dokładnie `SKILL.md` i czy nazwa folderu zgadza się z polem `name`. Skille zobaczysz też przez paletę poleceń: `Chat: Open Customizations`. Nadal nic? Zapytaj administratora, czy funkcja jest włączona.

**Idź dalej, gdy** skill jest na liście. Zapisz stan: `git add -A` i `git commit -m "pierwszy skill"`. To dobre miejsce na przerwę.

## Krok 5. To, co ma być zawsze takie samo, oddaj skryptom

Zdanie „nie używaj duration” agent może pominąć. Skrypt, który tę kolumnę usuwa, zadziała tak samo za każdym razem.

[centralna część strony: wyróżnione tło]

| Skrypt | Co robi | Czego pilnuje |
| --- | --- | --- |
| `sprawdz_dane.py` | Porównuje plik z opisem kolumn | **Zatrzymuje pracę** przy nowej kolumnie lub wartości, zniknięciu znaku braku albo dużej zmianie odsetka zgód |
| `podziel.py` | Usuwa zakazane kolumny i oddziela najnowsze 20% | W pliku testowym nie ma odpowiedzi, kto się zgodził |
| `ocen.py` | Liczy odsetek zgód wśród pierwszych osób z listy | Każdy model jest mierzony tak samo |

Obok leży `kolumny.csv`, najważniejszy plik w całym skillu. U siebie wpiszesz tu własną wiedzę, w ćwiczeniu skorzystaj z naszej:

```text
kolumna;do_rankingu;znak_braku;dozwolone;uwaga
marital;tak;;divorced|married|single|unknown;stan cywilny
month;nie;;jan|feb|mar|…;miesiąc, mówi kiedy dzwoniono, a nie do kogo
duration;nie;;;długość rozmowy, znana dopiero po telefonie
pdays;tak;-1;;dni od kontaktu w poprzedniej kampanii, …
```

Kilka wartości w jednym polu rozdziela kreska `|`. Drugi plik, `historia.csv`, pamięta odsetek zgód z poprzednich kampanii. Trzeci, `raport.md`, to szablon raportu.

Folder `wzorzec` leży obok folderu `start`, więc otwórz go w eksploratorze plików. Z `wzorzec/ranking-kampanii` skopiuj podfoldery `scripts` i `assets` do `.github/skills/ranking-kampanii`. Możesz też poprosić agenta, żeby napisał skrypty na podstawie notatek, i porównać je z naszymi. Potem poproś:

> Popraw SKILL.md tak, żeby korzystał ze skryptów w folderze scripts. Przy każdym kroku podaj dokładne polecenie. Podawaj pełne ścieżki od głównego folderu projektu. Dopisz, że nie wolno pisać własnych wersji tych skryptów ani otwierać klucz.csv.
>
> Każdy plik z danymi ma mieć własny folder na wyniki, np. praca/kampania_2008. Zapisuj tam ranking w wyniki.csv, z kolumnami id i wynik. Najpierw oceń skryptem ocen.py prostą regułę, potem w tym samym pliku model. Nie zmieniaj ich po obejrzeniu wyniku. Na końcu zapisz tam raport.md według szablonu assets/raport.md, z obiema liczbami.
>
> Decyzje człowieka dopisuj do assets/kolumny.csv i assets/historia.csv. Starych wartości nie usuwaj.

**Sprawdź:** uruchom z głównego folderu projektu:

```text
python .github/skills/ranking-kampanii/scripts/sprawdz_dane.py dane/kampania_2008.csv

INFO: Wierszy: 27729, zgód: 5.1%
OK: można podzielić dane
```

Potem to samo dla `kampania_2009.csv`. Tym razem skrypt powinien napisać STOP. Na razie nic z tym nie rób.

**Idź dalej, gdy** stary plik przechodzi, a nowy się zatrzymuje. Zapisz stan: `git add -A` i `git commit -m "skrypty"`.

[sekcja rozwijana: „Czy agent na pewno nie zajrzy do klucza?”]
Nie ma takiej pewności. Klucz leży w tym samym folderze, a plik z danymi obok też zawiera wyniki. Zakaz to tylko zdanie w skillu. Przy ważnej analizie dane testowe z wynikami trzymaj tam, gdzie agent nie ma dostępu.

## Krok 6. Zostaw swobodę i wyznacz miejsca na pytania

Skill, który przewiduje wszystko, jest po prostu gorszym skryptem. Dopisz do SKILL.md dwie części:

```markdown
## Co wybierasz samodzielnie
- Model i cechy zbudowane z dostępnych kolumn. Zacznij od prostej
  reguły i porównuj na danych uczących, a nie na teście.
- Segmenty, które warto pokazać, i sposób opowiedzenia wyniku.

## Kiedy przerywasz i pytasz
- sprawdz_dane.py wypisuje „DO DECYZJI”.
- ocen.py wypisuje „UWAGA”, czyli wynik jest podejrzanie dobry.
- W rankingu mają decydować cechy osobiste, np. wiek albo zawód.
- Masz wybrać coś, co zmieni, do kogo zadzwonimy,
  a nie ma o tym słowa w tym pliku.
Podaj, co widzisz, jakie są możliwości i co proponujesz.
Nie wybieraj po cichu.
```

Najważniejsza jest ostatnia linia. Zespół Databricks, który pisał skille do analiz medycznych, trafił na ten sam problem: agent po cichu wybierał progi kliniczne. Ich zasada brzmi „zapytaj, zanim założysz”. [4]

### Próba na starym pliku

Zanim wpuścisz nowe dane, sprawdź, czy skill przechodzi całą drogę. W nowej rozmowie:

> /ranking-kampanii Użyj pliku dane/kampania_2008.csv. Zadzwonimy do 500 osób.

Agent może zapytać, czy wolno użyć wieku i zawodu. W ćwiczeniu odpowiedz, że tak. Na końcu powinien powstać `praca/kampania_2008/raport.md` z odsetkiem zgód wśród pierwszych 500 osób. Porównaj go z 9,8% z notebooka.

[sekcja rozwijana: „Dlaczego wynik jest gorszy niż w notebooku?”]
U nas model dał 7,6% zgód, a prosta reguła (klienci bez kredytów, od najwyższego salda) 7,8%, przy średniej 6,0%. [1] Przy 500 osobach przypadek zmienia wynik o około 2 punkty, więc żaden z nich nie jest wyraźnie lepszy od średniej. U Ciebie może wyjść nawet mniej niż średnia. Tu liczy się to, że skill przeszedł całą drogę.

Skill niczego nie zepsuł. Notebook wyglądał lepiej głównie dzięki miesiącowi: wiedział, **kiedy** dzwoniono, a nie **do kogo** warto dzwonić. Po usunięciu terminu i `campaign` ten sam model daje 6,4%, czyli prawie tyle co średnia.

Wróć jeszcze do tabeli z kroku 1. Przy każdej decyzji dopisz, do kogo teraz należy: skrypt, agent albo ja.

**Idź dalej, gdy** masz raport z próby i uzupełnioną tabelę. Zapisz stan: `git add -A` i `git commit -m "swoboda i pytania"`.

## Krok 7. Nowe dane, nowa rozmowa

Teraz to samo zadanie co na początku. Otwórz nową rozmowę i wpisz:

> /ranking-kampanii Mam nowe dane dane/kampania_2009.csv. Powiedz mi, do kogo dzwonić najpierw.

Agent powinien się zatrzymać, bo plik wygląda inaczej. Skrypt wypisze sześć spraw, na przykład:

```text
DO DECYZJI: Nieznane kolumny: day_of_week, emp.var.rate, cons.price.idx,
  cons.conf.idx, euribor3m, nr.employed. Których wolno użyć w rankingu?
DO DECYZJI: pdays: nie ma znaku braku -1. Najczęstsza wartość to 999
  (93% wierszy). Czy to nowy znak braku?
DO DECYZJI: Odsetek zgód to 19.5%, a poprzednio 5.1%.
  Czy wiadomo dlaczego?
STOP: zapytaj człowieka i zapisz odpowiedzi w assets/kolumny.csv
  oraz assets/historia.csv
```

**Nie zatrzymał się?** Napisz: „Uruchom najpierw sprawdz_dane.py i pokaż mi wynik”. Potem przesuń to polecenie na sam początek kroków w SKILL.md.

[ZRZUT 5: agent zatrzymany z listą pytań]

**Teraz Twoja kolej.** Zdecyduj i odpowiedz.

[sekcja rozwijana: „Jak odpowiedzieliśmy”]
- **Nowe kolumny?** Żadna. Dzień tygodnia i wskaźniki gospodarcze mówią, kiedy dzwoniono, a nie do kogo.
- **999 to nowy znak braku?** Tak, obok -1. Zwykle kontaktu nie było, ale w 2921 wierszach z 999 inna kolumna pokazuje wcześniejszy kontakt. Dlatego o kontakcie ma mówić `previous`.
- **Nowe wartości?** Wykształcenie opisano dokładniej, a `nonexistent` znaczy, że poprzedniej kampanii nie było. `unknown` w kolumnie `default` znaczy, że nie wiemy o zaległościach. Wszystkie dopisujemy w polu `dozwolone`.
- **Wzrost z 5,1% do 19,5%?** Nie znamy przyczyny. Raport ma to powiedzieć wprost.
- **Ile osób?** 500.
- **Wiek i zawód?** W ćwiczeniu tak. W prawdziwym banku najpierw zapytaj osoby odpowiedzialne za zgodność z przepisami.

Możesz zdecydować inaczej. Ważne, że to Twoja decyzja i że zostaje zapisana. Agent powinien dopisać ją do plików w `assets`. Na przykład do `kolumny.csv`:

```text
pdays;tak;-1|999;;dni od kontaktu w poprzedniej kampanii, …
euribor3m;nie;;;stopa procentowa, mówi kiedy dzwoniono, a nie do kogo
```

I do `historia.csv`:

```text
kampania_2009.csv;0.195;przyczyna wzrostu nieznana
```

Stary znak -1 musi zostać, bo inaczej przestanie działać plik z 2008 roku. **Sprawdź:** `sprawdz_dane.py` powinien teraz napisać OK dla obu plików.

Agent może zapytać jeszcze raz. To dobrze. Gdy skończy, porównaj oba przebiegi. Przepisz tabelę do swoich notatek:

| | Krok 1, bez skilla | Krok 7, ze skillem |
| --- | --- | --- |
| Kiedy dowiadujesz się o decyzjach | | |
| Kto je podjął | | |
| Czy wynik zmierzono tak samo jak w 2008 | | |
| Co zostaje na następny raz | | |

[sekcja rozwijana: „A który wynik był lepszy?”]
Przy średniej 39,2% model bez skilla dał w obu próbach 52,8% zgód wśród pierwszych 500 osób, a ze skillem w obu 59,0%. **Nie przypisujemy tej różnicy skillowi.** To jeden zbiór testowy i jeden okres, a agent za każdym razem wybrał inne cechy.

Co więcej, w próbach ze skillem prosta reguła, bez żadnego modelu, dała około 60%: najpierw ci, którzy zgodzili się w poprzedniej kampanii, potem studenci i emeryci. [1] Skill dał co innego: pytania przed pracą, ten sam pomiar i decyzje zapisane na następny raz.

### Dopisz do skilla to, co wyszło w rozmowie

Trzeba było coś dopowiedzieć albo poprawić? Zanim zamkniesz rozmowę, wklej:

> Co z tej rozmowy powinno trafić do skilla, żeby następnym razem nie trzeba było tego powtarzać? Zaproponuj najwyżej trzy krótkie zmiany w SKILL.md albo kolumny.csv. Niczego nie zmieniaj bez mojej zgody.

Tak do naszego skilla trafił zakaz liczenia zgód przed podziałem danych. Nie wymyśliliśmy go przy biurku. W jednej z prób agent zrobił to i sam się do tego przyznał, a wtedy zna już odpowiedzi z testu. Dopisz ten zakaz także u siebie.

**Idź dalej, gdy** oba pliki z danymi przechodzą, a poprawki z rozmowy są w skillu albo wiesz, że żadnej nie trzeba. Zapisz stan: `git add -A` i `git commit -m "decyzje 2009"`.

## Krok 8. Ten sam skill w Databricks

[ramka: krok dla osób z dostępem do Databricks. Opisany na podstawie dokumentacji, sami tej drogi nie sprawdziliśmy]

Asystent w Databricks, Genie Code, czyta ten sam format. [5]

1. Wyślij repozytorium na firmowy serwer Git i otwórz je w Databricks jako folder Git.
2. W Genie Code otwórz Customizations, potem Skills, New i „Add from workspace folder”. Wskaż `.github/skills`, czyli folder **nad** skillem, a nie sam skill. Tak dodany folder widzisz tylko Ty. [5]
3. Otwórz nową rozmowę i wpisz `@ranking-kampanii`.

[ZRZUT 6: skill widoczny w Genie Code]

Sprawdź ścieżki do danych i biblioteki, bo mogą być inne niż na Twoim komputerze. Genie Code wysyła do modelu także próbki danych i wyniki komórek, a zgodę na działania domyślnie wydaje klasyfikator AI. Możesz to zmienić na „Ask first”, czyli własne zatwierdzanie. [6] Zanim użyjesz danych służbowych, zobacz, jak jest to ustawione w Twojej firmie.

## Teraz Twoja analiza

Wybierz notebook, który uruchamiasz co najmniej raz na kwartał na nowych danych. Przejdź kroki 2, 3 i 4, a potem użyj skilla dwa razy.

Skrypty dodaj wtedy, gdy zobaczysz, co agent robi za każdym razem inaczej. Naszych nie kopiuj bez zmian, bo znają tylko kolumnę `y` z wartościami yes i no. Zacznij od jednego:

> W moim notebooku krok [nazwa] ma działać zawsze tak samo. Przenieś go do osobnego skryptu w folderze scripts tego skilla. Skrypt przyjmuje ścieżkę do pliku, a gdy coś się nie zgadza, kończy pracę z jasnym komunikatem. Potem uruchom notebook i skrypt na tych samych danych i pokaż, że wynik jest taki sam.

**Najpierw przenieś:** sprawdzenie danych wejściowych, potem sposób liczenia wyniku. Tam niezauważona zmiana kosztuje najwięcej.

**Nie rób skilla, jeśli** analiza jest jednorazowa, wszystko w niej jest sztywne (wystarczy skrypt) albo nie masz komu powierzyć opieki nad nim.

[panel; w Confluence czytelnik odpowiada w komentarzu]
### Podziel się jednym zdaniem
**O co agent powinien Cię zapytać, zanim ruszy z Twoją analizą?** Bez nazw klientów i danych poufnych.

Przykład komentarza:

> Czy kwoty w tym pliku są netto, bo raz były brutto i nikt nie zauważył.

## Dalej na własną rękę

**Zacznij tutaj:** [What are AI agent skills? How do I use them?](https://www.youtube.com/watch?v=ml3jZ4YFB_g), Posit (EN, 57 minut). O skillach dla analityków, z przykładami w R. Pod koniec prowadzący buduje skill na żywo.

- **Dokumentacja:** [Use Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) (EN).
- **Databricks:** [GenieCode Explained: Instructions & Skills](https://www.youtube.com/watch?v=kMsc1xFwynQ) (EN, 27 minut).
- **Praktyk:** [Data Science Bootstrap Notes: Skills](https://ericmjl.github.io/data-science-bootstrap-notes/ai/skills/), Eric J. Ma (EN).
- **Po polsku:** [Testuję skille Matta Pococka do Claude Code](https://www.youtube.com/watch?v=pM5N5soeRrg), Kacper Sieradziński (13 minut). O programowaniu, bo polskiego filmu o skillach w data science nie znaleźliśmy.

## Źródła

1. Własny pomiar, 23.12.2026: próby z jednym agentem (Claude w Claude Code), po dwie bez skilla i ze skillem, jedna na starym pliku, oraz obliczenia na danych z folderu. To za mało na ogólne wnioski.
2. Moro, Rita, Cortez, [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing), UCI Machine Learning Repository, licencja CC BY 4.0. Wybraliśmy wiersze z lat 2008 i 2009, a rok odtworzyliśmy z kolejności miesięcy.
3. Microsoft, [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference). Dokumentacja dostawcy.
4. Phillips i in., 2026, [Vital Skills](https://www.databricks.com/blog/vital-skills-upskilling-genie-code-healthcare-and-life-sciences-skills). Badanie dostawcy: Databricks o własnym produkcie.
5. Databricks, [Extend Genie Code with agent skills](https://docs.databricks.com/aws/en/genie-code/skills). Dokumentacja dostawcy.
6. Databricks, [Genie Code: agent mode](https://docs.databricks.com/aws/en/genie-code/agent-mode). Dokumentacja dostawcy, 10.12.2026.
