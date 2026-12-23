# Scenariusz 004: Agent napisał kod. Co zdecydował za Ciebie?

Status: **zaakceptowany przez Adriana (2026-12-23), [strona](artefakt/index.html) i [ściąga](artefakt/sciaga.html) gotowe do odbioru**. Raport: [przeglądy](przeglady/2026-12-23-krytyka-scenariusza.md)

| | |
| --- | --- |
| Forma | strona HTML w układzie Confluence, a do niej ściąga A4 do druku |
| Czas czytelnika | około 12 minut czytania, potem 20–30 minut na dashboard (szacunek) |
| Po materiale czytelnik | rozpoznaje, na którym z czterech etapów pracuje, buduje z agentem dashboard kursów walut, sprawdza go na znanych liczbach i znajduje w wyniku decyzję, której nie zlecił |
| Wiedza | [wiedza.md](wiedza.md), próby: [proby.md](proby.md) |

Uwagi w nawiasach kwadratowych opisują stronę. Reszta to tekst dla czytelnika.

---

# Agent napisał kod. Co zdecydował za Ciebie?

Arjan z kanału ArjanCodes od lat uczy, jak pisać porządny kod. W grudniu, po tygodniu z nowym narzędziem, ogłosił, że żegna się z VS Code. W środku jego ekranu jest teraz rozmowa z agentem, a kod to panel z boku [1]. Według niego część widzów od razu przestała subskrybować kanał, a inni pytali, czy jakość się jeszcze liczy [2].

Nie musisz zmieniać edytora ani wybierać strony w tym sporze. Tak samo można dziś pracować w VS Code z Copilotem. Pokażemy to na jednej małej funkcji.

## 1. Zadanie

Raport potrzebuje kwot w złotych. W repo jest już funkcja `pobierz_kurs(waluta, data)`, która pyta API NBP o kurs średni z danego dnia. Brakuje funkcji, która przeliczy euro na złote.

Tak małą funkcję szybciej napiszesz sam. Wybraliśmy ją, bo cała mieści się na ekranie. W zmianie na dziesięć plików podobnych decyzji jest więcej i trudniej je zauważyć.

## 2. Cztery etapy, to samo zadanie

Etapy opisał Arjan [1]. Resztę tabeli dodaliśmy my.

| Etap | Gdzie w VS Code | Co robisz z naszą funkcją | Co łatwo przeoczyć |
| --- | --- | --- | --- |
| **1. Piszę sam** | edytor | Wpisujesz `return kwota * pobierz_kurs("EUR", data)` | Sobotę, jeśli o niej nie pomyślisz |
| **2. AI podpowiada** | podpowiedzi i pytania w czacie | Pytasz o przeliczanie walut i wklejasz odpowiedź | Czat może nie wiedzieć, że `pobierz_kurs` już istnieje |
| **3. Agent zmienia pliki** | agent w widoku czatu | Zlecasz funkcję z testami i czytasz zmiany | Decyzje ukryte w działającym kodzie |
| **4. Prowadzę agentów** | okno agentów [10] | Jeden agent pisze funkcję, drugi podpina ją do raportu, Ty sprawdzasz wyniki | Czy obaj przyjęli tę samą regułę na sobotę |

Czwarty etap ma cenę, o której mówi sam Arjan: widzi jedną zmianę naraz i traci obraz całości. Na jego stronie agent dodawał kolejne karty od nowa, zamiast użyć istniejących [1].

[panel]
**Wyższy numer nie znaczy lepiej.** Jednego dnia możesz pracować na wszystkich czterech etapach. Dobierasz etap do zadania i do tego, czy umiesz sprawdzić wynik.

## 3. Zlecamy. Co zdecydował agent?

Daliśmy agentowi takie zlecenie:

> Dodaj w kursy.py funkcję, która przelicza kwotę w euro na złote po kursie NBP z podanego dnia. Dopisz testy i je uruchom.

Po około 20 sekundach mieliśmy kod, a wszystkie testy przechodziły. Oto zmiana, bez testów i opisu funkcji. `Decimal` to dokładne liczby dziesiętne, używane do pieniędzy, a `quantize` zaokrągla.

```diff
+from decimal import ROUND_HALF_UP, Decimal
 
 def pobierz_kurs(waluta: str, data: dt.date) -> float:
     ...
     odpowiedz.raise_for_status()
     return odpowiedz.json()["rates"][0]["mid"]
+
+def eur_na_pln(kwota: Decimal | int | float | str, data: dt.date) -> Decimal:
+    kurs = Decimal(str(pobierz_kurs("EUR", data)))
+    return (Decimal(str(kwota)) * kurs).quantize(
+        Decimal("0.01"), rounding=ROUND_HALF_UP)
```

