> Eksport z dokumentu w Claude: https://claude.ai/artifact/WTW3m5MZQqGgsENG8ZvXBL (stan na 12.12.2026). Wersja żywa jest pod linkiem; ten plik to kopia do pracy w repo.

# Weryfikacja faktów i źródeł – szkolenie Chapter Leader AI

Dec 12, 2026 · @Adrian

Wszystkie osiem twierdzeń się trzyma. Poprawki dotyczą źródeł i niuansów: jeden błędny link arXiv przy Riemannie, nieodnaleziony artykuł Scientific American, skrót cytatu Tao i brak wzmianki o nowszych danych METR.

| Twierdzenie w materiałach | Czy się trzyma | Etykieta | Źródło pierwotne |
| --- | --- | --- | --- |
| Riemann: dowód z Claude, sprawdzony w Lean w ciągu doby; 17 mln linii | Tak (17 374 215 linii); formalnie sprawdzony, bez recenzji i bez ludzkiego zrozumienia | raport | [Lean FRO i Mathlib, 21.11.2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/), [Sutherland, MIT](https://math.mit.edu/~drew/grh/) |
| BCG: 25,1% szybciej, jakość \~40% / 32% | Tak; 40% to wersja robocza z 2023, 32% to wersja opublikowana w 2026 | badanie | [Organization Science 2026](https://www.hbs.edu/ris/Publication%20Files/dell-acqua-et-al-2026-navigating-the-jagged-technological-frontier_5c589c8c-fbb5-458f-b285-c944746cd717.pdf) |
| Tao 2024: o1 jak „przeciętny doktorant” | Tak, ale tylko „przy wielu podpowiedziach” | doniesienie | [Mathstodon, 09.2024](https://mathstodon.xyz/@tao/113132503432772494) |
| METR: +24% oczekiwane, +20% odczuwane, −19% zmierzone | Tak, dla narzędzi z początku 2025; aktualizacja z 2026 jest niejednoznaczna | badanie | [METR, 10.07.2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) |
| P&G: osoba z AI = zespół bez AI, mniej silosów, lepsze emocje | Tak (791 osób) | badanie | [Organization Science 2026](https://pubsonline.informs.org/doi/pdf/10.1287/orsc.2025.20702) |
| MIT NANDA: 95% to przestroga, raport niezrecenzowany | Tak | raport | [raport MIT NANDA, 08.2025](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf) |
| Shopify: AI jako podstawowe oczekiwanie, etaty po wykazaniu, że AI nie wystarczy | Tak | doniesienie | [memo na X, 7.04.2025](https://x.com/tobi/status/1909231499448401946) |
| Duolingo: AI-first, krytyka, prezes przyznał brak kontekstu | Tak | doniesienie | [wpis na LinkedIn, 05.2025](https://www.linkedin.com/posts/luis-von-ahn-duolingo_one-of-the-most-important-things-leaders-activity-7331386411670982658-jpfX/), NYT przez [Fortune, 18.08.2025](https://fortune.com/2025/08/18/duolingo-ceo-admits-controversial-ai-memo-did-not-give-enough-context-insists-company-never-laid-off-full-time-employees/) |

Etykiety: **badanie**: eksperyment z opisaną metodą (recenzowany albo preprint). **Raport**: dokument organizacji bez recenzji (raport, oświadczenie, strona weryfikacji). **Doniesienie**: wpis, memo lub artykuł medialny.

## Hipoteza Riemanna i 17 mln linii Lean

Twierdzenie się trzyma, a liczba 17 374 215 linii jest potwierdzona co do linii przez niezależną weryfikację z MIT. Do poprawy jest jedno źródło na slajdzie: arXiv 2611.38553 to esej historyczny, nie źródło o dowodzie.

**Etykieta:** raport (oświadczenie Lean FRO i Mathlib, strona weryfikacji MIT) + doniesienie (media).

- **Co się zgadza.** 20.11.2026 Levent Alpöge opublikował bibliotekę Lean z dowodem zrobionym z Claude. 21.11.2026 Lean FRO i Mathlib Initiative uznały, że „zarówno sformułowanie, jak i dowód są poprawne” według czterech kryteriów: poprawne sformułowanie, biblioteka się kompiluje, kod dowodzi tego sformułowania, dowód w Lean jest ważny ([oświadczenie Lean FRO i Mathlib](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)).
- **17 mln linii.** Andrew Sutherland (MIT) podaje 175 187 plików i 17 374 215 linii, z czego 15 531 759 to kod, a reszta to puste linie ([strona weryfikacji Sutherlanda](https://math.mit.edu/~drew/grh/)). Na slajdzie można zostawić „ok. 17,4 mln linii”. Istnieje też skrócona wersja dowodu, ok. 76 000 linii ([lsernau/grh-lean](https://github.com/lsernau/grh-lean)), więc 17 mln dotyczy oryginalnego archiwum.
- **„W ciągu doby”.** Oświadczenie Lean FRO wyszło dzień po publikacji, więc to sformułowanie się broni. Pełne kontrole jądrem Lean (tryb paranoid) trwały do 23.11, a `lake comparator` przeszedł 25.11 (strona Sutherlanda).
- **Status.** Weryfikacja formalna: tak. Recenzja i ludzkie zrozumienie: brak. Clay Mathematics Institute nazywa ogłoszenie historycznym, ale nie przyznaje nagrody i zapowiada niespieszną ocenę ([Clay, aktualizacja z 4.12.2026](https://www.claymath.org/news/millennium-prize-problems-update/)).
- **Zarzut Nielsena.** J. L. Nielsen twierdzi, że formalizacja dowodzi tautologii, bo jeden predykat to stała `True`. Niezależny audyt potwierdza ten fakt, ale uznaje, że nie podważa on dowodu sprawdzonego przez jądro ([Schiller, arXiv 2611.37492](https://arxiv.org/abs/2611.37492)). Zarzut nie stał się konsensusem: slajd mówi to poprawnie.
- **„250 000 stron”.** Alpöge przyznał 23.11, że przypis był żartem ([przegląd statusu, Cairn Commons](https://cairn-commons.com/guides/riemann-hypothesis-proof-claim-november-2026)). Zakaz używania tej liczby jest słuszny.
- **Do poprawy.** [arXiv 2611.38553](https://arxiv.org/abs/2611.38553) to esej Hiroki Fukui (psychiatra sądowy) o historii recenzji, a nie praca o dowodzie. Zamiast niego podać stronę Sutherlanda albo [notatkę Alpöge](https://alpo.ge/remark.pdf). Artykułu Scientific American o tym dowodzie nie udało się odnaleźć: albo podać link, albo zastąpić go [IEEE Spectrum](https://spectrum.ieee.org/riemann-ai-proof) lub [TechCrunch, 20.11.2026](https://techcrunch.com/2026/11/20/ai-claimed-a-solution-to-the-167-year-old-riemann-hypothesis-and-a-human-did-too/).

## Harvard × BCG: \~25% szybciej i \~40% / 32% jakości

Liczby na slajdach się zgadzają, pod warunkiem że jakość podajemy jako 32% z wersji opublikowanej, a nie \~40% z wersji roboczej. Deck już tak robi.

**Etykieta:** badanie (eksperyment z losowym przydziałem, recenzowane).

| Wskaźnik | Wersja robocza 2023 | Wersja opublikowana 2026 |
| --- | --- | --- |
| Więcej zadań | 12,2% | 12,2% |
| Szybciej | 25,1% | 25,1% |
| Jakość | „ponad 40%” | średnio 32% (29,9–33,9% zależnie od grupy) |
| Poza granicą możliwości AI | −19 pp poprawnych rozwiązań | −19 pp (84,5% w grupie kontrolnej vs 60% i 70,6% z AI) |

- **Źródło pierwotne (opublikowane):** Dell’Acqua i in., „Navigating the Jagged Technological Frontier”, *Organization Science*, online 11.03.2026, 758 konsultantów BCG, GPT-4 ([PDF HBS](https://www.hbs.edu/ris/Publication%20Files/dell-acqua-et-al-2026-navigating-the-jagged-technological-frontier_5c589c8c-fbb5-458f-b285-c944746cd717.pdf), [DOI 10.1287/orsc.2025.21838](https://pubsonline.informs.org/doi/pdf/10.1287/orsc.2025.21838)).
- **Wersja robocza:** HBS Working Paper 24-013, 2023 ([PDF](https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf)). To z niej pochodzi popularne „40%”.
- **Uwaga:** 32% to ocena ludzi (trzech oceniających, skala 1–10). Ocena GPT-4 dała mniejszy efekt, 17–19%. Warto to mieć w odpowiedzi na pytanie z sali.

## Cytat Terence'a Tao z 2024

Cytat jest prawdziwy, ale skrót „AI jak przeciętny doktorant” gubi połowę sensu: Tao mówił, że o1 dochodzi do poprawnego rozwiązania dopiero po wielu podpowiedziach.

**Etykieta:** doniesienie (wpis Tao w mediach społecznościowych, źródło pierwotne).

- **Źródło pierwotne:** [wpis Tao na Mathstodon, wrzesień 2024](https://mathstodon.xyz/@tao/113132503432772494); kopia i kontekst u [Simona Willisona, 15.09.2024](https://simonwillison.net/2024/Sep/15/terrence-tao/).
- **Dokładne słowa:** o1 „could work its way to a correct (and well-written) solution *if* provided a lot of hints and prodding”, co było „roughly on par with trying to advise a mediocre, but not completely incompetent, graduate student”. Model nie generował sam kluczowych pomysłów i robił nietrywialne błędy.
- **Propozycja brzmienia:** „Tao, 2024: praca z o1 przypominała prowadzenie przeciętnego, ale nie całkiem niekompetentnego doktoranta, i to przy wielu podpowiedziach”.
- **Cytat z 2026 („oszczędza więcej czasu, niż marnuje”):** potwierdzony, wypowiedź z konferencji IPAM w marcu 2026, opisana przez [OpenAI Academy, 6.03.2026](https://academy.openai.com/public/blogs/terence-tao-ai-is-ready-for-primetime-in-math-and-theoretical-physics-2026-03-06/). To blog dostawcy AI, więc etykieta: doniesienie. W artykule Quanta z 06.2026, który podaje dokument roboczy, tego cytatu nie ma.
- **ETP (22 mln implikacji):** potwierdza [Quanta, 06.2026](https://www.quantamagazine.org/how-terry-tao-became-an-evangelist-for-ai-in-math-20260608/): ponad 99% z 22 mln implikacji rozstrzygnięto w kilka dni. Problemów Erdősa ten artykuł nie dotyczy.

## METR: oczekiwali +24%, czuli +20%, zmierzono 19% wolniej

Liczby się zgadzają. Trzeba jednak dodać, że sam METR nazywa ten wynik migawką z początku 2025 roku i w lutym 2026 opublikował nowsze dane.

**Etykieta:** badanie (randomizowany eksperyment, preprint bez recenzji).

- **Źródło pierwotne:** Becker i in., METR, 10.07.2025 ([wpis METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), [arXiv 2507.09089](https://arxiv.org/abs/2507.09089)).
- **Co się zgadza:** 16 doświadczonych programistów open source, 246 zadań we własnych repozytoriach, losowo z AI lub bez. Prognoza +24%, odczucie po fakcie ok. +20%, pomiar: zadania z AI trwały o 19% dłużej. Narzędzia: głównie Cursor Pro z Claude 3.5/3.7 Sonnet.
- **Aktualizacja z 24.02.2026:** 57 programistów, 800+ zadań, narzędzia z końca 2025. Szacunki wskazują raczej na przyspieszenie (ok. 18% u części pierwotnej grupy, ok. 4% u nowych), ale przedziały ufności obejmują zero, a METR uznaje te dane za słaby sygnał ([aktualizacja METR](https://metr.org/blog/2026-02-24-uplift-update/)).
- **Wniosek dla slajdu:** przesłanie „odczucie to nie pomiar” dalej stoi, bo luka między odczuciem a pomiarem była duża. Nie mówić jednak, że „AI spowalnia programistów” jako fakt na dziś. Do notatek dodać jedno zdanie o aktualizacji z 2026.

## Harvard × P&G: „cybernetyczny członek zespołu”

Twierdzenie się trzyma: osoba z AI dorównała zespołowi bez AI, AI zmniejszyło silosy i poprawiło emocje uczestników.

**Etykieta:** badanie (prerejestrowany eksperyment terenowy, recenzowane).

- **Źródło pierwotne:** Dell’Acqua i in., „The Cybernetic Teammate”, *Organization Science*, online 12.06.2026 ([DOI 10.1287/orsc.2025.20702](https://pubsonline.informs.org/doi/pdf/10.1287/orsc.2025.20702)); wcześniej [NBER w33641](https://www.nber.org/papers/w33641), 2025.
- **Próba:** 791 analizowanych profesjonalistów P&G (826 uczestników). Liczba 791 na slajdzie jest poprawna.
- **Wyniki:** osoba z AI +0,373 SD, zespół bez AI +0,245 SD wobec osoby bez AI. Bez AI ludzie z działów handlowych proponowali rozwiązania handlowe, a z R&D techniczne; z AI propozycje były bardziej zrównoważone. Pozytywne emocje: +0,457 SD (osoba z AI), +0,635 SD (zespół z AI).
- **Uwaga:** zespół z AI nie był istotnie lepszy od zespołu bez AI w średniej jakości, ale częściej trafiał do 10% najlepszych rozwiązań (+9,2 pp).

## Raport MIT NANDA: „95% pilotaży bez efektu”

Slajd-przestroga się trzyma: raport nie był recenzowany, a 95% wynika w dużej mierze ze złego odczytania danych. Liczba „ponad 90%” jest w raporcie, ale dotyczy firm, a nie pracowników.

**Etykieta:** raport (niezrecenzowany, 26 stron, sierpień 2025).

- **Źródło pierwotne:** MIT Project NANDA, „The GenAI Divide: State of AI in Business 2025” ([PDF raportu](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf)); medialny start: [Fortune, 18.08.2025](https://finance.yahoo.com/news/mit-report-95-generative-ai-105412686.html).
- **Krytyka:** według [80,000 Hours (Rob Wiblin, 2026)](https://forum.effectivealtruism.org/posts/q92qq7XCCLJonA6CH/the-story-behind-the-bad-ai-stat-that-moved-markets-and) 60% badanych firm rozważało własne narzędzia, 20% je pilotowało, a 5% wdrożyło. Czyli 80% w ogóle nie miało pilotażu, a wśród pilotujących sukces osiągnęła mniej więcej co czwarta. Raport sam opisuje swój wykres jako 95% porażek. Próba to ok. 52 wywiady i ankieta 153 osób, a nie 150 wywiadów i 350 osób, jak podawały media. Zob. też [HPCwire/BigDATAwire, 4.09.2025](https://www.hpcwire.com/bigdatawire/2025/09/04/mit-report-flags-95-genai-failure-rate-but-critics-say-it-oversimplifies/).
- **„Ponad 90%”:** dokładne brzmienie: „workers from over 90% of the companies we surveyed reported regular use of personal AI tools for work tasks” ([VentureBeat](https://venturebeat.com/ai/mit-report-misunderstood-shadow-ai-economy-booms-while-headlines-cry-failure)). Na slajdzie jest „pracownicy ponad 90% firm regularnie używają AI”, co jest poprawne. Warto dopisać „prywatnych narzędzi AI”, bo o to chodzi w tym zdaniu.
- **Do poprawy:** slajd cytuje „Futuriom (krytyka)”. Tego tekstu nie sprawdzałem; jeśli nie ma pod ręką linku, lepiej zastąpić go HPCwire albo VentureBeat.

## Memo CEO Shopify (2025)

Twierdzenie się trzyma: memo Tobiego Lütke uznało odruchowe używanie AI za podstawowe oczekiwanie, objęło też jego samego i zarząd, a przed prośbą o nowy etat zespół musi pokazać, dlaczego nie da się tego zrobić z AI.

**Etykieta:** doniesienie (dokument pierwotny: memo opublikowane przez autora na X) + media.

- **Źródło pierwotne:** [wpis Tobiego Lütke na X z treścią memo, 7.04.2025](https://x.com/tobi/status/1909231499448401946). Memo trafiło do pracowników pod koniec marca 2025, publicznie 7.04.2025.
- **Dokładne brzmienie:** „Reflexive AI usage is now a baseline expectation at Shopify” ([Digital Commerce 360, 8.04.2025](https://www.digitalcommerce360.com/2025/04/08/internal-memo-shopify-ceo-declares-ai-non-optional/)). Zespoły „must demonstrate why they cannot get what they want done using AI” przed prośbą o etaty; zasady obejmują wszystkich, „including himself and the executive team” ([Fortune, 8.04.2025](https://fortune.com/2025/04/08/shopify-ceo-ai-automation-no-new-hires-tech-jobs/)).
- **Oceny okresowe:** pytania o użycie AI w ocenach okresowych i ocenach koleżeńskich potwierdzają media (Fortune, Digital Commerce 360). To parafraza memo, nie cytat.
- **Uwaga:** slajd mówi „Zanim zespół poprosi o nowy etat, pokazuje, dlaczego nie osiągnie celu z AI”. To wierna parafraza.

## Duolingo „AI-first” i fala krytyki

Twierdzenie się trzyma: memo z kwietnia 2025 zapowiadało mniej kontraktorów i etaty tylko tam, gdzie nie da się zautomatyzować; po krytyce Luis von Ahn przyznał, że nie dał kontekstu, i zapewnił, że nie zwalnia pracowników etatowych.

**Etykieta:** doniesienie (dokument pierwotny: wpisy prezesa na LinkedIn) + media.

- **Memo, kwiecień 2025:** opublikowane przez von Ahna na LinkedIn jako e-mail do całej firmy. Stopniowe ograniczanie kontraktorów do „work that AI can handle”, nowe etaty tylko gdy „a team cannot automate more of their work” ([Fortune, 18.08.2025](https://fortune.com/2025/08/18/duolingo-ceo-admits-controversial-ai-memo-did-not-give-enough-context-insists-company-never-laid-off-full-time-employees/); omówienie z 28.04.2025 u [Simona Willisona](https://simonwillison.net/2025/Apr/28/luis-von-ahn/)).
- **Pierwsze sprostowanie, maj 2025:** wpis von Ahna na LinkedIn: „When I released my AI memo a few weeks ago, I didn't do that well” i „I do not see AI as replacing what our employees do” ([wpis na LinkedIn](https://www.linkedin.com/posts/luis-von-ahn-duolingo_one-of-the-most-important-things-leaders-activity-7331386411670982658-jpfX/)).
- **Przyznanie się, sierpień 2025:** w wywiadzie dla New York Times (17.08.2025): „This was on me. I did not give enough context” oraz „We've never laid off any full-time employees. We don't plan to” (cytaty za Fortune, 18.08.2025; zob. też [TechCrunch, 17.08.2025](https://techcrunch.com/2025/08/17/duolingo-ceo-says-controversial-ai-memo-was-misunderstood)).
- **Uwaga:** slajd jest zgodny ze źródłami. Do notatek można dodać, że pierwsze sprostowanie przyszło już w maju, a nie dopiero w sierpniu.

## Rekomendowane poprawki w materiałach

- [ ] Slajd „Riemann”: zamienić „arXiv 2611.38553” na [stronę weryfikacji Sutherlanda](https://math.mit.edu/~drew/grh/) albo [notatkę Alpöge](https://alpo.ge/remark.pdf).
- [ ] Slajd „Riemann” i „Od kartki i ołówka”: dodać link do artykułu Scientific American albo zastąpić go [IEEE Spectrum](https://spectrum.ieee.org/riemann-ai-proof).
- [ ] Slajd „Riemann”: opcjonalnie „ok. 17,4 mln linii (w tym 15,5 mln linii kodu)”.
- [ ] Dokument roboczy: usunąć dopisek „Liczbę 17 mln linii potwierdzić w drugim źródle”, bo potwierdza ją strona Sutherlanda.
- [ ] Cytat Tao z 2024: dodać „przy wielu podpowiedziach”.
- [ ] Cytat Tao z 2026: podać źródło (IPAM, marzec 2026, opis w OpenAI Academy) zamiast Quanta.
- [ ] Notatki do slajdu z METR: jedno zdanie o aktualizacji z 24.02.2026.
- [ ] Slajd MIT: „prywatnych narzędzi AI” w zdaniu o ponad 90% firm; zastąpić „Futuriom” sprawdzonym linkiem.
- [ ] Slajd „Źródła i ich wiarygodność”: Shopify i Duolingo opisać jako „wpis lub memo autora + media”.

## Źródła

Wszystkie linki powyżej otwarto 12.12.2026. Artykułu Scientific American o dowodzie Riemanna ani tekstu Futuriom nie odnaleziono.
