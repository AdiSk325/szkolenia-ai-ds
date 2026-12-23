# Scenariusz 003: Czym jest skill?

Status: **zaakceptowany przez Adriana** (2026-12-23), bez ściągi, z częścią o zmianie roli. Strona: [artefakt/index.html](artefakt/index.html). Raport: [przeglądy](przeglady/2026-12-23-krytyka-scenariusza.md)

| | |
| --- | --- |
| Forma | strona HTML w układzie Confluence, bez osobnej ściągi |
| Czas czytelnika | około 10 minut, potem 10 minut na własne zadanie (szacunek, do sprawdzenia na 2–3 osobach) |
| Po materiale czytelnik | dla jednego własnego zadania wybiera: prompt, stała instrukcja, skrypt albo skill, i ma szkic skilla, jeśli jest potrzebny |
| Wiedza | [wiedza.md](wiedza.md). Numery [1]–[7] w tekście to przypisy do listy na końcu strony |

Uwagi w nawiasach kwadratowych opisują stronę. Reszta to tekst dla czytelnika.

---

# Czym jest skill, skoro mam już prompty, pliki i narzędzia?

[mały link pod tytułem: „Masz minutę? Przejdź do czterech pytań”]

Wyobraź sobie, że potrzebujesz na slajd jednej liczby: o ile konsultanci z AI pracowali lepiej niż ci bez niego. Pytasz AI. Odpowiedź: jakość wyższa o **ponad 40%**, z nazwiskami autorów i linkiem do badania. Otwierasz link. Zgadza się.

A jednak na slajd powinno trafić **32%**. Link prowadził do wersji roboczej z 2023 roku, a w wersji opublikowanej liczba jest niższa. Do tego dotyczy ona tylko zadań, z którymi ówczesne AI dobrze sobie radziło. [1]

AI niczego tu nie zmyśliło, a sprytniejszy prompt nie pomoże, jeśli nie wiesz, że masz pytać o wersję. Ktoś, kto raz się na tym naciął, już wie. **Gdzie zapisać tę wiedzę, żeby zadziałała następnym razem, także u kogoś innego?**

Między innymi do tego służy skill.

## 1. Skill w jednym zdaniu

[panel wyróżniony]
**Skill to folder z instrukcją dla AI: kiedy zabrać się za dane zadanie, jak je wykonać, na co uważać i których gotowych narzędzi użyć.**

Najważniejszy jest w nim zwykły plik tekstowy o nazwie `SKILL.md`. Obok mogą leżeć szablony, dokumenty i skrypty, czyli małe programy, które robią jedną rzecz. [3]

Hasło „nie budujcie agentów, budujcie skille” padło na wystąpieniu dwóch osób z Anthropic pod koniec 2025 roku. Ich argument: AI dużo umie, ale brakuje mu fachowej wiedzy o konkretnej robocie. Zamiast budować osobnego agenta, czyli AI samodzielnie wykonujące zadania, do każdej dziedziny, lepiej dać tę wiedzę jednemu. [2]

## 2. Prawdziwy skill rozłożony na części

Tym skillem sprawdzamy źródła do naszych materiałów. Pokazujemy jego fragment, prostszymi słowami niż w oryginale:

[blok kodu z czterema numerami na marginesie; na wąskim ekranie objaśnienia pod blokiem]

```markdown
---
name: research-zrodel                                         ①
description: Szuka źródeł i sprawdza fakty przed publikacją.
  Użyj, gdy trzeba znaleźć dowód, sprawdzić liczbę lub cytat.
---

## Sprawdzanie przed publikacją                               ②
1. Wypisz źródła do sprawdzenia: uruchom audyt.py             ③
2. Otwórz każde źródło i porównaj z tym, co piszemy.
3. Oceń: potwierdzone, zmienione, niedostępne
   albo nie da się sprawdzić.
4. Zapisz wynik w tabeli według szablonu.

## Pułapki, które już się zdarzyły                            ④
- Wersja robocza badania podaje inną liczbę niż opublikowana.
  Cytujemy opublikowaną i piszemy, skąd różnica.
- Badanie firmy o jej własnym produkcie oznaczamy
  jako „badanie dostawcy”.
```

