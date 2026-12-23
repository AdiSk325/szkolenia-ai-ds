# Scenariusz 001: Prompt prawie dobry

Status: **po krytyce, czeka na akceptację Adriana** (2026-12-23). Raporty i odpowiedzi: [przeglądy](przeglady/2026-12-23-krytyka-scenariusza.md)

| | |
| --- | --- |
| Forma | samouczek ze ściągą, jedna strona |
| Czas czytelnika | około 15 minut z ćwiczeniem (szacunek, do sprawdzenia na 2–3 osobach) |
| Po materiale czytelnik | znajduje brakujące wymaganie we własnej prośbie, poprawia ją i wie, kiedy zacząć rozmowę od nowa |
| Wiedza | [wiedza.md](wiedza.md), oznaczenia T1–T7 w tekście są dla autora i nie trafiają na stronę |

Uwagi w nawiasach kwadratowych opisują stronę. Reszta to tekst dla czytelnika.

---

# Jak napisać dobrego prompta i co to znaczy go poprawiać

Prosisz AI o tekst i dostajesz wynik prawie dobry. Poprawiasz go ręcznie przez dziesięć minut i myślisz, że szybciej było napisać samemu.

Często nie brakuje magicznego słowa, tylko informacji, którą masz w głowie, a której nie ma w prośbie. **Dobry prompt mówi, czego potrzebujesz. Poprawianie prompta to szukanie tego, czego w nim jeszcze nie ma.**

Prompt to po prostu prośba do AI. Do ćwiczenia wystarczy jeden czat, na przykład Copilot, ChatGPT, Gemini albo Claude.

**Czy to się opłaca?** Nie zawsze. Dwuzdaniowy mail szybciej napiszesz bez AI. Dokładna prośba ma sens, gdy tekst jest trudny, ważny albo będziesz pisać podobny jeszcze wiele razy: wtedy zmieniasz w niej tylko szczegóły.

## 1. Zobacz różnicę

Tomek robi stronę internetową dla cukierni pani Marty. Strona nie będzie gotowa na czas. Tomek pisze do AI:

[prompt do skopiowania]
> Napisz maila do klientki, że jej strona internetowa się opóźni.

Dostaje taką odpowiedź:

[odpowiedź AI, skrót zaznaczony]
> Dzień dobry Pani [nazwisko],
>
> chcę Panią z wyprzedzeniem poinformować, że prace nad Pani stroną internetową się opóźnią i nie oddam jej w ustalonym terminie, czyli [pierwotna data]. Przepraszam za to.
>
> Powodem jest [krótko: np. dłuższe prace nad formularzem kontaktowym / oczekiwanie na materiały / choroba w zespole].
>
> Nowy termin, który mogę Pani zaproponować, to [nowa data]. (…)

To poprawny mail, ale do dowolnej klientki. Spójrz na nawiasy: **każdy z nich to pytanie, na które Tomek zna odpowiedź, a AI nie.** Tym razem AI zostawiło puste miejsca. Innym razem wypełni je zgadywaniem i trudniej to zauważysz.

Tomek dopisuje to, co wie:

[prompt do skopiowania, cztery części wyróżnione etykietą i kolorem]
> Napisz maila do klientki, że jej strona internetowa się opóźni.
>
> **Cel:** klientka ma zaakceptować nowy termin i przysłać zdjęcia tortów do 10 stycznia.
>
> **Kontekst:** pani Marta prowadzi cukiernię. Strona miała ruszyć 15 stycznia, ruszy 22 stycznia, bo dłużej trwa podłączenie płatności kartą. Od 1 lutego pani Marta sprzedaje przez stronę torty na walentynki i tego terminu najbardziej się boi.
>
> **Wynik:** najwyżej 120 słów, spokojny ton, nowy termin w pierwszych dwóch zdaniach, jedna prośba na końcu. Podpis: Tomek.
>
> **Granice:** nie obiecuj rabatu i nie dodawaj przyczyn, których nie podałem.

