# Scenariusz 001: Prompt prawie dobry

Status: **zaakceptowany z uwagami Adriana** (2026-12-23), uwagi naniesione. Raporty krytyków: [przeglądy](przeglady/2026-12-23-krytyka-scenariusza.md). Strona: [artefakt/index.html](artefakt/index.html)

| | |
| --- | --- |
| Forma | one-pager HTML: samouczek na jednej stronie w układzie Confluence, a do niego osobna ściąga A4 do druku |
| Czas czytelnika | około 15 minut z ćwiczeniem (szacunek, do sprawdzenia na 2–3 osobach) |
| Po materiale czytelnik | znajduje brakujące wymaganie we własnej prośbie, poprawia ją i wie, kiedy zacząć rozmowę od nowa |
| Wiedza | [wiedza.md](wiedza.md). Numery [1]–[9] w tekście to przypisy: prowadzą do listy źródeł na końcu strony |

Uwagi w nawiasach kwadratowych opisują stronę. Reszta to tekst dla czytelnika.

---

# Jak napisać dobrego prompta i co to znaczy go poprawiać

Prosisz AI o tekst i dostajesz wynik prawie dobry. Poprawiasz go ręcznie przez dziesięć minut i myślisz, że szybciej było napisać samemu.

Często nie brakuje magicznego słowa, tylko informacji, którą masz w głowie, a której nie ma w prośbie. **Dobry prompt mówi, czego potrzebujesz. Poprawianie prompta to szukanie tego, czego w nim jeszcze nie ma.**

