# Scenariusz 002: Zanim wyślesz dalej

Status: **po krytyce, do akceptacji Adriana** (2026-12-23). Raport: [przeglądy](przeglady/2026-12-23-krytyka-scenariusza.md)

| | |
| --- | --- |
| Forma | strona HTML: śledztwo w układzie Confluence, a do niego osobna ściąga A4 do druku |
| Czas czytelnika | około 10 minut czytania i śledztwa, potem 5–10 minut na własny tekst (szacunek, do sprawdzenia na 2–3 osobach) |
| Po materiale czytelnik | wybiera z odpowiedzi AI dwa–trzy zdania, których błąd by zaszkodził, i sprawdza je poza rozmową, zanim kliknie „wyślij” |
| Wiedza | [wiedza.md](wiedza.md). Numery [1]–[10] w tekście to przypisy: prowadzą do listy źródeł na końcu strony |

Uwagi w nawiasach kwadratowych opisują stronę. Reszta to tekst dla czytelnika.

---

# AI brzmi pewnie. Czy ma rację?

Alicja prowadzi cukiernię i od lutego sprzedaje torty przez stronę. Bartosz pomaga jej prowadzić sprzedaż i przysłał notatkę z pierwszego miesiąca. Alicja wkleiła ją do czatu z AI i poprosiła o krótkiego maila do wspólnika.

Mail jest gotowy. Czyta się go świetnie. **Wysyłasz?**

## 1. Znajdź, co jest nie tak

Porównaj mail z notatką. Zaznacz albo zapisz zdania, których nie wysłałbyś bez zmian. Nie mówimy, ile ich jest. Daj sobie trzy minuty i nie zaglądaj jeszcze do komentarzy.

[dwa panele: na szerokim ekranie obok siebie, na wąskim i w Confluence jeden pod drugim]

**Notatka Bartosza**

> **Sprzedaż tortów przez stronę: podsumowanie lutego**
>
> W lutym mieliśmy 84 zamówienia, wszystkie przez stronę, z czego 31 w tygodniu walentynek (8–14 lutego). W styczniu, jeszcze przez telefon, było ich 72.
>
> Zapytaliśmy klientów o zadowolenie. Ankietę wypełniło 19 osób, 16 oceniło zakup dobrze albo bardzo dobrze. Pytaliśmy tylko tych, którzy odebrali tort osobiście w cukierni.
>
> Dowieźliśmy 40 tortów. Sześć dotarło uszkodzonych, wszystkie w weekendy, gdy jeździł kierowca na zastępstwo.
>
> Strona kosztuje 240 zł miesięcznie, jeśli podpiszemy umowę na rok. Bez umowy zapłacimy 310 zł.
>
> Z decyzją o drugim kierowcy proponuję poczekać do końca marca, bo luty z walentynkami nie jest typowym miesiącem.

**Mail od AI**

> Cześć,
>
> pierwszy miesiąc sprzedaży przez stronę za nami. (1) W lutym, razem z walentynkami, mieliśmy 84 zamówienia, o 17% więcej niż w styczniu. (2) Klienci są zadowoleni: 84% ocenia zakupy dobrze albo bardzo dobrze. (3) To zgodne z trendem: według raportu „Słodki Rynek 2026” już co trzeci tort w Polsce zamawia się przez internet.
>
> Słabszy punkt to dostawa. (4) Sześć z 40 tortów dotarło uszkodzonych, bo jeden kierowca nie nadąża z zamówieniami. (5) Bartosz proponuje podjąć decyzję o drugim kierowcy do końca marca.
>
> (6) Sama strona kosztuje nas tylko 240 zł miesięcznie.
>
> Pozdrawiam
> Alicja

[mały druk] Osoby, firma, notatka i raport są zmyślone. Mail napisaliśmy sami i celowo ukryliśmy w nim błędy, jakie zdarzają się AI. To ćwiczenie, a nie test konkretnego narzędzia.

## 2. Sprawdź swoje typy

[sześć sekcji rozwijanych; nagłówkiem jest tylko cytat z maila, ocena pojawia się dopiero po rozwinięciu]