[odpowiedź AI, całość]
> Pani Marto,
>
> Pani strona ruszy 22 stycznia, a nie 15 stycznia, jak planowaliśmy. Powodem jest to, że podłączenie płatności kartą trwa dłużej.
>
> Wiem, jak ważna jest dla Pani sprzedaż tortów walentynkowych od 1 lutego. Nowy termin przypada 10 dni przed jej rozpoczęciem.
>
> Czy może Pani potwierdzić, że akceptuje termin 22 stycznia, i do 10 stycznia przesłać mi zdjęcia tortów?
>
> Pozdrawiam
> Tomek

Zwróć uwagę na drugi akapit. AI wie, czego boi się pani Marta, więc od razu na to odpowiada. Z pierwszej prośby nie dało się tego zgadnąć.

Mail nadal nie jest idealny: brakuje w nim przeprosin. Wrócimy do tego w części 4.

[mały druk pod przykładem] Odpowiedzi Claude z 23 grudnia 2026, po jednej próbie, cytowane bez tematu maila. Model znał też zasady pisania z projektu, w którym powstał ten samouczek, więc zwykły czat może odpowiedzieć inaczej. Osoby są zmyślone.

## 2. Cztery pytania przed wysłaniem

| Część | Pytanie do siebie | U Tomka |
| --- | --- | --- |
| **Cel** | Co ma się wydarzyć dzięki temu tekstowi? | Klientka akceptuje termin i przysyła zdjęcia |
| **Kontekst** | Co wiem ja, a czego nie wie AI? | Daty, przyczyna, obawa przed walentynkami |
| **Wynik** | Jak długi ma być tekst, w jakim układzie i tonie? | Do 120 słów, spokojnie, termin na początku |
| **Granice** | Czego nie wolno zrobić ani dopisać? | Bez rabatu i bez wymyślonych przyczyn |

Nie zawsze potrzebujesz wszystkich czterech. Do prośby „podaj pięć synonimów słowa »ważny«” wystarczy cel. Nasza rada: im więcej kosztuje zły wynik, tym więcej warto dopisać. [T2]

[sekcja rozwijana: „A co z rolą eksperta, groźbami i napiwkiem?”]
W testach z trudnymi pytaniami wielokrotnego wyboru groźby i obietnice napiwku na ogół nie pomagały. Polecenie „jesteś ekspertem od fizyki” też zwykle nie zwiększało trafności. Rola może zmienić ton lub punkt widzenia, ale nie doda faktów, których nie podasz. [T6]

## 3. Zamiast „popraw to”: znajdź, czego brakuje

Prośba „popraw to” albo „zrób lepiej” każe AI znowu zgadywać. Nazwij, co jest nie tak, i dopisz to, czego brakuje.

| Co widzisz | Czego zwykle brakuje | Co dopisać |
| --- | --- | --- |
| Tekst pasuje do każdego | Kontekstu | „Czyta to… i najbardziej obchodzi ją…” |
| Dobrze napisane, ale nie o to chodziło | Celu | „Po przeczytaniu odbiorca ma…” |
| Za długie albo w złym układzie | Opisu wyniku | „Najwyżej… słów, zacznij od…” |
| Są fakty, których nie podałeś | Granic albo danych | „Korzystaj tylko z tego, co podałem. Gdy czegoś brakuje, zapytaj” |
| Styl nie brzmi jak Ty | Przykładu | „Tak piszę: …” i dwa własne zdania |

To praktyczna ściąga, a nie wynik badania.

**Przed wysłaniem** wpisz od razu wszystko, co wiesz. **Przy poprawianiu** zmieniaj po jednej rzeczy, wtedy wiesz, co pomogło.