[wyróżniony panel z odnośnikami do części 3]
**Masz już wynik prawie dobry?** Przejdź od razu do [tabeli „czego brakuje”](#3-zamiast-popraw-to-znajdź-czego-brakuje).

Prompt to po prostu prośba do AI. Do ćwiczenia wystarczy jeden czat, na przykład Copilot, ChatGPT, Gemini albo Claude.

**Czy to się opłaca?** Nie zawsze. Dwuzdaniowy mail szybciej napiszesz bez AI. Dokładna prośba ma sens, gdy tekst jest trudny, ważny albo będziesz pisać podobny jeszcze wiele razy: wtedy zmieniasz w niej tylko szczegóły.

## 1. Zobacz różnicę

Bartosz robi stronę internetową dla cukierni pani Alicji. Strona nie będzie gotowa na czas. Bartosz pisze do AI:

[prompt do skopiowania]
> Napisz maila do klientki, że jej strona internetowa się opóźni.

Dostaje taką odpowiedź:

[odpowiedź AI, skrót zaznaczony]
> Dzień dobry,
>
> chcę Panią uprzedzić, że strona internetowa nie będzie gotowa w ustalonym terminie, czyli [pierwotna data]. Powodem jest [krótko: przyczyna opóźnienia].
>
> Nowy termin to [nowa data]. Do tego czasu:
>
> - [data]: [co Pani zobaczy, np. wersja robocza strony głównej],
> - [data]: [np. komplet podstron do akceptacji],
> - [nowa data]: publikacja gotowej strony. (…)

To poprawny mail, ale do dowolnej klientki. Spójrz na nawiasy: **każdy z nich to pytanie, na które Bartosz zna odpowiedź, a AI nie.** Tym razem AI zostawiło puste miejsca. Innym razem wypełni je zgadywaniem i trudniej to zauważysz.

Bartosz dopisuje to, co wie:

[prompt do skopiowania, cztery części wyróżnione etykietą i kolorem]
> Napisz maila do klientki, że jej strona internetowa się opóźni.
>
> **Cel:** klientka ma zaakceptować nowy termin i przysłać zdjęcia tortów do 10 stycznia.
>
> **Kontekst:** pani Alicja prowadzi cukiernię. Strona miała ruszyć 15 stycznia, ruszy 22 stycznia, bo dłużej trwa podłączenie płatności kartą. Od 1 lutego pani Alicja sprzedaje przez stronę torty na walentynki i tego terminu najbardziej się boi.
>
> **Wynik:** najwyżej 120 słów, spokojny ton, nowy termin w pierwszych dwóch zdaniach, jedna prośba na końcu. Podpis: Bartosz.
>
> **Granice:** nie obiecuj rabatu i nie dodawaj przyczyn, których nie podałem.

[odpowiedź AI, całość]
> Dzień dobry Pani Alicjo,
>
> strona ruszy 22 stycznia, a nie 15 stycznia, jak planowaliśmy. Powodem jest podłączenie płatności kartą, które trwa dłużej.
>
> Wiem, że najważniejszy jest dla Pani 1 lutego i start sprzedaży tortów na walentynki. Nowy termin przypada 10 dni wcześniej.
>
> Proszę o jedno: czy akceptuje Pani 22 stycznia i może przysłać mi zdjęcia tortów do 10 stycznia?
>
> Pozdrawiam
> Bartosz

Zwróć uwagę na drugi akapit. AI wie, czego boi się pani Alicja, więc od razu na to odpowiada. Z pierwszej prośby nie dało się tego zgadnąć.

Mail nadal nie jest idealny: brakuje w nim przeprosin. Wrócimy do tego w części 4.

[mały druk pod przykładem] Odpowiedzi Claude z 23 grudnia 2026, po jednej próbie, cytowane bez tematu maila. Model znał też zasady pisania z projektu, w którym powstał ten samouczek, więc zwykły czat może odpowiedzieć inaczej. Osoby są zmyślone.

## 2. Cztery pytania przed wysłaniem

| Część | Pytanie do siebie | U Bartosza |
| --- | --- | --- |
| **Cel** | Co ma się wydarzyć dzięki temu tekstowi? | Klientka akceptuje termin i przysyła zdjęcia |
| **Kontekst** | Co wiem ja, a czego nie wie AI? | Daty, przyczyna, obawa przed walentynkami |
| **Wynik** | Jak długi ma być tekst, w jakim układzie i tonie? | Do 120 słów, spokojnie, termin na początku |
| **Granice** | Czego nie wolno zrobić ani dopisać? | Bez rabatu i bez wymyślonych przyczyn |

Nie zawsze potrzebujesz wszystkich czterech. Do prośby „podaj pięć synonimów słowa »ważny«” wystarczy cel. Nasza rada: im więcej kosztuje zły wynik, tym więcej warto dopisać. [1] [2]

[sekcja rozwijana: „A co z rolą eksperta, groźbami i napiwkiem?”]
W testach z trudnymi pytaniami wielokrotnego wyboru groźby i obietnice napiwku na ogół nie pomagały. Polecenie „jesteś ekspertem od fizyki” też zwykle nie zwiększało trafności. Rola może zmienić ton lub punkt widzenia, ale nie doda faktów, których nie podasz. [3] [4]

## 3. Zamiast „popraw to”: znajdź, czego brakuje

[centralna część strony: na pełną szerokość, na wyróżnionym tle; nazwy braków duże i wytłuszczone]

Prośba „popraw to” albo „zrób lepiej” każe AI znowu zgadywać. Nazwij, co jest nie tak, i dopisz to, czego brakuje.

| Co widzisz | Czego brakuje | Co dopisać |
| --- | --- | --- |
| Tekst pasuje do każdego | **KONTEKSTU** | „Czyta to… i najbardziej obchodzi ją…” |
| Dobrze napisane, ale nie o to chodziło | **CELU** | „Po przeczytaniu odbiorca ma…” |
| Za długie albo w złym układzie | **OPISU WYNIKU** | „Najwyżej… słów, zacznij od…” |
| Są fakty, których nie podałeś | **GRANIC** albo danych | „Korzystaj tylko z tego, co podałem. Gdy czegoś brakuje, zapytaj” |
| Styl nie brzmi jak Ty | **PRZYKŁADU** | „Tak piszę: …” i dwa własne zdania |

[panel tej samej wagi co tabela, z przyciskiem kopiowania]
**Nie wiesz, czego brakuje? Niech AI zapyta Ciebie.** Dopisz na końcu prośby:

> Zanim zaczniesz, zadaj mi 5 pytań, które pomogą Ci zrobić to dobrze.

Odpowiadasz na pytania i dopiero wtedy AI pisze. Pytania pokażą Ci, co wiesz, a czego nie ma w prośbie.

[zwykły tekst pod spodem]
**Przed wysłaniem** wpisz od razu wszystko, co wiesz. **Przy poprawianiu** zmieniaj po jednej rzeczy, wtedy wiesz, co pomogło.

Styl opisuj wprost: zamiast „nie pisz tak oficjalnie” napisz „pisz jak do stałej klientki, którą lubisz”. Zakazy zostaw na granice, na przykład „nie obiecuj rabatu”. [5] [6]

Tabela i pięć pytań to praktyczne rady, a nie wynik badania.

**Sprawdź się.** Bartosz dostał mail, w którym AI obiecało pani Alicji darmową sesję zdjęciową. Której części zabrakło?

[odpowiedź rozwijana; w wersji statycznej na końcu strony]
Granic. Bartosz dopisuje: „Nie obiecuj niczego poza nowym terminem”. Zakaz nie daje jednak gwarancji, więc przed wysłaniem i tak trzeba przeczytać cały mail.

## 4. Poprawiać dalej czy zacząć od nowa?

**Zostań w rozmowie**, gdy wynik jest blisko i zmieniasz drobiazg. U Bartosza wystarczy: „Dodaj krótkie przeprosiny w pierwszym akapicie, resztę zostaw”. [1] [6]

**Zacznij nową rozmowę**, gdy AI źle zrozumiało zadanie albo po dwóch uwagach nadal nie trafia. Zbierz wszystko, co już ustaliliście, w jedną prośbę i wklej ją do nowego czatu.

W zebraniu ustaleń pomoże samo AI:

[prompt do skopiowania]
> Zbierz wszystkie moje wymagania z tej rozmowy w jedną prośbę, którą wkleję do nowego czatu. Podziel ją na cel, kontekst, wynik i granice. Wypisz osobno, czego nadal nie wiesz.

Przeczytaj tę prośbę przed wklejeniem. Usuń z niej domysły, które AI dodało samo.

[sekcja rozwijana: „Skąd ta zasada?”]
To nasza praktyczna zasada, bo źródła radzą różnie. OpenAI i Microsoft zachęcają, żeby poprawiać w tej samej rozmowie. Badacze zauważyli jednak, że gdy wymagania docierały do modeli po kawałku, wyniki były średnio o 39% gorsze, bo modele za wcześnie zgadywały i trzymały się pierwszego pomysłu. Były to symulowane rozmowy po angielsku, głównie z zadaniami technicznymi, takimi jak kod. Nie wiemy, czy przy mailach spadek jest podobny. [1] [6] [7]

## 5. Teraz Ty

Weź prośbę, którą naprawdę chcesz dziś wysłać do AI. Nie wklejaj danych osobowych ani poufnych.

[sekcja rozwijana: „Nie mam pomysłu, daj mi zadanie”]
Prośba na start: **„Napisz maila do organizatora szkolenia, że rezygnuję z udziału”.** To wiesz Ty, ale nie AI: szkolenie jest za trzy dni; regulamin nie przewiduje zwrotu; chcesz oddać miejsce koleżance z zespołu; organizatora znasz i zależy Ci na dobrych relacjach. Dopisz z tego tyle, ile trzeba.

1. Wyślij prośbę tak, jak piszesz ją zwykle. Zostaw tę rozmowę otwartą.
2. Znajdź w wyniku jedno miejsce do poprawy. W tabeli z części 3 sprawdź, czego zabrakło. Nie wiesz? Poproś AI o 5 pytań.
3. Dopisz to i wyślij całą prośbę **w nowej rozmowie** (zwykle przycisk „Nowy czat”). Robimy tak tylko po to, żeby uczciwie porównać wyniki.
4. Porównaj oba wyniki. Ile poprawek zostało w każdym?
5. Jeśli trzeba, dopisz drugą rzecz i powtórz.

AI na tę samą prośbę za każdym razem odpowiada trochę inaczej. Jeśli chcesz używać tej prośby często, sprawdź ją na dwóch innych przypadkach, zanim uznasz ją za dobrą. [8]

**Gotowe, jeśli:**

- [ ] wiesz, której części brakowało w pierwszej prośbie;
- [ ] w drugim wyniku masz mniej do poprawiania albo wiesz, dlaczego tak nie jest;
- [ ] fakty, daty i nazwiska w wyniku są sprawdzone przez Ciebie, a nie przez AI.

### Podziel się jednym zdaniem

[panel; w Confluence czytelnik odpowiada w komentarzu pod stroną]
**Jakie jedno zdanie najbardziej poprawiło Twój wynik?** Wklej je w komentarzu i dopisz, czego wcześniej brakowało: kontekstu, celu, opisu wyniku, granic czy przykładu.

Przykład komentarza:

> Dopisane zdanie: „Od 1 lutego pani Alicja sprzedaje przez stronę torty na walentynki i tego terminu najbardziej się boi”. Brakowało kontekstu.

Nie wklejaj całej prośby, danych klientów ani nazwisk.

## 6. Kiedy dobry prompt nie pomoże

- Gdy AI nie ma dostępu do potrzebnych danych. Prośba ich nie zastąpi.
- Gdy nie potrafisz sprawdzić odpowiedzi, a pomyłka dużo kosztuje.
- Gdy decyzja należy do Ciebie. AI może pokazać możliwości, ale nie weźmie odpowiedzialności.

[sekcja rozwijana: „Skąd to wiemy?”]
- **Opisywanie wymagań da się wyćwiczyć.** W jednym badaniu 30 początkujących podzielono na dwie grupy. Ćwiczący opisywanie wymagań poprawili się z 22 do 41 punktów na 100, a grupa po zwykłym kursie promptów o około 1 punkt. Uczyli się pisać prompty dla aplikacji i dostawali automatyczne podpowiedzi, których ta strona nie daje. To zachęta, a nie dowód, że ten samouczek zadziała tak samo. [9]
- **Łatwo za wcześnie uznać prośbę za dobrą.** Tak robiła większość z dziesięciu początkujących, którzy w innym badaniu poprawiali chatbota. Używali modelu z 2022 roku. [8]
- **Cel, kontekst, wynik i granice** to zalecenie OpenAI, a nie wynik badania. Microsoft zamiast granic wymienia źródła. [1] [2]

## Dalej na własną rękę

**Zacznij tutaj:** [Copilot Prompt Gallery](https://adoption.microsoft.com/copilot/prompt-gallery) (EN). Wybierz jeden gotowy prompt i sprawdź, których z czterech części mu brakuje.

- **Materiały dostawców:** [Tworzenie promptów](https://web.dev/learn/ai/prompt-engineering?hl=pl) od Google (PL, tłumaczenie automatyczne, dla twórców aplikacji); [Prompting](https://learn.chatgpt.com/docs/prompting) od OpenAI (EN).
- **Kurs:** [Explore Microsoft Copilot Chat](https://learn.microsoft.com/pl-pl/training/paths/explore-microsoft-365-copilot-business-chat) (strona PL, lekcje EN, poziom początkujący).
- **Podcast:** [AI CODZIENNIE](https://rephonic.com/podcasts/ai-codziennie-czyli-co-slychac-w-sztucznej-intelig) (PL, codziennie 3–4 minuty; wiadomości, nie nauka promptów).
- **Rozmowa po polsku:** [prof. Andrzej Dragan w Didaskaliach](https://www.youtube.com/watch?v=uKju2M-1l-s): „AI zmienia naukę szybciej niż sądziliśmy” (grudzień 2026, 1 godz. 48 min).
- **Wywiad:** [Terence Tao u Dwarkesha Patela](https://dwarkesh.com/p/terence-tao) (EN, 20 marca 2026, ok. 80 minut), o tym, dlaczego sprawdzanie staje się ważniejsze od pomysłów. Krócej: [Tao w Numberphile](https://www.youtube.com/watch?v=bAnwMdfcMVw) (EN, 15 października 2026, 20 minut).
- **Debata:** [Will AI Make Work Obsolete?](https://opentodebate.substack.com/p/the-hopkins-forum-will-ai-make-work) (EN, 25 lutego 2026). Tegorocznej debaty po polsku nie znaleźliśmy.

## Źródła

[lista numerowana; numer w tekście prowadzi tutaj, a strzałka przy źródle wraca do tekstu; wszystkie linki sprawdzone 23 grudnia 2026]

1. OpenAI, [Prompting](https://learn.chatgpt.com/docs/prompting). Dokumentacja dostawcy.
2. Microsoft, [Get started writing prompts in Microsoft Copilot](https://support.microsoft.com/en-us/topic/learn-about-copilot-prompts-f6c3b467-f07c-4db1-ae54-ffac96184dd5). Dokumentacja dostawcy.
3. Meincke i in., 2025, [Prompting Science Report 3: I'll pay you or I'll kill you, but will you care?](https://arxiv.org/abs/2508.00614) Badanie: groźby i napiwki.
4. Basil i in., 2025, [Prompting Science Report 4: Playing Pretend](https://arxiv.org/abs/2512.05858). Badanie: rola eksperta.
5. Anthropic, [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/be-clear-and-direct). Dokumentacja dostawcy.
6. Microsoft Learn, [Explore prompting](https://learn.microsoft.com/en-au/training/modules/use-ai-everyday-tasks/3-explore-prompting). Dokumentacja dostawcy.
7. Laban i in., 2025, [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/abs/2505.06120). Badanie: wymagania podawane po kawałku.
8. Zamfirescu-Pereira i in., 2023, [Why Johnny Can't Prompt](https://people.eecs.berkeley.edu/~bjoern/papers/zamfirescu-johnny-chi2023.pdf). Badanie: 10 początkujących.
9. Ma i in., 2025, [What Should We Engineer in Prompts?](https://arxiv.org/abs/2409.08775) Badanie: trening opisywania wymagań, 30 osób.

---

# Ściąga (jedna strona A4)

**Zanim wyślesz**

| Część | Pytanie | Przykład |
| --- | --- | --- |
| **Cel** | Co ma się wydarzyć dzięki temu tekstowi? | Klientka akceptuje nowy termin |
| **Kontekst** | Co wiem ja, a czego nie wie AI? | Boi się, że nie zdąży przed walentynkami |
| **Wynik** | Jaka długość, układ i ton? | Do 120 słów, termin na początku |
| **Granice** | Czego nie wolno zrobić ani dopisać? | Bez rabatu i zmyślonych przyczyn |

Do prostej prośby wystarczy cel.

**Gdy wynik jest prawie dobry**

- pasuje do każdego: dodaj kontekst;
- nie o to chodziło: dodaj cel;
- za długi, zły układ: opisz wynik;
- zmyślone fakty: dodaj dane i granice;
- obcy styl: wklej dwa własne zdania jako przykład;
- nie wiesz, czego brakuje: „Zanim zaczniesz, zadaj mi 5 pytań, które pomogą Ci zrobić to dobrze”.

**Drobiazg** popraw w rozmowie. **Po dwóch nietrafionych uwagach** zbierz ustalenia w jedną prośbę i zacznij nową rozmowę.

**Szablon**

> [Co zrobić]. Cel: … Kontekst: … Wynik: … Granice: … Przykład mojego stylu: … Jeśli czegoś brakuje, zapytaj, zanim zaczniesz.

**Zawsze:** nie wklejaj danych poufnych ani osobowych. Sprawdź fakty, daty, liczby i nazwiska.
