> Eksport z dokumentu w Claude: https://claude.ai/artifact/7vpejDBrAT4Vymb7oh3mBM (stan na 12.12.2026). Wersja żywa jest pod linkiem; ten plik to kopia do pracy w repo.

# Szkolenie AI dla Chapter Leaderów — materiał roboczy

Dec 10, 2026 · @Adrian

## Założenia

Szkolenie ma zmienić domyślne pytanie Chapter Leaderów z „gdzie mogę użyć AI?” na „dlaczego nie użyłem AI w ostatnim zadaniu?” i przekonać, że każdy powinien zbudować własny styl pracy z AI. Praktyka dzieje się po szkoleniu, z toolboxem.

| Parametr | Ustalenie |
| --- | --- |
| Format | Online, 60 minut + pytania |
| Odbiorcy | Chapter Leaderzy z całego przekroju ról (dev, analiza, QA, BI, DS) w równych proporcjach; różny poziom doświadczenia z AI |
| Narzędzie | Microsoft 365 Copilot Chat bez licencji, dostępny dla wszystkich: Notebooks, zapisane prompty, pamięć użytkownika |
| Cel | Adopcja i praktyka; dobrowolna kaskada do zespołów, jeśli liderzy uznają, że ma to sens |
| Przesłanie | Nie narzucam swojego stylu: pokazuję, że się da, a każdy buduje własny system |
| Przykłady | Od podstawowych do sprytnych i kreatywnych; także moje prywatne systemy (jadłospis, ChoirBookAI, organista, korepetycje, Lean, Data Science) jako galeria bez szczegółów |
| Dane | Organizacja odpowiada za zabezpieczenia; przykłady zwaliduję z odpowiedzialnymi przed szkoleniem. Roboczo: wszystko można wykonać w narzędziu |
| Prezentacja | Wspiera storytelling: główna narracja bez zatrzymywania się na szczegółach; pogłębienia, analizy i źródła w appendixie |
| Po szkoleniu | Toolbox: zadania z Copilot Chat od podstawowych do kreatywnych + pytania do dyskusji w chapterze i do samorefleksji; wspólne miejsce na prompty i pomysły |

**Kluczowa rama dla liderów:** badanie MIT NANDA (2025) wskazuje, że wdrożenia udają się częściej, gdy adopcję prowadzą menedżerowie liniowi, a nie tylko centralne zespoły AI. Chapter Leaderzy są dokładnie tą warstwą.

### Do ustalenia

- [ ] Walidacja przykładów demo z osobami odpowiedzialnymi za bezpieczeństwo
- [ ] Czy pamięć Copilot Chat niezawodnie przywołuje definicje #hashtagów (test na 3 przykładach)
- [ ] Gdzie fizycznie leży toolbox i wspólne miejsce na prompty (folder, kanał Teams)
- [ ] Czy jest firmowy szablon prezentacji

## Teza i storytelling

Teza: **odwróć ciężar dowodu.** Przy każdym zadaniu z informacją AI jest domyślnym pierwszym krokiem, a rezygnacja z niego wymaga powodu, który umiesz nazwać. Drugie przesłanie: **zbuduj własny styl** — nie kopiuj cudzego.

Warianty hasła do wyboru:

- „Dlaczego nie użyłem AI w ostatnim zadaniu?” (wersja osobista, najmocniejsza)
- „Nie pytaj, gdzie użyć AI. Zapytaj, dlaczego go nie użyłeś.” (wersja hasłowa)
- Dla liderów: „Dlaczego mój zespół nie użył AI w ostatnim sprincie?”

### Łuk narracyjny

