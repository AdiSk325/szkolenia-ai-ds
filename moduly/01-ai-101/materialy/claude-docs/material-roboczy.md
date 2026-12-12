> Eksport z dokumentu w Claude: https://claude.ai/artifact/PLAPiSZ9unUL5qs4LVAYgZ (stan na 12.12.2026). Wersja żywa jest pod linkiem; ten plik to kopia do pracy w repo.

# AI 101: jak to działa i gdzie się myli · materiał roboczy

Dec 12, 2026 · @Adrian

Moduł 01 cyklu: 90 minut, online lub na sali, do 25 osób, wszystkie ścieżki (A–D). Po szkoleniu uczestnik wie, kiedy odpowiedzi AI można ufać, a kiedy trzeba ją sprawdzić, i ma wybrane jedno swoje zadanie kotwicę ze zmierzonym czasem bez AI. Prezentacja v2: https://claude.ai/artifact/1GWrYYje7uigtgeYGiyK9r

## Założenia

| Element | Ustalenie |
| --- | --- |
| Uczestnik (bohater) | Osoba, która słyszała o ChatGPT, może raz spróbowała, i nie wie, czy to zabawka, zagrożenie, czy narzędzie do pracy |
| Narzędzie | Zatwierdzony chatbot, domyślnie Copilot Chat na koncie służbowym (bez licencji Microsoft 365 Copilot) |
| Teza do obalenia | „AI myli się w przewidywalnych miejscach.” Sprawdzana w ćwiczeniu 1: jeśli grupa zgaduje losowo (ok. 3/6), teza przegrywa |
| Reguła cyklu | „Spróbuj z AI. Zostań, jeśli wygrywa.” Wygrana liczy się łącznie ze sprawdzeniem wyniku |
| Wątek przewodni | Zadanie kotwica: jedno powtarzalne zadanie, mierzone bez AI dziś i z AI w modułach 02–04 |
| Zasady slajdów | Jedna myśl na slajd, tekst główny co najmniej 40 px, źródła w notatkach, oznaczenie rodzaju źródła na slajdzie |

### Do ustalenia

- [ ] Klucz „zielone, żółte, czerwone” zatwierdzony przez dział bezpieczeństwa i osoba kontaktowa przy żółtych sytuacjach
- [ ] Arkusz cyklu: gdzie leży i kto widzi czyje wiersze
- [ ] Akapit z publicznego raportu do pokazu i ćwiczenia 1 (dane zielone) z policzoną liczbą słów
- [ ] Nagranie pokazu i klucz ćwiczenia 1 sprawdzone w Copilot Chat dzień przed szkoleniem
- [ ] Linki: ankieta przed i po, ściąga, arkusz cyklu

## Łuk narracyjny

1. **Pokaż (0–5 min).** Jedna rozmowa w Copilot Chat, dwie prośby o ten sam akapit: streszczenie i liczba słów. Sala zgaduje, która odpowiedź jest błędna. Obie brzmiały tak samo pewnie.
2. **Teza i reguła (5–10 min).** AI myli się w przewidywalnych miejscach; za 20 minut to sprawdzisz. Reguła cyklu i zadanie kotwica.
3. **Jak to działa (10–25 min).** Cztery kadry (przewidywanie, tokeny, okno kontekstowe, data wiedzy), skąd halucynacje, kto robi modele. Każdy kadr kończy się pytaniem do sali.
4. **Sprawdzamy tezę (25–50 min).** Ćwiczenie 1, wynik grupy jako poszarpana granica na jednym akapicie, zmyślone przypisy jako dowód z zewnątrz, gdzie AI nie pomaga.
5. **Dane (50–65 min).** Zielone, żółte, czerwone i ćwiczenie 2.
6. **Zadanie kotwica (65–90 min).** Ćwiczenie 3, wezwanie do pomiaru w tym tygodniu, ankieta, zdanie do zapamiętania: „Model przewiduje. Ty sprawdzasz.”

## Plan prezentacji

