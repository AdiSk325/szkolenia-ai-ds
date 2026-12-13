# Scenariusz: AI 101 w 5 minut: jak to działa i gdzie się myli

Film pomocniczy do modułu 01 AI 101. Czytaj zdania tak, jak są zapisane. Każda scena to osobny plik nagrania (np. `01-pokaz.wav`), a między zdaniami zostaw krótką pauzę, około pół sekundy: po niej skrypt rozpoznaje, kiedy pokazać kolejny element obrazu.

Długość: około 4:47 (czasy poniżej z ostatniego `film.py timing`). Narracja: 561 słów.

Wskazówki do czytania:

- Tempo spokojne, jak w rozmowie z jedną osobą. Około 140 słów na minutę.
- Liczby czytaj tak, jak są zapisane słownie w tekście.
- Po dwukropku krótka pauza, po kropce na końcu sceny dłuższa.
- Jeśli zdanie nie brzmi naturalnie w Twoich ustach, zmień je w `zrodlo/sceny.json` i uruchom `film.py timing`. Obraz dopasuje się sam.

## 01. Pokaz  ·  0:00–0:20

*Obraz:* Makieta okna czatu (ogólna, bez logo). Wklejony akapit, prośba o streszczenie, poprawna odpowiedź z zielonym znaczkiem. Druga prośba o liczbę słów, pewna odpowiedź „72 słowa”, potem licznik edytora pokazuje 60 i czerwony krzyżyk.

*Plik nagrania:* `01-pokaz.wav`

1. `0:00` Wklejam do czatu jeden akapit tekstu i proszę o dwie rzeczy.
2. `0:04` Najpierw: streść go w jednym zdaniu.
3. `0:07` Odpowiedź jest dobra. Krótka, trafna i dobrze napisana.
4. `0:12` Potem pytam: ile słów ma ten akapit?
5. `0:15` Odpowiedź brzmi równie pewnie. Tylko że jest błędna.

## 02. Teza  ·  0:20–0:37

*Obraz:* Ciemne tło. Dwie odpowiedzi obok siebie, ten sam ton. Potem duży napis: AI myli się w przewidywalnych miejscach.

*Plik nagrania:* `02-teza.wav`

1. `0:20` Ten sam model, ta sama rozmowa i ten sam pewny ton. Jedna odpowiedź trafna, druga nie.
2. `0:27` Model nie mówi, kiedy nie jest pewien.
3. `0:30` Ale myli się w dość przewidywalnych miejscach. W pięć minut pokażę, w jakich i dlaczego.

## 03. Jak to działa · 1 z 4  ·  0:37–1:14

*Obraz:* Zdanie „Po spotkaniu wyślę notatkę do ___”. Słupki prawdopodobieństwa: zespołu, klienta, piątku (liczby poglądowe). Słowo „zespołu” wskakuje w lukę. Na koniec hasło: Wybiera to, co prawdopodobne. Nie sprawdza, co prawdziwe.

*Plik nagrania:* `03-przewidywanie.wav`

1. `0:38` Zacznijmy od tego, jak model językowy tworzy odpowiedź.
2. `0:42` Dokończ zdanie: po spotkaniu wyślę notatkę do…
3. `0:46` Pewnie przyszło Ci do głowy: do zespołu. Model robi to samo, tylko na ogromną skalę.
4. `0:53` Na podstawie ogromnej ilości tekstu ocenia, które słowo jest najbardziej prawdopodobne, dopisuje je i powtarza ten krok, słowo po słowie.
5. `1:03` Stąd jego siła: język, styl i porządek. I stąd jego słabość.
6. `1:08` Model wybiera to, co prawdopodobne. Nie sprawdza, co prawdziwe.

## 04. Jak to działa · 2 z 4  ·  1:14–1:38

*Obraz:* Napis „Niewykonalne zadanie” rozpada się na kafelki-tokeny. Potem ikona licznika i hasło: do liczenia używaj narzędzia.

*Plik nagrania:* `04-tokeny.wav`

1. `1:14` Druga rzecz: model nie czyta liter tak jak my.
2. `1:18` Dzieli tekst na kawałki, czyli tokeny. Czasem to całe słowo, czasem jego fragment.
3. `1:25` Dlatego zadania, w których trzeba dokładnie policzyć słowa albo litery, bywają dla niego zaskakująco trudne.
4. `1:33` Do liczenia używaj narzędzia: edytora, Excela albo kodu.

## 05. Jak to działa · 3 z 4  ·  1:38–1:57

*Obraz:* Rama „okno kontekstowe” z elementami w środku: pytanie, wklejony tekst, wcześniejsza rozmowa. Na zewnątrz wyszarzone: plik na Twoim dysku, ustalenia ze spotkania, kontekst zespołu. Znak zapytania nad modelem.

*Plik nagrania:* `05-okno.wav`

1. `1:38` Trzecia rzecz: model widzi tylko to, co mu dasz.
2. `1:42` Wszystko, co widzi naraz, to okno kontekstowe: Twoje pytanie, wklejony tekst i wcześniejsza część rozmowy.
3. `1:51` Czego nie ma w oknie, tego model nie wie. Ale i tak odpowie, zgadując.

## 06. Jak to działa · 4 z 4  ·  1:57–2:18