1. **Romantyk na strychu.** Matematyka jako samotne rzemiosło: jeden geniusz, lata pracy, kartka i ołówek.
2. **Fabryka prawdy.** Equational Theories Project Tao: 22 mln implikacji, ludzie + automaty + Lean. AI przesuwa około setki problemów Erdősa do „rozwiązanych”, głównie przez odnalezienie istniejącej wiedzy.
3. **Kulminacja: Riemann.** Listopad 2026: dowód Hipotezy Riemanna zrobiony przez matematyka z Claude, zweryfikowany w Lean w ciągu doby. 17 mln linii, których nikt nie przeczytał, a jednak wiemy, że są poprawne; nikt jeszcze nie wie, dlaczego. (Liczba „250 000 stron” była żartem autora: nie używać.) Kilka pytań zostawiamy otwartych.
4. **Formuła.** Ekspert + weryfikacja + wspólna baza wiedzy + AI = matematyka „przemysłowa”.
5. **To jest wasza formuła.** Eksperci = wy. Lean = testy, review, DoD. Mathlib = Confluence, SharePoint, repozytoria, Teams. AI = Copilot Chat, który ma każdy.
6. **Co mówią dane (z cieniami).** Poszarpana granica (BCG), AI jako członek zespołu (P&G), odczucie to nie pomiar (METR).
7. **Czasowniki i odwrócone pytanie.** Wszędzie, gdzie przetwarzasz, analizujesz, syntetyzujesz, tłumaczysz formę w formę, wykonujesz procedurę, porządkujesz dane w wiedzę albo przygotowujesz decyzję. Dwuminutowy audyt w czacie spotkania.
8. **Copilot, który „nie umie”.** Drabina od jednego zdania do własnego systemu; #hashtag w pamięci jako skill; łańcuch kroków jako agent.
9. **Mój warsztat.** Galeria własnych systemów, także prywatnych: dowód, że to działa wszędzie, gdzie jest informacja.
10. **Twój styl, nie mój.** Zauważ, zapisz, udoskonalaj. Toolbox i wspólne miejsce na pomysły.
11. **Powrót na strych.** Romantyk nie zniknął: wybiera problem, ocenia piękno dowodu, podpisuje wynik.

## Plan prezentacji

Główna część to 23 slajdy na 60 minut online; 9 slajdów appendixu służy do pytań i do rozesłania.

| Blok | Czas | Slajdy | Cel bloku | Forma |
| --- | --- | --- | --- | --- |
| A. Hook: matematyka przemysłowa | 0–12 min | 1–6 | Zaskoczyć (Erdős, ETP, Riemann) i dać formułę do odniesienia do siebie | Opowieść |
| B. Co mówią dane | 12–20 min | 7–10 | Wiarygodność: światło i cień | Wykład |
| C. Teza | 20–28 min | 11–13 | Czasowniki, odwrócone pytanie, 2-minutowy audyt | Wykład + wpisy w czacie spotkania |
| D. Copilot Chat | 28–50 min | 14–20 | Od jednego zdania do własnego systemu; galeria moich przykładów | Demo na żywo |
| E. Zamknięcie | 50–60 min | 21–23 | Własny styl, toolbox, klamra | Opowieść |
| Pytania | po 60 min | appendix | Odpowiedzi z pogłębień i źródeł | Rozmowa |

### Slajdy główne

1. Tytuł: „Dlaczego nie użyłeś AI?”
2. Romantyk na strychu
3. Fabryka prawdy: ETP i problemy Erdősa
4. Hipoteza Riemanna: sprawdzona, zanim zrozumiana
5. Formuła: ekspert + weryfikacja + baza wiedzy + AI
6. Wasza formuła już tu jest
7. Granica jest poszarpana i ruchoma (BCG)
8. AI zachowuje się jak członek zespołu (P&G)
9. Odczucie to nie pomiar (METR)
10. Sześć przekonań na start
11. Wszędzie, gdzie pracujesz z informacją (czasowniki)
12. Teza: odwrócone pytanie
13. Audyt ostatniego tygodnia, 2 minuty
14. Separator: Copilot Chat
15. Funkcja to opakowanie, zawartość zrobisz sam
16. Drabina: od jednego zdania do systemu zespołu
17. Anatomia dobrego promptu (demo)
18. Twój własny #hashtag w pamięci Copilota (demo)
19. Od transkrypcji do decyzji (demo)
20. Mój warsztat: galeria przykładów
21. Nie kopiuj mojego stylu. Zbuduj własny.
22. Toolbox do samodzielnej praktyki
23. Powrót na strych