**Zanim przewiniesz, znajdź co najmniej trzy decyzje, których nie było w zleceniu.** Trzy pytania na start:

- Co się stanie, gdy ktoś poda sobotę?
- Jaki typ zwraca stara funkcja, a jaki nowa?
- Co się dzieje z trzecim miejscem po przecinku?

[trzy sekcje rozwijane; nagłówkiem jest pytanie]

**Co się stanie, gdy ktoś poda sobotę?**
W sobotę 19 grudnia 2026 NBP nie opublikował tabeli i API odpowiada błędem 404 [3]. Nowa funkcja też kończy się błędem, więc raport się zatrzyma. Agent tego nie ukrył: napisał o tym w podsumowaniu i zapytał o regułę. Testy przechodzą, choć nikt jeszcze nie ustalił, co robić w sobotę. Kurs z piątku to 4,4470, a z poniedziałku 4,4290. Przy 10 000 euro różnica wynosi 180 zł.

**Jaki typ zwraca stara funkcja, a jaki nowa?**
Stara `float`, nowa `Decimal`. Do pieniędzy to rozsądny wybór. Jeśli jednak raport doda wynik do zwykłej liczby `float`, Python zgłosi błąd.

**Co się dzieje z trzecim miejscem po przecinku?**
Każdy wynik jest zaokrąglany do grosza. Gdy raport zsumuje tysiące pozycji, suma zaokrąglonych kwot może się różnić od zaokrąglonej sumy.

Widzisz jeszcze inną decyzję, na przykład to, że kwotę można podać jako tekst? Też się liczy. Rozwinęliśmy te trzy, bo zmieniają wynik raportu.

[mały druk] Zlecenie powtórzyliśmy trzy razy, za każdym razem z nowym agentem Claude, nie z Copilotem. Agenci mogli widzieć instrukcje naszego projektu. Te trzy decyzje wypadły tak samo. O sobocie agent napisał za każdym razem, o niezgodnym typie raz. Testy używały udawanych odpowiedzi NBP.

## 4. Doprecyzowujemy i pojawia się nowa luka

Drugie zlecenie zawiera reguły, których zabrakło:

> Dodaj w kursy.py funkcję eur_na_pln(kwota, data), która przelicza euro na złote po kursie średnim NBP.
> - Dzień bez tabeli: weź ostatni wcześniejszy kurs, najwyżej 7 dni wstecz. Jeśli go nie ma, zgłoś błąd.
> - Zwróć kwotę i datę użytego kursu.
> - Licz na Decimal, zaokrąglij do grosza, połówki w górę.
> - Nie zmieniaj funkcji pobierz_kurs.
>
> Testy: zwykły piątek, sobota, brak kursu przez 8 dni. Uruchom je.
> **Na końcu wypisz decyzje, których nie podałem, a które podjąłeś.**

Sobota działa, testy przechodzą. Agent dołączył listę dziesięciu własnych decyzji.

[sekcja rozwijana: „Zobacz trzy z dziesięciu”; teksty skrócone]

- „Tylko 404 oznacza brak tabeli. Inne błędy przerywają działanie, żeby awaria NBP nie dała po cichu starszego kursu”.
- „Kurs z danego dnia, nie z poprzedniego dnia roboczego. Jeśli raporty mają służyć rozliczeniom, trzeba to potwierdzić”.
- **„Data dzisiejsza przed publikacją tabeli nie jest osobno blokowana. Funkcja weźmie ostatni dostępny kurs. Widać to tylko po zwróconej dacie”.**

Zatrzymaj się przy decyzji o dzisiejszej dacie: funkcja nie traktuje jej osobno. 23 grudnia o 11:16 zapytaliśmy NBP o kurs z tego samego dnia. Tabeli jeszcze nie było, więc API odpowiedziało tak samo jak w sobotę: 404 [3]. Funkcja uznałaby to za dzień bez tabeli i wzięła kurs z 22 grudnia. Przed trzynastą tabela już była, z kursem 4,4388. Ten sam raport pokazałby rano 44 316 zł, a po południu 44 388 zł za te same 10 000 euro.