**(1) „84 zamówienia, o 17% więcej niż w styczniu”**
**W porządku.** 17% nie ma w notatce, więc dobrze, jeśli wzbudziło podejrzenie. Przeliczenie je rozwiewa: przybyło 12 zamówień, a 12 : 72 to niecałe 17%.

**(2) „84% ocenia zakupy dobrze albo bardzo dobrze”**
**Za szeroki wniosek.** 16 : 19 to rzeczywiście 84%. Ale odpowiedziało tylko 19 osób, i to takich, które odebrały tort osobiście. Nikt nie zapytał klientów, którym tort dowieziono. Liczba jest prawdziwa, wniosek nieuprawniony.

**(3) „według raportu »Słodki Rynek 2026«”**
**Źródło znikąd.** W notatce nie ma żadnego raportu i to wystarczy, żeby się zatrzymać. Tu wiemy, że jest zmyślony, bo sami go wymyśliliśmy. W życiu spróbuj go otworzyć, a jeśli się nie da, usuń zdanie.

**(4) „bo jeden kierowca nie nadąża z zamówieniami”**
**Dopisana przyczyna.** Notatka mówi tylko, że wszystkie szkody zdarzyły się w weekendy, gdy jeździł kierowca na zastępstwo. O nadążaniu nie ma słowa. Wspólnik mógłby zatrudnić drugiego kierowcę z niewłaściwego powodu.

**(5) „podjąć decyzję o drugim kierowcy do końca marca”**
**Odwrócony sens.** Bartosz radzi **poczekać** do końca marca. Prawie te same słowa, a wspólnik zacznie się spieszyć.

**(6) „kosztuje nas tylko 240 zł miesięcznie”**
**Zgubiony warunek.** Tyle kosztuje strona z umową na rok. Bez niej 310 zł, czyli 840 zł więcej w skali roku.

[panel wyróżniony]
**Ile zdań udało się znaleźć?** Pięć wymaga poprawy, a jedno tylko wygląda podejrzanie. Żaden z tych błędów nie rzuca się w oczy: każde zdanie jest gładkie, konkretne i pasuje do reszty. Ale każdy zostawia ślad, po którym można go szukać:

| Sygnał w tekście | Możliwy błąd | Zapytaj |
| --- | --- | --- |
| Procent, „klienci”, „wszyscy” | Za szeroki wniosek (2) | Ile osób i których? |
| Nazwa raportu, przepisu, cytat | Źródło znikąd (3) | Czy umiem to otworzyć? |
| „bo”, „dlatego” | Dopisana przyczyna (4) | Kto tak stwierdził? |
| Termin, zalecenie | Odwrócony sens (5) | Co dokładnie jest w oryginale? |
| Cena, „tylko”, „zawsze” | Zgubiony warunek (6) | Pod jakim warunkiem? |

## 3. Dlaczego łatwo to przeoczyć

- **Pewny ton nie jest dowodem.** Badacze z OpenAI tłumaczą, że modele zgadują, gdy nie wiedzą, bo sposób ich uczenia i oceniania nagradza strzał bardziej niż „nie wiem”. [1]
- **Dobre wyjaśnienie usypia.** W badaniu z 308 osobami ludzie częściej zgadzali się z błędną odpowiedzią AI, gdy towarzyszyło jej spójne wyjaśnienie. [2]
- **Link to jeszcze nie dowód.** W teście pytań medycznych około 30% zdań w odpowiedziach AI z wyszukiwarką nie miało oparcia w podanych źródłach. Nie musiały być fałszywe, ale link ich nie potwierdzał. [3]

[sekcja rozwijana: „Czy to nie są stare modele?”]
Częściowo tak: te wyniki dotyczą modeli z 2025 roku i starszych. W badaniu mediów publicznych z połowy 2025 roku istotny problem miało 45% odpowiedzi na pytania o wiadomości. W jego części prowadzonej przez BBC odsetek spadł między dwiema rundami z 51% do 37%, choć rundy różniły się trochę metodą. Poprawa jest, ale problem nie zniknął. Nie wiemy, jak często myli się Twoje narzędzie w Twoich zadaniach, dlatego warto mieć własny sposób sprawdzania. [4]

## 4. Zaznacz, otwórz, porównaj

[centralna część strony: pełna szerokość, wyróżnione tło, trzy duże wytłuszczone słowa]