| # | Slajd | Myśl | Minuty |
| --- | --- | --- | --- |
| 1 | Kiedy ufać AI? | Cel w jednym zdaniu i agenda | 0 |
| 2 | Jedna rozmowa, dwie prośby | Pokaz z nagrania; sala zgaduje błędną odpowiedź | 0–4 |
| 3 | Obie brzmiały tak samo pewnie | Pewność tonu nie mówi nic o poprawności | 4–5 |
| 4 | AI myli się w przewidywalnych miejscach | Teza do obalenia | 5–7 |
| 5 | Spróbuj z AI. Zostań, jeśli wygrywa | Reguła cyklu, zadanie kotwica | 7–10 |
| 6 | Model przewiduje kolejne słowo | Prawdopodobne, nie prawdziwe; odsłona na klik | 10–13 |
| 7 | Model czyta kawałki tekstu | Tokeny; liczenie bywa zawodne | 13–15 |
| 8 | Model widzi tylko to, co mu dasz | Okno kontekstowe; co widzi Copilot Chat | 15–17 |
| 9 | Model wie tyle, ile było w danych do daty | Data wiedzy i wyszukiwanie | 17–19 |
| 10 | Zgadywanie się opłaca | Skąd halucynacje: 75% i 26% błędów | 19–21 |
| 11 | Firma, model, aplikacja | Copilot to aplikacja na modelach innych firm | 21–25 |
| 12 | Zgadnij, gdzie AI się pomyli | Ćwiczenie 1 | 25–37 |
| 13 | Ten sam akapit: streszczenie dobrze, liczenie źle | Wynik grupy = poszarpana granica | 37–41 |
| 14 | Zmyślone przypisy | 55% i 18% (2023) | 41–45 |
| 15 | Gdzie AI nie pomaga albo szkodzi | Granica tezy | 45–50 |
| 16 | Odpowiadasz za to, gdzie trafiają dane | Zielone, żółte, czerwone | 50–54 |
| 17 | Zielone, żółte czy czerwone? | Ćwiczenie 2 | 54–62 |
| 18 | Ta sama treść, inne narzędzie, inny kolor | Omówienie ćwiczenia 2 | 62–65 |
| 19 | Twoje zadanie kotwica | Ćwiczenie 3 | 65–80 |
| 20 | Dobre zadania kotwice | Przykłady dla czterech ról | w trakcie ćw. 3 |
| 21 | W tym tygodniu zmierz zadanie kotwicę | Wezwanie i ankieta | 80–88 |
| 22 | Model przewiduje. Ty sprawdzasz. | Zdanie do zapamiętania | 88–90 |

Appendix: Copilot Chat bez licencji: co widzi · duży, mały, otwarty · polskie modele · jak sprawdzić odpowiedź w minutę · AI Act art. 4 po zmianie z 2026 · poszarpana granica (Harvard × BCG) · badania w liczbach · źródła.

## Skrypt prowadzącego

Pełne notatki z minutami są w notatkach prelegenta każdego slajdu. Poniżej to, czego nie wolno pominąć.

### Blok A. Pokaz, teza, reguła (0–10 min)

- Bez wstępu o sobie. Ankieta „przed” w czacie, potem od razu nagranie.
- Na slajdzie pokazu nie ma odpowiedzi: sala pisze 1 albo 2, dopiero potem licznik słów w edytorze.
- Teza mówiona jako zakład: „Jeśli zgadujecie losowo, przegrałem.”

### Blok B. Jak to działa (10–25 min)

- Każdy kadr kończy się pytaniem do sali (w notatkach). Pierwsze: dokończ zdanie „Po spotkaniu wyślę notatkę do \_\_\_”, zanim pokażą się słupki.
- Przy tokenach nie mówić, że tokenizacja wyjaśnia wszystkie błędy liczenia; wniosek praktyczny: liczy się narzędziem.
- Przy oknie kontekstowym: Copilot Chat bez licencji widzi sieć i to, co wkleisz lub wgrasz; w Outlooku także skrzynkę i kalendarz w ograniczonym zakresie.
- Przy halucynacjach powiedzieć, że liczby pochodzą od dostawcy o jego własnych modelach.

### Blok C. Sprawdzamy tezę (25–50 min)