### Appendix

24. Separator appendixu · 25. Pytania otwarte do dyskusji · 26. 95% pilotaży (MIT) · 27. Frontier Professionals (Microsoft) · 28. Czasowniki × role · 29. Procedura w pliku · 30. Pięć nawyków chaptera · 31. Plan na 30 dni · 32. Źródła

## Skrypt prowadzącego

Skrypt to szkic mówiony na 60 minut: przy każdym slajdzie myśl główna i 2–5 zdań. Pełniejsze notatki są w polu notatek każdego slajdu.

### Blok A. Hook (0–12 min)

**1. Tytuł.** „Kto dziś zrobił coś, przy czym AI mogło pomóc, a nie pomogło? Nie odpowiadajcie. Zapamiętajcie to zadanie, wrócimy do niego.”

**2. Romantyk na strychu.** Wiles, siedem lat w tajemnicy, kartka i ołówek. Tak wyobrażamy sobie wielką pracę umysłową — i trochę też naszą ekspercką: „to wiem tylko ja”.

**3. Fabryka prawdy.** Projekt Tao: 22 mln implikacji, dwa miesiące na rozstrzygnięcie, pięć na weryfikację w Lean. Około stu problemów Erdősa przesuniętych do „rozwiązane”, głównie przez odnalezienie istniejącej wiedzy. Puenta: „wiedza, która gdzieś jest”, ma ogromną wartość, gdy ktoś ją znajdzie.

**4. Riemann.** Listopad 2026: najsłynniejszy otwarty problem matematyki od 1859 roku, dowód zrobiony przez matematyka z Claude. Formalny dowód w Lean, sprawdzony w ciągu doby. Nikt tych 17 mln linii nie przeczytał, a jednak wiemy, że są poprawne. Nikt jeszcze nie wie, dlaczego. Zostawić pytanie: kto go rozumie?

**5. Formuła.** Tao w 2024: AI jak przeciętny doktorant. W 2026: oszczędza więcej czasu, niż marnuje. Ale tylko w zestawie: ekspert, weryfikacja, baza wiedzy, AI.

**6. Wasza formuła.** Eksperci: jesteście. Weryfikacja: testy, review, DoD. Wiedza: Confluence, SharePoint, Teams. AI: Copilot Chat, który ma każdy. Brakuje nawyku łączenia.

### Blok B. Dane (12–20 min)

**7. Granica.** BCG, 758 konsultantów: w zasięgu AI więcej, szybciej, lepiej; tuż za granicą gorzej niż bez AI. Granicę poznaje się na własnych zadaniach.

**8. Członek zespołu.** P&G: osoba z AI dorównała zespołowi bez AI; mniej silosów między R&D a biznesem.

**9. Odczucie to nie pomiar.** METR: doświadczeni programiści wolniejsi o 19%, a przekonani, że szybsi o 20%. Mierz, zamiast wierzyć.

**10. Sześć przekonań.** Krótko, slajd do zrobienia zrzutu ekranu.

### Blok C. Teza (20–28 min)

**11. Czasowniki.** Od danych do decyzji: przetworzyć, przeanalizować, przetłumaczyć formę w formę, wykonać procedurę, zsyntetyzować, przygotować decyzję. Decyduje człowiek.

**12. Odwrócone pytanie.** Pauza. „Odwróćmy ciężar dowodu: dlaczego nie użyłem AI w ostatnim zadaniu?” Wrócić do porannego zadania ze slajdu 1.

**13. Audyt, 2 minuty.** Każdy wpisuje w czacie spotkania jedno zadanie i powód. Prowadzący czyta 3–4 odpowiedzi i odpowiada z tabeli. Pełna karta jest w toolboxie.

### Blok D. Copilot Chat (28–50 min)

**14. Separator.** „Narzędzie, które ma każdy i o którym każdy mówi, że jest słabe.”