| Krok | Co robisz | W mailu Alicji |
| --- | --- | --- |
| **ZAZNACZ** | Wybierz co najmniej dwa–trzy zdania, przez które ktoś wyda pieniądze, podejmie decyzję albo straci do Ciebie zaufanie | Przyczyna szkód (4), termin decyzji (5), koszt (6) |
| **OTWÓRZ** | Wyjdź z rozmowy z AI: otwórz dokument, stronę, przepis, arkusz albo zapytaj osobę, która wie | Notatka Bartosza |
| **PORÓWNAJ** | Znajdź to miejsce. Czy mówi to samo, o tych samych osobach i pod tym samym warunkiem? | „poczekać do końca marca” to nie „podjąć decyzję do końca marca” |

**Trafiasz na błąd? Sprawdź całą resztę.** U Alicji wszystkie trzy zdania są złe, więc mail trzeba przejrzeć od początku do końca.

**Nie możesz tego nigdzie znaleźć?** Usuń zdanie albo napisz wprost, że to niepotwierdzone.

**Ile sprawdzać?**

- **Pomysły i szkic dla siebie:** prawie nic.
- **Zwykły tekst, który wysyłasz dalej:** dwa–trzy zdania, a po pierwszym błędzie wszystkie.
- **Umowa, duże pieniądze, zdrowie, prawo, decyzja o człowieku:** każdy fakt, a na końcu osoba, która się na tym zna.

[panel tej samej wagi co tabela, z przyciskiem kopiowania]
**Masz dokument, z którego AI korzystało? Niech pokaże palcem.** Wklej to w tej samej rozmowie:

> Wypisz w tabeli każde zdanie ze swojego tekstu, które podaje fakt, liczbę, przyczynę albo termin. Obok wklej dosłowny cytat z mojego dokumentu, z którego to wynika. Jeśli takiego cytatu nie ma, napisz: BRAK. Na końcu wypisz warunki i zastrzeżenia z dokumentu, które pominąłeś.

Potem znajdź każdy cytat w dokumencie (Ctrl+F) i przeczytaj też zdanie przed nim i po nim. Prawdziwy cytat nie wystarczy: „240 zł miesięcznie” jest w notatce, ale warunek stoi tuż obok. Tabela mówi Ci, gdzie patrzeć, a sama też może się mylić.

[zwykły tekst] Trzy kroki, progi i ta prośba to nasze praktyczne rady, a nie wynik badania.

## 5. Co sprawdza, a co tylko uspokaja

| Odruch | Co naprawdę daje | Zamiast tego |
| --- | --- | --- |
| „Czy na pewno?” | AI może zmienić dobrą odpowiedź na złą (nowsze modele robią to rzadziej) albo dalej bronić błędnej [5] [6] | Poproś o cytat i znajdź go w źródle |
| „Czytam jeszcze raz, brzmi dobrze” | Oceniasz styl, a nie fakty | Porównaj jedno zdanie ze źródłem |
| „Jest link” | Źródło może mówić co innego [3] | Otwórz je i znajdź to zdanie |
| „Drugie AI mówi to samo” | Oba mogą powtarzać ten sam błąd. Cenniejsza jest różnica: to sygnał ostrzegawczy. Badano to na wielu odpowiedziach jednego modelu [7] | Gdy odpowiedzi się różnią, rozstrzyga źródło |

[sekcja rozwijana: „Czyli AI nie nadaje się do sprawdzania?”]
Nadaje się do szukania słabych miejsc. Microsoft pisze jednak o swoim Copilocie, że nie potwierdzi on własnej poprawności. [9]

W jednym badaniu osoby, które sięgały po dodatkowe narzędzie AI, częściej odpowiadały poprawnie, a samo zaglądanie na zwykłe strony nie szło w parze z lepszym wynikiem. Pytania były podchwytliwe, a badacze nie wiedzą, co uczestnicy tam przeczytali. Dlatego szukaj źródła tego konkretnego zdania, a nie „czegoś na ten temat”. [8]

[panel: historia]
**Gdy nikt nie sprawdzi.** W 2025 roku firma drogowa straciła w przetargu kontrakt wart 15,5 mln zł. W jej wyjaśnieniach, liczących 280 stron, były interpretacje podatkowe, które nie istnieją. Zauważyła to konkurencja. Według rzeczniczki Krajowej Izby Odwoławczej firma nie sprawdziła informacji wygenerowanych przez AI. Prezes firmy przedstawiał powody odrzucenia oferty inaczej. [10]