| | Część | Po co |
| --- | --- | --- |
| ① | Nazwa i opis | AI widzi je od początku i po nich poznaje, że skill pasuje do prośby. Resztę czyta dopiero wtedy [3] |
| ② | Kroki | Kolejność i to, jak ma wyglądać wynik |
| ③ | Odesłanie do narzędzia | `audyt.py` to mały program, który wypisuje źródła niesprawdzone albo sprawdzone dawno temu. Zawsze tak samo. Nie musisz umieć go czytać |
| ④ | Pułapki | To, co AI pomija, choć mogłoby wiedzieć, i to, czego nie wie, bo tak umówiliśmy się u nas |

**Tu najczęściej robi się zamieszanie:** skrypt i szablon mogą leżeć w folderze skilla, ale nim nie są. Skrypt **wykonuje** jeden krok. Skill **mówi**, kiedy go użyć, co zrobić z wynikiem i czego skrypt nie sprawdzi.

### „Przecież mogę po prostu…”

**„…wrzucić plik albo skrypt do czatu”.** Możesz, i przy jednorazowej robocie to najlepsze wyjście. Przy piątym razie znowu dopowiadasz, po co ten plik jest, czego w nim nie ruszać i jak sprawdzić wynik. A gdy robi to ktoś inny, nie wie, co dopowiedzieć. Skill to te dopowiedzenia, zapisane raz.

**„…zapisać sobie dobry prompt”.** Też możesz. Najprostszy skill to właśnie zapisana instrukcja. Zyskujesz trzy rzeczy: AI może samo po niego sięgnąć, skrypty i szablony leżą obok, a poprawka jednej osoby trafia do wszystkich, którzy korzystają z tego samego pliku. Uwaga: AI może też skill przeoczyć, więc ważny wywołuj z nazwy.

## 3. Narzędzia zostają, zmienia się Twoja rola

Arkusze, skrypty, notebooki i procedury nie tracą znaczenia. Skill bez nich miałby niewiele do zrobienia. Zmienia się to, **kto przechodzi przez kolejne kroki**. Tak wygląda to przy sprawdzaniu źródeł:

| | Gdy robisz to sam | Gdy masz dobry skill |
| --- | --- | --- |
| **Przed** | Przypominasz sobie, jak to szło ostatnio | Wiedza jest już zapisana: kroki, zasady, pułapki |
| **W trakcie** | Otwierasz trzydzieści linków i porównujesz liczby | AI uruchamia skrypt, otwiera źródła i porównuje. Ty odpowiadasz na pytania: „Są dwie wersje pracy z różnymi liczbami. Którą cytujemy?” |
| **Na końcu** | Jesteś zmęczony i ostatnie pięć sprawdzasz pobieżnie | Otwierasz źródła liczb, które trafią na slajd, i decydujesz, czy publikujemy |

[panel wyróżniony]
**Oddajesz powtarzalne przechodzenie przez kroki. Zostają Ci trzy rzeczy: przekazać wiedzę, podejmować decyzje i sprawdzić wynik.**

Dlatego w skillu warto zapisać także to, **kiedy AI ma się zatrzymać i zapytać**. Inaczej zdecyduje samo i możesz się o tym nie dowiedzieć. Odpowiedzialność za wynik też zostaje przy Tobie. Jak go sprawdzać, pokazuje strona [AI brzmi pewnie. Czy ma rację?](../002-czy-ai-ma-racje/artefakt/index.html).

## 4. Gdzie to zapiszesz?

Masz cztery miejsca:

- **Prompt:** prośba na teraz.
- **Stała instrukcja:** zasady, które AI dostaje w każdej rozmowie, np. z ustawień czatu albo projektu.
- **Skrypt:** mały program albo formuła w arkuszu.
- **Skill:** sposób wykonania jednego rodzaju zadania.

Dopasuj do nich sześć rzeczy z naszej pracy, potem rozwiń odpowiedzi. **Dwie nie pasują do żadnego miejsca.**

[sześć sekcji rozwijanych; nagłówkiem jest sama reguła]

**A. „Znajdź mi trzy badania o AI w obsłudze klienta, na jutro.”**
**Prompt.** Jednorazowa prośba. Nie ma czego zapisywać.