**15. Opakowanie i zawartość.** Skille, projekty, agenci, MCP to wygodne opakowania na instrukcję, kontekst i powtarzalność. W Copilot Chat da się to zrobić ręcznie: #hashtagi w pamięci, Notebooks, zapisane prompty, łańcuch kroków z checklistą.

**16. Drabina.** Sześć szczebli; większość ocenia Copilota z pierwszego.

**17. Anatomia promptu (demo).** Jedno zdanie kontra cel, kontekst, źródła, oczekiwania. Pokazać różnicę.

**18. #hashtag (demo).** Zapisujemy definicję w pamięci, w nowej rozmowie wywołujemy jednym słowem. Odpowiednik skilla. Kopia definicji w pliku lub Notebooku.

**19. Łańcuch (demo).** Wklejona transkrypcja → ustalenia → zadania → mail → pytania na kolejne spotkanie. Człowiek sprawdza na każdym kroku.

**20. Mój warsztat.** Galeria bez szczegółów: jadłospis, ChoirBookAI, organista, korepetycje, Lean, Data Science. „Szczegóły po szkoleniu.”

### Blok E. Zamknięcie (50–60 min)

**21. Twój styl.** Nie kopiujcie mojego. Trzy ruchy: zauważ, zapisz, udoskonalaj.

**22. Toolbox.** Zadania, pytania do dyskusji, wspólne miejsce na pomysły. Kaskada, jeśli uznacie, że ma sens.

**23. Powrót na strych.** Romantyk nie zniknął: wybiera problem, ocenia, podpisuje. „Jutro, przy pierwszym zadaniu: dlaczego nie AI?”

## Demo Copilot Chat: drabina przykładów

Wszystkie dema działają w Copilot Chat bez dodatkowej licencji; każdy szczebel zastępuje którąś z „brakujących” funkcji prostym nawykiem. Ćwiczenia do samodzielnej praktyki są w toolboxie.

| Szczebel | Na czym polega | Co zastępuje | Demo na szkoleniu |
| --- | --- | --- | --- |
| 1. Pytanie | Jedno zdanie, jedna odpowiedź | – | Podsumowanie wklejonego wątku |
| 2. Dobry prompt | Cel, kontekst, źródła, oczekiwania | Lepszy model | Przygotowanie do 1:1 (slajd 17) |
| 3. Rozmowa wieloetapowa | Pytania od AI, szkic, krytyka, poprawka | Rozumowanie agenta | Łańcuch od transkrypcji do decyzji (slajd 19) |
| 4. Wielokrotny użytek | Zapisane prompty, pamięć, #hashtagi | Skille osobiste | #review-testów (slajd 18) |
| 5. Własny system | Procedury w plikach, Notebook z materiałami | Projekty, skille, RAG | Wspomnieć; szczegóły w appendixie |
| 6. System zespołu | Biblioteka promptów i procedur w kanale chaptera | Agenci zespołowi | Zapowiedź toolboxu |

### Prompt do demo: 1:1 (szczebel 2)

```markdown
Cel: chcę przygotować się do rozmowy 1:1 z osobą z mojego chaptera.
Kontekst: jestem Chapter Leaderem testerów; osoba pracuje u nas 8 miesięcy, kwartał temu zmieniła zespół produktowy.
Źródła: [wklejone notatki z poprzedniego 1:1 i najważniejsze wątki].
Oczekiwania: 5 tematów, przy każdym pytanie otwarte; osobno sygnały do obserwacji. Maks. pół strony.
```

### Definicja #hashtagu (szczebel 4)

```markdown
Zapamiętaj: gdy napiszę #review-testów, sprawdź dołączoną user story i przypadki testowe:
1) pokrycie kryteriów akceptacji w tabeli (kryterium → przypadki),
2) brakujące ścieżki negatywne i graniczne,
3) czytelność kroków.
Wynik: tabela uwag (ID, problem, propozycja, priorytet) + 3 zdania podsumowania.
Na końcu checklista: czy każda uwaga ma propozycję? czy nic nie wykracza poza story?
```