Styl opisuj wprost: zamiast „nie pisz tak oficjalnie” napisz „pisz jak do stałej klientki, którą lubisz”. Zakazy zostaw na granice, na przykład „nie obiecuj rabatu”. [T7]

Nie wiesz, czego brakuje? Napisz: „Zanim zaczniesz, zadaj mi pięć pytań, które pomogą Ci zrobić to dobrze”.

**Sprawdź się.** Tomek dostał mail, w którym AI obiecało pani Marcie darmową sesję zdjęciową. Której części zabrakło?

[odpowiedź rozwijana; w wersji statycznej na końcu strony]
Granic. Tomek dopisuje: „Nie obiecuj niczego poza nowym terminem”. Zakaz nie daje jednak gwarancji, więc przed wysłaniem i tak trzeba przeczytać cały mail.

## 4. Poprawiać dalej czy zacząć od nowa?

**Zostań w rozmowie**, gdy wynik jest blisko i zmieniasz drobiazg. U Tomka wystarczy: „Dodaj krótkie przeprosiny w pierwszym akapicie, resztę zostaw”. [T5]

**Zacznij nową rozmowę**, gdy AI źle zrozumiało zadanie albo po dwóch uwagach nadal nie trafia. Zbierz wszystko, co już ustaliliście, w jedną prośbę i wklej ją do nowego czatu.

To nasza praktyczna zasada, bo źródła radzą różnie. OpenAI i Microsoft zachęcają, żeby poprawiać w tej samej rozmowie. Badacze zauważyli jednak, że gdy wymagania docierały do modeli po kawałku, wyniki były średnio o 39% gorsze, bo modele za wcześnie zgadywały i trzymały się pierwszego pomysłu. Były to symulowane rozmowy po angielsku, głównie z zadaniami technicznymi, takimi jak kod. Nie wiemy, czy przy mailach spadek jest podobny. [T4, T5]

W zebraniu ustaleń pomoże samo AI:

[prompt do skopiowania]
> Zbierz wszystkie moje wymagania z tej rozmowy w jedną prośbę, którą wkleję do nowego czatu. Podziel ją na cel, kontekst, wynik i granice. Wypisz osobno, czego nadal nie wiesz.

Przeczytaj tę prośbę przed wklejeniem. Usuń z niej domysły, które AI dodało samo.

## 5. Teraz Ty

Weź prośbę, którą naprawdę chcesz dziś wysłać do AI. Nie wklejaj danych osobowych ani poufnych.

[sekcja rozwijana: „Nie mam pomysłu, daj mi zadanie”]
Prośba na start: **„Napisz maila do organizatora szkolenia, że rezygnuję z udziału”.** To wiesz Ty, ale nie AI: szkolenie jest za trzy dni; regulamin nie przewiduje zwrotu; chcesz oddać miejsce koleżance z zespołu; organizatora znasz i zależy Ci na dobrych relacjach. Dopisz z tego tyle, ile trzeba.

1. Wyślij prośbę tak, jak piszesz ją zwykle. Zostaw tę rozmowę otwartą.
2. Znajdź w wyniku jedno miejsce do poprawy. W tabeli z części 3 sprawdź, czego zabrakło.
3. Dopisz to i wyślij całą prośbę **w nowej rozmowie** (zwykle przycisk „Nowy czat”). Robimy tak tylko po to, żeby uczciwie porównać wyniki.
4. Porównaj oba wyniki. Ile poprawek zostało w każdym?
5. Jeśli trzeba, dopisz drugą rzecz i powtórz.

AI na tę samą prośbę za każdym razem odpowiada trochę inaczej. Jeśli chcesz używać tej prośby często, sprawdź ją na dwóch innych przypadkach, zanim uznasz ją za dobrą. [T3]

**Gotowe, jeśli:**

- [ ] wiesz, której części brakowało w pierwszej prośbie;
- [ ] w drugim wyniku masz mniej do poprawiania albo wiesz, dlaczego tak nie jest;
- [ ] fakty, daty i nazwiska w wyniku są sprawdzone przez Ciebie, a nie przez AI.