**B. „Pisz po polsku, a daty podawaj jako 2026-12-23.”**
**Stała instrukcja.** Obowiązuje w każdym zadaniu, więc AI powinno mieć ją przed oczami cały czas. W skillu działałaby tylko wtedy, gdy AI po niego sięgnie.

**C. „Policz, ile dni minęło od ostatniego sprawdzenia każdego źródła.”**
**Skrypt** albo formuła w arkuszu. Jest jedna dobra odpowiedź i nie ma tu czego oceniać.

**D. „Gdy źródło jest wersją roboczą, znajdź opublikowaną i porównaj liczby.”**
**Skill.** Wraca, wymaga oceny, a AI samo z siebie często tego nie sprawdzi.

**E. „Raport ma mieć tabelę z pięcioma kolumnami.”**
**Szablon**, który może leżeć obok skilla. Wzór pokazuje, jak wygląda dobry wynik, a skill mówi, kiedy po niego sięgnąć.

**F. „AI ma zajrzeć do płatnej bazy artykułów.”**
**Połączenie z bazą.** Tu brakuje dostępu, a skill go nie da. Może potem mówić, jak z tej bazy korzystać.

## 5. Cztery pytania o Twoje zadanie

[centralna część strony: pełna szerokość, wyróżnione tło]

Najpierw upewnij się, że AI ma dostęp do potrzebnych danych. Bez tego nie pomoże żadna z czterech odpowiedzi. Potem pytaj po kolei i zatrzymaj się przy pierwszym „tak”.

| Pytanie | Jeśli tak |
| --- | --- |
| **Czy robię to raz?** | **Prompt.** Dołącz plik, jeśli trzeba, i gotowe |
| **Czy to zasada, która obowiązuje w każdym zadaniu?** | **Stała instrukcja** w ustawieniach czatu albo projektu |
| **Czy wynik ma być za każdym razem identyczny, bez oceniania?** | **Skrypt, formuła albo makro** |
| **Czy to wraca i zależy od wiedzy, którą AI pomija albo której nie ma?** | **Skill** |

Cztery razy „nie”? Zostań przy prompcie. Wynik ma mieć stały układ? Dołóż szablon.

Jedno zadanie często dzieli się na części. W naszym skillu termin sprawdzenia liczy skrypt, a o tym, czy liczba ze źródła znaczy to samo co nasze zdanie, decyduje AI, a potem człowiek. Dobra zasada: **krok, w którym nie może być dowolności, oddaj skryptowi. Tam, gdzie trzeba ocenić sytuację, opisz cel, granice i pułapki.** [4]

## 6. Skill nie pomoże, jeśli…

- **Nie wnosi nic nowego.** W teście 98 gotowych skilli do programowania przy 92 nie wykryto istotnej różnicy. Pomagały te, które podawały procedurę, jaką AI samo by pominęło. [6]
- **Napisało go samo AI, bez Twojej wiedzy.** W innym teście skille przygotowane przez ludzi podniosły odsetek wykonanych zadań średnio z 34% do 51%, choć kilkunastu zadaniom zaszkodziły. Skille, które AI napisało sobie samo, pogorszyły wynik, częściowo dlatego, że w ogóle z nich nie korzystało. [5]
- **Nikt o niego nie dba.** Procedura się zmieni, a skill dalej będzie podawał starą.
- **Jest obcy.** Skill może kazać AI uruchomić kod albo wysłać dane. Instaluj tylko z zaufanego źródła, a jeśli nie umiesz ocenić, co jest w środku, poproś kogoś, kto umie. [7]

## 7. Teraz Ty

Wybierz zadanie, które robisz co najmniej raz w miesiącu i przy którym nowa osoba w zespole popełniłaby błąd. Zadaj mu cztery pytania z części 5.

**Wyszedł skill?** Niech AI Cię o niego wypyta. Ono pyta i spisuje, wiedza jest Twoja. Nie podawaj danych osobowych ani poufnych:

[blok z przyciskiem kopiowania]