*Obraz:* Oś czasu. Punkt „data wiedzy”, za nim mgła. Most nad mgłą: wyszukiwanie w sieci albo dokument. Ikona źródeł przy odpowiedzi.

*Plik nagrania:* `06-data.wav`

1. `1:57` Czwarta rzecz: wiedza modelu kończy się w pewnym dniu.
2. `2:01` To data wiedzy, czyli moment, do którego sięgają dane, na których model się uczył.
3. `2:07` O późniejszych sprawach wie tylko wtedy, gdy korzysta z wyszukiwania w sieci albo dostał dokument. Dlatego sprawdzaj, czy odpowiedź podaje źródła.

## 07. Skąd halucynacje  ·  2:18–2:50

*Obraz:* Definicja halucynacji. Karta wyników testu: trafienie +1, błąd 0, „nie wiem” 0. Dwa modele: zgadujący wygrywa z uczciwym. Źródło: Kalai i in., OpenAI 2025.

*Plik nagrania:* `07-halucynacje.wav`

1. `2:19` Z tych czterech rzeczy biorą się halucynacje: odpowiedzi, które brzmią wiarygodnie, a są fałszywe.
2. `2:27` Badacze z OpenAI wskazują jeszcze jeden powód. Testy, które liczą tylko trafienia, nagradzają zgadywanie zamiast odpowiedzi: nie wiem.
3. `2:37` Model, który zgaduje, wypada w takim teście lepiej niż model, który przyznaje się do niewiedzy.
4. `2:44` Dlatego pewny ton nic nie mówi o tym, czy odpowiedź jest prawdziwa.

## 08. Gdzie się myli  ·  2:50–3:20

*Obraz:* Dwie kolumny: mocne (streszcza, przeredagowuje, porządkuje, podsuwa pomysły) i słabsze (dokładne liczenie, świeże fakty, dosłowne cytaty, źródła). Potem rysuje się poszarpana linia z kropkami po obu stronach. Źródło: Dell’Acqua i in., Harvard i BCG.

*Plik nagrania:* `08-granica.wav`

1. `2:50` W praktyce wygląda to tak. AI jest mocne w zadaniach językowych: streszcza, przeredagowuje, porządkuje i podsuwa pomysły.
2. `3:00` Słabsze jest tam, gdzie liczy się precyzja: dokładne liczenie, świeże fakty, dosłowne cytaty i źródła.
3. `3:08` Badacze z Harvardu i BCG nazwali to poszarpaną granicą. Dwa podobne zadania: jedno w zasięgu AI, drugie tuż za granicą. I nie widać tego z góry.

## 09. Gdzie się myli  ·  3:20–3:40

*Obraz:* Dwie duże liczby: 55% i 18% zmyślonych przypisów (starszy i nowszy model, 2023). Makieta przypisu z DOI i znaczek „otwórz i sprawdź”. Źródło: Walters i Wilder, Scientific Reports 2023.

*Plik nagrania:* `09-zrodla.wav`

1. `3:20` Szczególnie uważaj na źródła.
2. `3:23` W badaniu z dwa tysiące dwudziestego trzeciego roku ponad połowa przypisów od starszego modelu była zmyślona. U nowszego prawie co piąty.
3. `3:33` Dziś modele częściej podają linki, ale zasada zostaje: każde źródło od AI otwórz i sprawdź.

## 10. Dane  ·  3:40–4:08

*Obraz:* Trzy kafelki: zielone, żółte, czerwone, z przykładami. Plakietka: wersja robocza, zasady Twojej firmy mają pierwszeństwo.

*Plik nagrania:* `10-dane.wav`

1. `3:40` Druga zasada dotyczy nie odpowiedzi, tylko tego, co wklejasz.
2. `3:45` Zielone: dane publiczne i własne teksty w zatwierdzonym narzędziu. Żółte: dane osobowe, najpierw sprawdź albo zanonimizuj. Czerwone: dane firmy w prywatnym narzędziu i decyzje o ludziach.
3. `3:59` Ta sama treść może mieć inny kolor w innym narzędziu. Masz wątpliwość? Traktuj to jak żółte i zapytaj.

## 11. Reguła  ·  4:08–4:30

*Obraz:* Akcentowe tło, hasło: Spróbuj z AI. Zostań, jeśli wygrywa. Karta zadania kotwicy: czas bez AI, czas z AI razem ze sprawdzeniem.

*Plik nagrania:* `11-kotwica.wav`

1. `4:08` Jak zamienić to w praktykę? Jedną regułą.
2. `4:12` Spróbuj z AI. Zostań, jeśli wygrywa.
3. `4:15` Wybierz jedno zadanie, które robisz co tydzień, i zmierz, ile zajmuje bez AI. To Twoje zadanie kotwica.
4. `4:23` Na nim sprawdzisz, czy AI naprawdę pomaga, razem z czasem na sprawdzenie wyniku.

## 12. Podsumowanie  ·  4:30–4:47

*Obraz:* Cztery punkty podsumowania pojawiają się po kolei. Plansza końcowa z tytułem modułu.

*Plik nagrania:* `12-koniec.wav`

1. `4:30` Podsumujmy. Model przewiduje, a nie sprawdza. Widzi tylko to, co mu dasz. Jego wiedza kończy się w pewnym dniu. A liczby i źródła zawsze weryfikujesz.
2. `4:42` Więcej w module pierwszym: AI 101. Do zobaczenia.