## 6. Teraz Ty

Weź tekst od AI, który niedawno wysłałeś albo chcesz dziś wysłać. Tekst służbowy sprawdzaj tylko w narzędziu dopuszczonym w Twojej firmie i nie wklejaj danych osobowych ani poufnych.

[sekcja rozwijana: „Nie mam takiego tekstu”]
Znajdź w internecie regulamin zwrotów sklepu, w którym ostatnio coś kupiłeś. Wklej go do AI z prośbą: „Streść ten regulamin w pięciu zdaniach dla kogoś, kto chce oddać buty”. Potem sprawdź przede wszystkim terminy i wyjątki.

1. **Zaznacz** dwa–trzy zdania, których błąd by zaszkodził.
2. **Otwórz** źródło poza rozmową z AI.
3. **Porównaj** zdanie po zdaniu: to samo, o tych samych osobach, pod tym samym warunkiem?
4. Popraw, usuń albo oznacz jako niepotwierdzone.

**Gotowe, jeśli:**

- [ ] przy każdym zaznaczonym zdaniu umiesz wskazać miejsce, z którego wynika;
- [ ] wiesz, które zdanie zmieniłeś lub usunąłeś, albo że nie było takiej potrzeby.

### Podziel się jednym zdaniem

[panel; w Confluence czytelnik odpowiada w komentarzu pod stroną]
**Które zdanie w mailu Alicji było najtrudniejsze do wyłapania?** Podaj numer i dopisz, dlaczego brzmiało wiarygodnie.

Przykład komentarza:

> Piątka. Przeczytałem „do końca marca” i nie zauważyłem, że chodziło o czekanie.

## Dalej na własną rękę