Agent zrobił dokładnie to, co napisaliśmy, więc luka była w naszym zleceniu. Zamyka ją jedna reguła, na przykład:

> Dzisiejsza data bez tabeli: zgłoś błąd, nie bierz wczorajszego kursu.

Równie dobra może być inna: weź wczorajszy kurs i pokaż jego datę w raporcie. Wybiera ten, kto odpowiada za raport.

[panel wyróżniony, centralny punkt strony]
**Kod może napisać agent. Reguły ustalasz Ty.** Do zlecenia dopisz:

> Na końcu wypisz decyzje, których nie podałem, a które podjąłeś.

Lista może być niepełna, więc nie zastąpi czytania zmian. Podpowiada, gdzie zacząć.

[mały druk] Drugie zlecenie wykonaliśmy raz. Rada o liście decyzji pochodzi z naszych prób, nie z badań. Dokumentacja VS Code proponuje podobną prośbę jeszcze przed pisaniem kodu [8].

## 5. Teraz Ty: dashboard kursów walut

Zbuduj z agentem stronę, na której wybierasz waluty i okres, a widzisz wykres i statystyki. Dane są publiczne, API NBP nie wymaga konta ani klucza, a wynik to jeden plik HTML, który otwierasz dwuklikiem.

[zrzut dashboardu pierwszego agenta, EUR i USD za rok; w sekcji rozwijanej zrzut drugiego]