Wywołanie w nowej rozmowie: `#review-testów` + wklejona story i przypadki. Kopię definicji trzymać w pliku lub Notebooku.

### Łańcuch (szczebel 3)

1. &#91;Wklejona transkrypcja\] → „Wypisz decyzje, otwarte kwestie i ryzyka; przy każdym cytat i osoba.”
2. → „Zamień otwarte kwestie na tabelę zadań: tytuł, właściciel, termin, kryterium zakończenia.”
3. → „Napisz mail do osób spoza spotkania: 5 zdań, bez żargonu.”
4. → „Jakie 3 pytania zadać na następnym spotkaniu, żeby zamknąć ryzyka?”
5. Człowiek sprawdza, poprawia, podpisuje.

### Zasady demo

- Przykłady zwalidowane z działem odpowiedzialnym; dane zanonimizowane; zrzuty ekranu jako plan B na wypadek problemów z połączeniem.
- Pokazać co najmniej jeden błąd Copilota wyłapany przez checklistę: buduje zaufanie bardziej niż perfekcyjne demo.
- Zmierzyć łańcuch na własnym przykładzie i wpisać realny czas na slajd 19.

## Obiekcje i odpowiedzi

Sześć wymówek z audytu tygodnia pojawi się niemal na pewno; każda ma krótką odpowiedź i jeden konkretny ruch.

| Wymówka | Odpowiedź | Ruch na jutro |
| --- | --- | --- |
| „Nie pomyślałem” | To nie brak umiejętności, tylko brak nawyku. Nawyk buduje się wyzwalaczem, nie motywacją. | Pytanie „dlaczego nie AI?” przy otwieraniu każdego zadania przez 30 dni |
| „Szybciej zrobię sam” | Czasem prawda (METR). Ale pierwsze użycie zawsze jest wolne; liczy się dziesiąte. | Zmierzyć jedno powtarzalne zadanie trzy razy |
| „Nie ufam wynikom” | Słusznie. Tao też nie ufa: dlatego ma Lean. Zaufanie daje weryfikacja, nie model. | Dopisać checklistę weryfikacji do promptu |
| „Nie wolno mi tam wkleić tych danych” | To dobry powód, nie wymówka. Zbieramy je jako listę barier dla organizacji. | Zgłosić przypadek do listy barier chaptera |
| „Copilot jest za słaby” | Oceniany zwykle z pierwszego szczebla drabiny. Instrukcja, kontekst i powtarzalność robią większość roboty. | Jeden plik procedury dla najczęstszego zadania |
| „To moja praca, AI mnie zastąpi” | Dane pokazują głównie wzmacnianie: ponad połowa rozmów z Claude to uczenie się, iteracja i feedback, nie oddawanie zadań. Najlepsi użytkownicy nie oddają myślenia. | Wybrać zadanie, które najmniej lubisz, i zacząć od niego |

### Pytania trudniejsze, które mogą paść z sali

- **„Skoro 95% pilotaży nie działa, po co to robimy?”** Badanie dotyczyło projektów wdrożeniowych z celem przychodowym, nie codziennej pracy jednostki. Wskazuje też, co działa: liderów liniowych i uczenie się narzędzia w pracy.
- **„Czy używanie AI to nie oszukiwanie?”** Zasada chaptera: mówimy, gdzie pomogło AI, a za wynik odpowiada autor. Jak w matematyce: wynik jest ważny, bo przeszedł weryfikację, a nie dlatego, że ktoś go wymyślił bez pomocy.
- **„A co z oduczaniem się umiejętności?”** Realne ryzyko. Najlepsi użytkownicy według Microsoft WTI 2026 świadomie chronią własne myślenie; lider pilnuje, żeby juniorzy najpierw rozumieli, potem przyspieszali.

## Pytania otwarte do dyskusji

Pytania wyrastają z historii Riemanna i z całego szkolenia; trafiają do toolboxu i na slajd 25 w appendixie.