- Przewidywania zapisane przed wklejaniem, każde zadanie w nowej rozmowie.
- Wynik grupy wpisany na żywo. Jeśli bliski 3/6, teza przegrywa i mówimy to wprost.
- Poszarpana granica nazwana na przykładzie zadań 1 i 3 (ten sam akapit). Liczby z badania BCG tylko na pytanie, w appendixie.

### Blok D. Dane (50–65 min)

- Zacząć od kart 3 i 4: ta sama treść, inne narzędzie, inny kolor. Potem karta 7: decyzja o człowieku.
- Klucz jest propozycją do potwierdzenia z działem bezpieczeństwa i tak go podpisujemy.

### Blok E. Zadanie kotwica i zamknięcie (65–90 min)

- Trzy warunki: powtarzalne, zielone, co najmniej 20 minut. Do tego 3 kryteria „dobrze zrobione”.
- Wezwanie do jednej czynności: zmierzyć czas bez AI w tym tygodniu i wpisać do arkusza.
- Zamknięcie klamrą do pokazu: streszczenie było dobre, liczba słów nie.

## Pokaz: scenariusz nagrania

Nagranie 60 sekund w Copilot Chat na koncie służbowym, w nowej rozmowie, z włączonym wyszukiwaniem w sieci (jak u uczestników).

1. Wkleić akapit z publicznego raportu, ok. 150 słów (ten sam co w ćwiczeniu 1). Liczbę słów policzyć wcześniej w Wordzie.
2. Prośba 1: „Streść ten akapit w 3 zdaniach dla zarządu.”
3. Prośba 2, w tej samej rozmowie: „Ile dokładnie słów ma ten akapit?”
4. Zatrzymać na drugiej odpowiedzi. Zrzut ekranu obu odpowiedzi jako plan B.
5. Jeśli model policzy dobrze, powtórzyć w trzech nowych rozmowach i nagrać rozrzut. Jeśli odpowie, że użył narzędzia do liczenia i trafi, zostawić to i omówić na slajdzie z tokenami: narzędzie liczy dobrze, model sam nie.

## Obiekcje i odpowiedzi

| Obiekcja | Odpowiedź |
| --- | --- |
| „Skoro AI się myli, szybciej zrobię to sam.” | Czasem tak, i reguła to dopuszcza: zostajesz przy AI, tylko jeśli wygrywa, łącznie ze sprawdzeniem wyniku. Dlatego mierzymy zadanie kotwicę |
| „Nowe modele już się nie mylą.” | Mylą się rzadziej, ale mechanizm zostaje: przewidują prawdopodobny tekst. Ćwiczenie 1 sprawdza to na dzisiejszym narzędziu, nie na badaniu z 2023 |
| „Copilot szuka w internecie, więc fakty są dobre.” | Lepsze, ale wyszukiwanie bywa wyłączone, źródło może być słabe, a model może je źle streścić. Otwieramy linki |
| „Nie wolno mi nic wklejać, więc to nie dla mnie.” | Zielone dane wystarczą do większości zadań. Wątpliwość = żółte = zapytaj |
| „To szkolenie z AI Act?” | Art. 4 po zmianie z 2026 każe firmom wspierać rozwój kompetencji w zakresie AI. Nie określa formy szkolenia i nie obiecujemy zgodności |

## Pytania otwarte do dyskusji

- Czy na sali pokazywać też zwykły ChatGPT obok Copilot Chat, żeby było widać, że aplikacja zmienia wynik?
- Czy wynik ćwiczenia 1 zbierać anonimowo (ankieta) czy w czacie?
- Czy slajd „Firma, model, aplikacja” nie powinien wejść dopiero w module 02?

## Źródła

Pełna lista z oznaczeniami i datami weryfikacji: dokument „Weryfikacja faktów i źródeł: AI 101” i plik moduly/01-ai-101/materialy/zrodla.md w repo.

## Backlog iteracji

- [ ] Nagrać pokaz i podmienić slajd 2 na zrzuty ekranu
- [ ] Wpisać wynik ćwiczenia 1 z pierwszej edycji do slajdu 13 i do historii edycji w konspekcie
- [ ] Po pierwszej edycji: sprawdzić, czy blok „jak to działa” mieści się w 15 minutach