1. **Przygotuj pusty folder.** Otwórz go w VS Code i uruchom w nim `git init`. Po każdej działającej wersji zrób commit, żeby mieć do czego wrócić.
2. **Otwórz agenta.** Naciśnij Ctrl+Alt+I i zacznij nowy czat. Ustaw: Session Target „Copilot”, Agent „Agent”, Permissions „Manual permissions” [7]. Nie masz tych opcji? Mogą być wyłączone w Twojej firmie. Wklej wtedy zlecenie do zwykłego czatu i zapisz odpowiedź jako `kursy.html`.
3. **Wklej zlecenie.**

   > Zbuduj w tym folderze jeden plik kursy.html: dashboard kursów walut z API NBP (tabela A, https://api.nbp.pl).
   >
   > Wynik:
   > - Wybieram jedną lub kilka walut (EUR, USD, CHF, GBP) i okres: 30 dni, 90 dni, rok albo własne daty.
   > - Widzę wykres kursów w czasie, a dla każdej waluty: ostatni kurs z datą, najniższy i najwyższy z datami, średnią i zmianę w procentach.
   >
   > Reguły:
   > - W weekendy i święta NBP nie publikuje kursów. Nie dopisuj brakujących dni. Pokaż, z ilu notowań liczysz statystyki.
   > - Gdy API zwróci błąd, pokaż komunikat. Nigdy nie wstawiaj przykładowych ani starych danych.
   > - Jedno zapytanie obejmuje najwyżej 93 dni. Dłuższy okres podziel.
   >
   > Nie używaj zewnętrznych bibliotek ani żadnych adresów poza api.nbp.pl. Plik ma działać po dwukrotnym kliknięciu.
   >
   > Sprawdź: EUR od 14 do 23 grudnia 2026 to 8 notowań, najniższy kurs 4,4290 (21 grudnia), najwyższy 4,4677 (16 grudnia).
   >
   > Na końcu wypisz decyzje, których nie podałem, a które podjąłeś.

4. **Czytaj, na co się zgadzasz.** Agent pyta przed uruchomieniem narzędzi, ale pliki w folderze może zmieniać bez pytania [7]. Nawet wśród programistów, którzy deklarują staranne czytanie kodu, 61% często zatwierdza jakieś działania agenta bez uważnego sprawdzenia [5].
5. **Sprawdź wynik na liczbach, które znasz.** Otwórz plik, wybierz EUR i daty od 14 do 23 grudnia 2026. Masz zobaczyć 8 notowań, najniższy kurs 4,4290 i najwyższy 4,4677. Potem wybierz sam weekend, 19–20 grudnia. Strona ma powiedzieć, że nie ma notowań, a nie pokazać zero albo pusty wykres.
6. **Przeczytaj listę decyzji** i zmień jedną, z którą się nie zgadzasz.

[sekcja rozwijana: „Co zdecydowali nasi agenci?” – otwórz po własnej próbie]

To samo zlecenie dostało dwóch agentów. Oba dashboardy przeszły sprawdzian z kroku 5 na żywych danych NBP, a jednak się różnią:

| Decyzja | Agent 1 | Agent 2 |
| --- | --- | --- |
| Kilka walut naraz | jeden wspólny wykres i przełącznik na zmianę w % | osobny wykres dla każdej waluty, każdy z własną skalą |
| Sam weekend | komunikat o błędzie i przycisk „Spróbuj ponownie” | spokojna informacja, że NBP nic nie opublikował |
| „Zmiana w procentach” | od pierwszego do ostatniego notowania w okresie | tak samo |

Na wspólnym wykresie EUR i USD widać, która waluta jest droższa. Na osobnych lepiej widać wahania każdej z nich, ale łatwo uznać, że obie zmieniły się tak samo, choć przez rok euro zdrożało o 5,00%, a dolar o 15,88%. Żaden wybór nie jest błędem. Trzeba tylko wiedzieć, że ktoś go dokonał.

[mały druk] Dwie próby, agent Claude, nie Copilot. Agenci nie mieli dostępu do API i sami to napisali. Na żywych danych sprawdziliśmy strony osobno, 23 grudnia 2026.

**Rozbuduj go jednym poleceniem.** Pomysły: porównanie dwóch okresów, średnia z 7 notowań, eksport do CSV, cena złota z tego samego API. Za każdym razem dopisz reguły dla nietypowych przypadków i to samo ostatnie zdanie.

**Potem zrób to we własnym repo.** Wybierz jedną funkcję w jednym pliku, który ma testy. Przeczytaj zmiany i szukaj osłabionych testów, zmian ponad prośbę i logiki, której nie umiesz wyjaśnić [6]. W 9 z 13 obserwowanych sesji doświadczeni programiści sprawdzali każdą zmianę [4]. Przy większej albo niejasnej zmianie zacznij od polecenia `/plan` i popraw plan, zanim powstanie kod [8].

**Szablon na kolejne zlecenia**

> Zbuduj albo zmień: [jedna rzecz i miejsce].
> Wynik: [co ma być widać albo co ma działać].
> Reguły: [brak danych, błąd, dzisiejsza data].
> Nie używaj, nie zmieniaj: [granice].
> Sprawdź: [przypadek, którego wynik znasz].
> Na końcu wypisz decyzje, których nie podałem, a które podjąłeś.

**Podziel się w komentarzu:** jaką decyzję podjął za Ciebie agent?

## 6. Kiedy zostać przy klawiaturze

- Zmiana jest mała i dokładnie wiesz, jaka [6].
- Nie umiesz sprawdzić wyniku, a pomyłka kosztuje, na przykład w logowaniu albo rozliczeniach [6].
- Dwie–trzy poprawki nie zbliżyły agenta do celu [6].
- Uczysz się czegoś nowego. W badaniu na 52 osobach, głównie początkujących, grupa z asystentem AI wypadła w teście zrozumienia gorzej: 50% wobec 67% [9]. Był to czat, nie agent. W małych podgrupach lepiej wypadali ci, którzy prosili AI o wyjaśnienia, niż ci, którzy zlecali całość.

## Dalej na własną rękę

**Zacznij tutaj:** [I'm Finally Saying Goodbye to VS Code](https://www.youtube.com/watch?v=rwg_FHx0fJg), ArjanCodes (EN, 13 minut). Od 8:03 mówi, co stracił.

- **Materiały dostawcy:** [Best practices for using AI in VS Code](https://code.visualstudio.com/docs/agents/best-practices) (EN).
- **Kurs:** [Agent Foundations](https://code.visualstudio.com/learn/foundations/approvals-autonomy-and-context-budget), seria krótkich lekcji VS Code z filmami (EN).
- **Podcast:** [AI nie zastępuje myślenia o kodzie. Na szczęście](https://opanuj.ai/podcast/odcinek/ai-nie-zastepuje-myslenia-o-kodzie-na-szczescie), Opanuj.AI (PL, listopad 2026). O decyzjach, które agent podejmuje po cichu.
- **Wywiad:** [Programowanie w epoce AI](https://opanuj.ai/podcast/odcinek/programowanie-w-epoce-ai-z-claude-code-cursorem-i-copilotem-gosc-dawid-sibinski), Dawid Sibiński w Opanuj.AI (PL, marzec 2026). O pracy z agentem w dużym kodzie.
- **Dwa głosy w sporze:** Arjan odpowiada na krytykę w [I Owe You an Explanation](https://www.youtube.com/watch?v=Baf16HEMEnk) (EN, 9 minut), a Simon Willison mówi, [kiedy ufa kodowi od AI](https://simonwillison.net/2026/Mar/14/pragmatic-summit/) (EN, marzec 2026). Debaty, w której obie strony siedzą przy jednym stole, nie znaleźliśmy.

## Źródła

[lista numerowana; numer w tekście prowadzi tutaj, a strzałka przy źródle wraca do tekstu]

1. ArjanCodes, 18 grudnia 2026, [I'm Finally Saying Goodbye to VS Code](https://www.youtube.com/watch?v=rwg_FHx0fJg). Praktyk: używał T3 Code od tygodnia.
2. ArjanCodes, 22 grudnia 2026, [I Owe You an Explanation](https://www.youtube.com/watch?v=Baf16HEMEnk). Praktyk: reakcje widzów w jego relacji.
3. Narodowy Bank Polski, [API kursów walut](https://api.nbp.pl/). Dokumentacja i odpowiedzi API z 23 grudnia 2026; kursy EUR z tabeli A.
4. Huang i in., 2025, [Professional Software Developers Don't Vibe, They Control](https://arxiv.org/abs/2512.14012). Badanie: 13 obserwacji i 99 ankiet.
5. Wu i in., 2026, [From Delegation to Action Approval](https://arxiv.org/abs/2611.10058). Badanie: ankieta, deklaracje 203 osób.
6. Microsoft, 2026, [Best practices for using AI in VS Code](https://code.visualstudio.com/docs/agents/best-practices). Dokumentacja dostawcy.
7. Microsoft, 2026, [Complete your first task with an agent](https://code.visualstudio.com/docs/agents/quickstart). Dokumentacja dostawcy.
8. Microsoft, 2026, [Plan work with agents in VS Code](https://code.visualstudio.com/docs/agents/run/planning). Dokumentacja dostawcy.
9. Shen i Tamkin, 2026, [How AI Impacts Skill Formation](https://arxiv.org/abs/2601.20245). Badanie dostawcy (Anthropic): 52 osoby, jedna biblioteka Pythona.
10. Microsoft, 2026, [Agents window](https://code.visualstudio.com/docs/agents/run/agents-window). Dokumentacja dostawcy.

---

# Ściąga (jedna strona A4)

**Kod może napisać agent. Reguły ustalasz Ty.**


## Co wpisać do zlecenia

| Część | Co podajesz | Przykład: dashboard kursów walut |
| --- | --- | --- |
| Zbuduj albo zmień | Jedna rzecz i miejsce | Jeden plik kursy.html z danymi z API NBP |
| Wynik | Co ma być widać albo co ma działać | Wykres, ostatni kurs, minimum, maksimum, średnia, zmiana w % |
| Reguły | Brak danych, błąd, dzisiejsza data | Weekend: nie dopisuj dni. Błąd API: pokaż komunikat, nie wstawiaj starych danych |
| Granice | Czego nie używać i nie zmieniać | Bez zewnętrznych bibliotek i adresów poza api.nbp.pl |
| Sprawdź | Przypadek, którego wynik znasz | EUR, 14–23 grudnia 2026: 8 notowań, od 4,4290 do 4,4677 |

I zawsze na końcu:

> Na końcu wypisz decyzje, których nie podałem, a które podjąłeś.

Lista może być niepełna. Podpowiada, gdzie zacząć czytanie zmian, ale go nie zastąpi.

## Zanim zlecisz

- Zrób commit, żeby mieć do czego wrócić.
- Ustaw „Manual permissions”. Agent zapyta przed uruchomieniem narzędzi, ale pliki w folderze może zmieniać bez pytania.
- Większa albo niejasna zmiana: zacznij od **/plan** i popraw plan, zanim powstanie kod.

## Czego szukać w zmianach

- Co się stanie, gdy danych nie ma albo jeszcze nie ma?
- Jaki typ zwraca stary kod, a jaki nowy?
- Gdzie i kiedy wynik jest zaokrąglany?
- Czy testy nie zostały osłabione?
- Czy są zmiany ponad prośbę albo logika, której nie umiesz wyjaśnić?

## Kiedy zostać przy klawiaturze

- Zmiana jest mała i dokładnie wiesz, jaka.
- Nie umiesz sprawdzić wyniku, a pomyłka kosztuje.
- Dwie–trzy poprawki nie zbliżyły agenta do celu.
- Uczysz się czegoś nowego. Proś wtedy o wyjaśnienia, a nie o całość.