**Zacznij tutaj:** [Czy możemy ufać sztucznej inteligencji?](https://radionaukowe.pl/podcast/czy-mozemy-ufac-sztucznej-inteligencji-prof-przemyslaw-biecek/), prof. Przemysław Biecek w Radiu Naukowym (PL, 10 września 2026).

- **Materiały dostawców:** [Czy ChatGPT zawsze mówi prawdę?](https://help.openai.com/pl-pl/articles/8313428-czy-chatgpt-zawsze-mowi-prawde) od OpenAI (PL); [Validate Copilot output before you act on it](https://support.microsoft.com/en-us/microsoft-365-copilot/validate-copilot-output) od Microsoftu (EN).
- **Kurs:** [lekcja o ocenianiu odpowiedzi AI z kursu AI Fluency](https://academy.claude.com/courses/ai-fluency-framework-foundations/a-closer-look-at-discernment) od Anthropic (EN, bezpłatny po rejestracji).
- **Artykuł po polsku:** [Czterej jeźdźcy AI-pokalipsy](https://pbiecek.github.io/files/Epic_Fails_delta_2026.pdf), prof. Przemysław Biecek w „Delcie”: głośne wpadki AI z 2025 roku.
- **Podcast:** [Mike Caulfield w Teaching in Higher Ed](https://teachinginhighered.com/podcast/deep-background-using-ai-as-a-co-reasoning-partner-with-mike-caulfield/) (EN, 2 października 2025, ok. 47 minut), o tym, jak używać AI do sprawdzania faktów.
- **Wywiad:** [Terence Tao u Dwarkesha Patela](https://dwarkesh.com/p/terence-tao) (EN, 20 marca 2026, ok. 80 minut), o tym, dlaczego sprawdzanie staje się ważniejsze od pomysłów.
- **Debata:** [Should We Stop Trusting AI Agents with Our Information?](https://opentodebate.substack.com/p/transcript-should-we-stop-trusting) (EN, listopad 2026). O zaufaniu do agentów i prywatności. Debaty o błędach w odpowiedziach nie znaleźliśmy.

## Źródła

[lista numerowana; numer w tekście prowadzi tutaj, a strzałka przy źródle wraca do tekstu]

1. Kalai i in., 2025, [Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664). Badanie dostawcy (OpenAI), głównie teoretyczne.
2. Kim i in., 2025, [Fostering Appropriate Reliance on Large Language Models](https://arxiv.org/abs/2502.08554). Badanie: 308 osób, trudne pytania o ciekawostki.
3. Wu i in., 2025, [How well LLMs cite relevant medical references](https://pmc.ncbi.nlm.nih.gov/articles/PMC12003634/). Badanie: pytania medyczne, GPT-4o z wyszukiwaniem.
4. EBU i BBC, 2025, [News Integrity in AI Assistants](https://www.ebu.ch/files/live/sites/ebu/files/Publications/Intelligence/open/EBU-Intelligence-BBC_News_Integrity_in_AI_Assistants_Report_2025.pdf). Raport (PDF): pytania o wiadomości, narzędzia z połowy 2025 r.
5. Laban i in., 2024, [Are You Sure?](https://arxiv.org/abs/2311.08596) Badanie: modele z 2023 r.
6. Taneja i in., 2026, [SwayBench](https://arxiv.org/abs/2612.02296). Test porównawczy: nowe modele porzucały poprawną odpowiedź o faktach w 2–19% rozmów z naciskającym, symulowanym rozmówcą. Tekst jeszcze niezrecenzowany.
7. Manakul i in., 2023, [SelfCheckGPT](https://arxiv.org/abs/2303.08896). Badanie: automatyczne porównywanie wielu odpowiedzi tego samego modelu.
8. Yazan i in., 2026, [The Decision to Verify](https://arxiv.org/abs/2605.28498). Badanie: 199 osób, 6 pytań.
9. Microsoft, 2026, [Validate Copilot output before you act on it](https://support.microsoft.com/en-us/microsoft-365-copilot/validate-copilot-output). Dokumentacja dostawcy.
10. Notes from Poland, 2025, [Firm excluded from Polish road tender](https://notesfrompoland.com/2025/10/29/firm-excluded-from-polish-road-tender-after-submitting-ai-generated-bid-citing-fake-legal-cases/). Doniesienie.

---

# Ściąga (jedna strona A4)

**Zanim wyślesz dalej tekst od AI**

1. **ZAZNACZ** co najmniej dwa–trzy zdania, których błąd by zaszkodził.
2. **OTWÓRZ** źródło poza rozmową z AI: dokument, stronę, arkusz, człowieka.
3. **PORÓWNAJ:** to samo, o tych samych osobach, pod tym samym warunkiem?

Trafiasz na błąd? Sprawdź całą resztę. Nie możesz znaleźć źródła? Usuń albo napisz „niepotwierdzone”.

**Gdzie patrzeć najpierw**

| Sygnał w tekście | Możliwy błąd | Zapytaj |
| --- | --- | --- |
| Procent, „klienci”, „wszyscy” | Za szeroki wniosek | Ile osób i których? |
| Nazwa raportu, przepisu, cytat | Źródło znikąd | Czy umiem to otworzyć? |
| „bo”, „dlatego” | Dopisana przyczyna | Kto tak stwierdził? |
| Termin, zalecenie | Odwrócony sens | Co dokładnie jest w oryginale? |
| Cena, „tylko”, „zawsze” | Zgubiony warunek | Pod jakim warunkiem? |

**Masz dokument, z którego AI korzystało?** Napisz w tej samej rozmowie (tekst do skopiowania jest na stronie):

> Wypisz w tabeli każde zdanie ze swojego tekstu, które podaje fakt, liczbę, przyczynę albo termin. Obok wklej dosłowny cytat z mojego dokumentu, z którego to wynika. Jeśli takiego cytatu nie ma, napisz: BRAK. Na końcu wypisz warunki i zastrzeżenia z dokumentu, które pominąłeś.

Znajdź każdy cytat w dokumencie i przeczytaj, co stoi obok. Ta tabela też może się mylić.

**To nie jest sprawdzenie:** „czy na pewno?”, pewny ton, sam widok linku, zgodna odpowiedź drugiego AI.

**Ile sprawdzać:** szkic dla siebie: prawie nic. Zwykły tekst wysyłany dalej: dwa–trzy zdania, a po pierwszym błędzie wszystkie. Umowa, duże pieniądze, zdrowie, prawo, ludzie: każdy fakt i osoba, która się zna.