## 6. Kiedy dobry prompt nie pomoże

- Gdy AI nie ma dostępu do potrzebnych danych. Prośba ich nie zastąpi.
- Gdy nie potrafisz sprawdzić odpowiedzi, a pomyłka dużo kosztuje.
- Gdy decyzja należy do Ciebie. AI może pokazać możliwości, ale nie weźmie odpowiedzialności.

[sekcja rozwijana: „Skąd to wiemy?”]
- **Opisywanie wymagań da się wyćwiczyć.** W jednym badaniu 30 początkujących podzielono na dwie grupy. Ćwiczący opisywanie wymagań poprawili się z 22 do 41 punktów na 100, a grupa po zwykłym kursie promptów o około 1 punkt. Uczyli się pisać prompty dla aplikacji i dostawali automatyczne podpowiedzi, których ta strona nie daje. To zachęta, a nie dowód, że ten samouczek zadziała tak samo. [T1]
- **Łatwo za wcześnie uznać prośbę za dobrą.** Tak robiła większość z dziesięciu początkujących, którzy w innym badaniu poprawiali chatbota. Używali modelu z 2022 roku. [T3]
- **Cel, kontekst, wynik i granice** to zalecenie OpenAI, a nie wynik badania. Microsoft zamiast granic wymienia źródła. [T2]

## Dalej na własną rękę

**Zacznij tutaj:** [Copilot Prompt Gallery](https://adoption.microsoft.com/copilot/prompt-gallery) (EN). Wybierz jeden gotowy prompt i sprawdź, których z czterech części mu brakuje.

- **Materiały dostawców:** [Tworzenie promptów](https://web.dev/learn/ai/prompt-engineering?hl=pl) od Google (PL, tłumaczenie automatyczne, dla twórców aplikacji); [Prompting](https://learn.chatgpt.com/docs/prompting) od OpenAI (EN).
- **Kurs:** [Explore Microsoft Copilot Chat](https://learn.microsoft.com/pl-pl/training/paths/explore-microsoft-365-copilot-business-chat) (strona PL, lekcje EN, poziom początkujący).
- **Podcast:** [AI CODZIENNIE](https://rephonic.com/podcasts/ai-codziennie-czyli-co-slychac-w-sztucznej-intelig) (PL, 3–4 minuty; wiadomości, nie nauka promptów).
- **Wywiad:** [Terence Tao u Dwarkesha Patela](https://dwarkesh.com/p/terence-tao) (EN, ok. 80 minut), o tym, dlaczego sprawdzanie staje się ważniejsze od pomysłów.
- **Debata:** [Czy sztuczna inteligencja pomoże Polsce?](https://www.youtube.com/watch?v=xioRP0tHigU) (PL, panel z 2023 roku, ok. 55 minut).
- **Badania:** [rozmowy po kawałku](https://arxiv.org/abs/2505.06120), [trening wymagań](https://arxiv.org/abs/2409.08775), [początkujący i prompty](https://people.eecs.berkeley.edu/~bjoern/papers/zamfirescu-johnny-chi2023.pdf), [groźby i napiwki](https://arxiv.org/abs/2508.00614), [rola eksperta](https://arxiv.org/abs/2512.05858).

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
- obcy styl: wklej dwa własne zdania jako przykład.

**Drobiazg** popraw w rozmowie. **Po dwóch nietrafionych uwagach** zbierz ustalenia w jedną prośbę i zacznij nową rozmowę.

**Szablon**

> [Co zrobić]. Cel: … Kontekst: … Wynik: … Granice: … Przykład mojego stylu: … Jeśli czegoś brakuje, zapytaj, zanim zaczniesz.

**Zawsze:** nie wklejaj danych poufnych ani osobowych. Sprawdź fakty, daty, liczby i nazwiska.