- Czy wynik sprawdzony, ale niezrozumiany, jest wiedzą? Gdzie w naszej pracy akceptujemy wyniki, których nie rozumiemy?
- Kto odpowiada za wynik zrobiony z AI: autor, recenzent, czy ten, kto zaprojektował weryfikację?
- Co jest naszym Lean? Które z naszych testów i przeglądów naprawdę coś sprawdzają?
- Gdzie produkujemy „slop”: dokumenty, których nikt nie czyta, bo są za długie lub zbyt ogólne?
- Kim jest ekspert, gdy AI pisze dowód? Ktoś, kto wybiera problem, ocenia wynik i zadaje właściwe pytanie?
- Jak nie oduczyć się myślenia? Co juniorzy muszą umieć sami, zanim przyspieszą z AI?

## Źródła i fakty do weryfikacji

Każda liczba na slajdach ma źródło poniżej; pozycje oznaczone „sprawdzić” trzeba potwierdzić w oryginale przed szkoleniem.

| Fakt na slajdzie | Źródło | Status |
| --- | --- | --- |
| ETP: 4694 prawa, 22 028 942 implikacji, rozstrzygnięte w ok. 2 mies., w pełni w Lean po kolejnych 5 | [Tao, blog / preprint ETP](https://tagteam.harvard.edu/hub_feeds/3899/feed_items/17107118), [arXiv 2512.07087](https://arxiv.org/abs/2512.07087) | potwierdzone |
| Ok. 100 problemów Erdősa przesuniętych do „rozwiązane” od października 2025, głównie przez wyszukiwanie literatury | [Scientific American, 12.02.2026](https://people.math.harvard.edu/~williams/scientificamerican2.pdf) | potwierdzone |
| Agent DeepMind: 9 z 353 otwartych problemów Erdősa, kilkaset USD na problem | [arXiv 2605.22763](https://arxiv.org/abs/2605.22763) | potwierdzone |
| Tao 2026: AI „oszczędza więcej czasu, niż marnuje”; literatura, kod, wykresy; Lean „trzyma AI w ryzach” | [OpenAI Academy, 6.03.2026](https://academy.openai.com/public/blogs/terence-tao-ai-is-ready-for-primetime-in-math-and-theoretical-physics-2026-03-06/) | potwierdzone (źródło dostawcy, warto dodać nagranie IPAM) |
| Tao 2024: o1 jak „przeciętny, ale nie całkiem niekompetentny doktorant” | Mastodon Tao, wrzesień 2024 (cytowany szeroko) | sprawdzić oryginał |
| BCG/Harvard: 758 konsultantów; w granicy +12,2% zadań, ok. 25% szybciej, ok. 40% wyższa jakość; poza granicą gorsza poprawność | [Organization Science 2026](https://pubsonline.informs.org/doi/pdf/10.1287/orsc.2025.21838?download=true), [working paper](https://mitsloan.mit.edu/sites/default/files/2023-10/SSRN-id4573321.pdf) | 12,2% potwierdzone; 25% / 40% / spadek poza granicą sprawdzić w tabeli wyników |
| P&G: osoba z AI = zespół bez AI; mniej silosów; więcej pomysłów w top 10% | [NBER w33641](https://www.nber.org/papers/w33641), [HBS Working Knowledge](https://www.library.hbs.edu/working-knowledge/when-ai-joins-the-team-better-ideas-surface) | potwierdzone |
| METR: 16 devów, 246 zadań; oczekiwali +24%, byli wolniejsi o 19%, po fakcie wierzyli w +20% | [METR, 10.07.2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) | potwierdzone; dodać zastrzeżenie: narzędzia z początku 2025 |
| MIT NANDA: ok. 95% pilotaży bez efektu w P\&L; sukces częstszy, gdy adopcję prowadzą menedżerowie liniowi | [Fortune, 18.08.2025](https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/), [Computing](https://www.computing.co.uk/news/2025/ai/mit-report-95pc-corporate-generative-ai-pilots-fail) | potwierdzone; metodologia była krytykowana, mówić o „pilotażach z celem P&L” |
| Microsoft WTI 2026: Frontier Professionals = 16% użytkowników AI, wyżej oceniają krytyczne myślenie i kontrolę jakości | [Work Trend Index 2026](https://microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization) | potwierdzone |
| Anthropic Economic Index: wzmacnianie (augmentation) to nieco ponad połowa rozmów na Claude.ai | [Anthropic, styczeń 2026](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report) | potwierdzone |
| Copilot: Notebooks dla użytkowników Copilot Chat (czerwiec 2026), agenci Word/Excel/PowerPoint w Copilot Chat, Prompt Gallery i Team prompts, instrukcje własne, pamięć | [What's new, czerwiec 2026](https://techcommunity.microsoft.com/blog/microsoft365copilotblog/whats-new-in-microsoft-365-copilot--june-2026/4529572), [styczeń 2026](https://techcommunity.microsoft.com/blog/microsoft365copilotblog/what's-new-in-microsoft-365-copilot--january-2026/4488916), [Prompt Gallery](https://support.microsoft.com/topic/2fa7a228-8645-4dc4-beec-d75d6d0bc752), [instrukcje i pamięć](https://support.microsoft.com/en-us/microsoft-365-copilot/personalize-what-microsoft-365-copilot-remembers) | potwierdzone u Microsoftu; sprawdzić dostępność w naszym tenancie i licencji |

**Hipoteza Riemanna (slajd 4):** ogłoszenie 20.11.2026, dowód z Claude, ok. 17 mln linii Lean i 4-stronicowa notatka, weryfikacja w ciągu doby („250 000 stron” z notatki autora okazało się żartem; pełna weryfikacja źródeł w dokumencie „Źródła szkolenia”). Źródła: [Al Jazeera, 21.11.2026](https://www.aljazeera.com/news/2026/11/21/riemann-hypothesis-has-the-worlds-most-famous-maths-problem-been-cracked), [IEEE Spectrum](https://spectrum.ieee.org/riemann-ai-proof), [TechSpot](https://www.techspot.com/news/114663-math-biggest-open-problem-may-have-fallen-ai.html), [The Batch, 4.12.2026](https://www.deeplearning.ai/the-batch/mathematical-hurdle-falls-to-claude/). Status: zweryfikowany formalnie; ludzkie zrozumienie i nagroda Clay otwarte. Liczbę 17 mln linii potwierdzić w drugim źródle.

### Do doczytania (opcjonalnie)

- [Quanta: How Terry Tao became an evangelist for AI in math (06.2026)](https://www.quantamagazine.org/how-terry-tao-became-an-evangelist-for-ai-in-math-20260608/)
- [Quanta: Why the legendary Erdős problems are falling to AI (08.2026)](https://quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803)
- [Simons Foundation: Tao na ICM 2026, „Mathematics in the Age of AI”](https://www.simonsfoundation.org/news/watch-fields-medalist-terence-tao-on-artificial-intelligence-and-why-we-do-math/)

## Backlog iteracji

Następne iteracje w kolejności, w jakiej najbardziej zmienią jakość szkolenia.

- [ ] Walidacja przykładów demo z działem odpowiedzialnym
- [ ] Test #hashtagów w pamięci Copilot Chat; w razie problemów wariant z Notebookiem
- [ ] Próba demo na żywo w Copilot Chat + zrzuty ekranu jako plan B
- [ ] Zmierzyć łańcuch od transkrypcji do decyzji i wpisać czas na slajd 19
- [ ] Jedno zdanie o początku każdego z moich systemów do notatek slajdu 20
- [ ] Wybrać wariant hasła tezy
- [ ] Zweryfikować liczby oznaczone „sprawdzić”
- [ ] Ustalić miejsce toolboxu i kanał na wspólne prompty; wpisać linki na slajd 22
- [ ] Dopasować prezentację do firmowego szablonu, jeśli jest
- [ ] Próba generalna online z pomiarem czasu bloków