> Chcę opisać powtarzalne zadanie tak, żeby AI umiało je wykonać bez moich dopowiedzeń. Zadanie: [jedno zdanie].
>
> Zadawaj mi pytania pojedynczo, najwyżej osiem. Pytaj o to, czego sam nie zgadniesz: kiedy zaczynam, co zawsze robię tak samo, o czym decyduję w trakcie i kiedy masz przerwać i mnie zapytać, co już kiedyś poszło źle i po czym poznaję dobry wynik.
>
> Na końcu napisz krótki plik SKILL.md. Na górze, między liniami z trzema myślnikami, daj pola name (małe litery bez polskich znaków, słowa połączone myślnikiem) i description (co robi i kiedy go użyć). Niżej: kroki, decyzje, które zostają po mojej stronie, pułapki, sprawdzenie wyniku. Niczego nie dopisuj od siebie. Gdzie brakuje informacji, wpisz „DO UZUPEŁNIENIA”.

**Sprawdź szkic:** otwórz nową rozmowę, wklej plik i poproś o wykonanie zadania na zmyślonym przykładzie. Każde miejsce, w którym musisz coś dopowiedzieć, to brakujące zdanie w skillu.

**Gdzie go potem trzymać?** Na początek w zwykłym pliku tekstowym, który wklejasz na początku rozmowy. To działa w każdym czacie. Potem poszukaj w ustawieniach albo pomocy swojego narzędzia słowa „skills” lub „umiejętności”. Jeśli je obsługuje, zapisz skill tam, a AI będzie mogło sięgać po niego samo.

[sekcja rozwijana: „Nie wyszedł skill”]
To też dobry wynik. Zapisz stałą zasadę w ustawieniach czatu, poproś AI o formułę do arkusza albo zostań przy prompcie.

### Podziel się jednym zdaniem

[panel; w Confluence czytelnik odpowiada w komentarzu pod stroną]
**Czego o Twoim zadaniu AI samo nie zgadnie?** Bez nazwisk i danych poufnych.

Przykład komentarza:

> Że w raporcie za grudzień zawsze brakuje dwóch ostatnich dni i trzeba poczekać do 5 stycznia.

## Dalej na własną rękę

**Zacznij tutaj:** [Twórz SKILLE, które PRACUJĄ za Ciebie](https://www.youtube.com/watch?v=WHSBMVaWsNo), kanał AI bez jaj (PL, 17 minut, sierpień 2026). O tym, jak w zwykłej rozmowie zauważyć materiał na skill.

- **Od twórców:** [What are skills?](https://www.youtube.com/watch?v=bjdBVZa66oU) (EN, 3 minuty).
- **Spoza Anthropic:** [What AI Agent Skills Are and How They Work](https://www.youtube.com/watch?v=Lg-meK5IU8Q), IBM Technology (EN, 12 minut).
- **Rozmowa:** [How AI agents & Claude skills work](https://www.youtube.com/watch?v=S_oN3vlzpMw), Greg Isenberg (EN, 35 minut), dla osób nietechnicznych.
- **Kurs:** [Introduction to agent skills](https://academy.claude.com/courses/introduction-to-agent-skills), Claude Academy (EN), dla osób pracujących z kodem.

## Źródła

[lista numerowana; numer w tekście prowadzi tutaj, a strzałka przy źródle wraca do tekstu]

1. Dell'Acqua i in., 2026, [Navigating the Jagged Technological Frontier](https://doi.org/10.1287/orsc.2025.21838), „Organization Science”. Badanie: 758 konsultantów, model z 2023 r. 32% to ocena jakości w zadaniach, z którymi AI sobie radziło. [Wersja robocza z 2023 r.](https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf) podaje ponad 40%.
2. Zhang, Murag, 2025, [Don't Build Agents, Build Skills Instead](https://www.youtube.com/watch?v=CEvIs9y1uog). Wystąpienie twórców formatu.
3. [Agent Skills: Specification](https://agentskills.io/specification). Dokumentacja otwartego standardu.
4. Anthropic, [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). Dokumentacja dostawcy.
5. Li i in., 2026, [SkillsBench](https://arxiv.org/abs/2602.12670). Test porównawczy: 87 zadań, głównie technicznych. Odrzucano zadania, w których nie było widać różnicy, więc zysk może być zawyżony. W 13 zadaniach skill zaszkodził. Skille napisane przez AI sprawdzono na trzech zestawach modelu i narzędzia.
6. Han i in., 2026, [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401). Test porównawczy: tylko programowanie. „Nie wykryto różnicy” to nie to samo co „na pewno jej nie ma”.
7. Anthropic, 2025, [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills). Artykuł dostawcy.
