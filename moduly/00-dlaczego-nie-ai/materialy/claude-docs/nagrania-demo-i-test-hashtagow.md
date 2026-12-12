> Eksport z dokumentu w Claude: https://claude.ai/artifact/7beVgGG3fpYdVVyTjePhk4 (stan na 12.12.2026). Wersja żywa jest pod linkiem; ten plik to kopia do pracy w repo.

# Nagrania demo Copilot Chat i test #hashtagów

Dec 12, 2026 · @Adrian

Zestaw do nagrania czterech klipów (30–90 s) do slajdów drabiny, zrobienia zrzutów ekranu i przeprowadzenia testu #hashtagów na 10 próbach. Całość zajmie około 60–75 minut. Wszystkie dane w promptach są fikcyjne, więc można je pokazać na szkoleniu bez anonimizacji.

## Co z tego powstanie

| Plik | Slajd w v2 | Długość |
| --- | --- | --- |
| klip-1-poniedzialek.mp4 + zrzut-1-tabela.png | poniedziałek (minuta 0–3) | 60–90 s |
| klip-2-prompt.mp4 + zrzut-2a-krotki.png, zrzut-2b-pelny.png | Szczebel 2 · prompt | 60–90 s |
| klip-3-lancuch.mp4 + zrzut-3-mail.png | Szczebel 3 · łańcuch | 60–90 s |
| klip-4-hashtag.mp4 + zrzut-4-hashtag.png | Szczebel 4 · #hashtag | 45–60 s |
| Wynik testu: X/10 + jedno zdanie do notatek | hashtag (notatki) | — |
| Zmierzony czas „przed / po” | łańcuch (pole \[przed / po\]) | — |

## Przygotowanie (10 min)

- Zaloguj się do Copilot Chat kontem służbowym, tym samym, które będą mieli uczestnicy (bez licencji M365 Copilot), żeby nagranie pokazywało dokładnie ich widok.
- Okno przeglądarki na pełny ekran 1920×1080, powiększenie strony 125–150%. Na udostępnionym ekranie w Teams slajd bywa wielkości pół laptopa, więc tekst musi być duży.
- Wyłącz powiadomienia (Teams, Outlook, system). Zamknij zakładki z danymi firmowymi.
- Nagrywanie: na Windows Narzędzie Wycinanie (Win+Shift+R, tryb wideo) albo Clipchamp; na Macu Cmd+Shift+5. Nagrywaj wybrany obszar okna, nie cały pulpit.
- Czekanie na odpowiedź przyspiesz w edycji (Clipchamp: 2–4×) albo wytnij. Klip ma pokazać wpisanie promptu i gotowy wynik.
- Przed każdym klipem otwórz nową rozmowę.

## Klip 1 · Poniedziałek, 9:40 (slajd otwierający)

Bez komentarza, bez wstępu. Wklejasz notatkę, wpisujesz prośbę, widać tabelę.

Notatka do wklejenia:

```
weekly zespołu płatności, pon
PO chce przesunąć release??
Marek: testy regresji, ile? min 3 dni
ryzyko: płatności kartą, nowa bramka
ktoś pisze do klienta że może być poślizg
Ania - środowisko testowe padło w pt, czy wróciło?
decyzja w czw.
```

Prompt:

```
Zamień tę notatkę na tabelę: decyzja lub zadanie, kto, kiedy. Pod tabelą wypisz 3 pytania otwarte do PO. Jeśli czegoś brakuje (osoba, termin), wpisz [do ustalenia].
```

Zrzut: gotowa tabela z pytaniami pod spodem (zrzut-1-tabela.png).

## Klip 2 · Szczebel 2: ta sama prośba, dwa wyniki

Dwie rozmowy w dwóch kartach albo jedna po drugiej. Najpierw krótki prompt, potem pełny. Na nagraniu warto zatrzymać się 2 sekundy na każdym wyniku.

Prompt A (krótki):

```
Przygotuj mnie do rozmowy 1:1.
```

Prompt B (cel, kontekst, źródła, oczekiwania):

```
Cel: chcę przygotować się do rozmowy 1:1 z osobą z mojego chaptera.
Kontekst: jestem liderem testerów; osoba jest u nas 8 miesięcy, kwartał temu zmieniła zespół z mobile na płatności.
Źródła: notatki z poprzedniego 1:1 (poniżej).
Oczekiwania: 5 tematów, każdy z jednym pytaniem otwartym; osobno 3 sygnały, na które mam uważać; maksymalnie pół strony.

Notatki z poprzedniego 1:1:
- chce więcej automatyzacji, uczy się Playwright
- czuje, że w nowym zespole nikt nie przegląda jej przypadków testowych
- zmęczenie releasami w piątki
- pytała o ścieżkę na seniora
```

Opcjonalnie, jako zapowiedź szczebla 3, dopisz na końcu B: „Zanim odpowiesz, zadaj mi 3 pytania.”

Zrzuty: wynik A (zrzut-2a-krotki.png) i wynik B (zrzut-2b-pelny.png). Te dwa obrazy zastępują placeholder „\[Wstawić zrzut ekranu wyniku po próbie\]” w notatkach slajdu.

## Klip 3 · Szczebel 3: od notatki do decyzji w pięciu krokach

Jedna rozmowa, pięć promptów po kolei. Na nagraniu pokaż krok 1 i 2 w całości, kroki 3–4 przyspieszone, krok 5 jako napis lub Twój głos: „teraz ja sprawdzam i podpisuję”. Najpierw zrób to raz bez nagrywania i zmierz czas (patrz niżej).

Transkrypcja do wklejenia:

```
Spotkanie: planowanie testów release 4.2, 25 min
PO (Kasia): klient chce płatności BLIK do końca miesiąca, bez tego nie podpisze aneksu.
Marek (QA): regresja płatności to 3 dni, automaty pokrywają ok. 60%, reszta ręcznie.
Ania (QA): środowisko testowe niestabilne od piątku, devops obiecał fix na środę.
Tomek (dev): BLIK gotowy w 80%, brakuje obsługi zwrotów.
Kasia: może puścimy bez zwrotów i dorobimy w 4.3?
Marek: wtedy trzeba to jasno opisać w release notes i uprzedzić support.
Ustalono: decyzja o zakresie w czwartek, Kasia pyta klienta o zwroty.
```

Prompty:

1. `Wypisz z tej transkrypcji ustalenia, ryzyka i to, kto co powiedział. Krótko.`
2. `Zrób tabelę zadań: kto, co, do kiedy. Gdzie brakuje terminu, wpisz [do ustalenia].`
3. `Napisz mail w 5 zdaniach do osób, których nie było na spotkaniu.`
4. `Jakie 3 pytania zamkną największe ryzyka przed czwartkiem?`
5. (Ty) Sprawdzasz tabelę i mail, poprawiasz jedną rzecz na ekranie, kopiujesz.

Pomiar czasu do slajdu: zmierz, ile zajmuje Ci ręczne zrobienie notatki, tabeli i maila z tej transkrypcji (albo z prawdziwego spotkania), i ile z Copilotem razem ze sprawdzeniem. Wpisz obie liczby w pole „\[przed / po\]”.

Zrzut: gotowy mail z kroku 3 (zrzut-3-mail.png).

## Klip 4 · Szczebel 4: #hashtag

Nagraj dopiero po teście (niżej), bo test powie, czy w ogóle pokazywać pamięć, czy instrukcje własne.

1. Rozmowa A: wklejasz definicję (tekst w sekcji testu), Copilot potwierdza zapamiętanie.
2. Pokaż na sekundę ekran Ustawienia → Personalizacja → Pamięć z zapisaną definicją.
3. Rozmowa B (nowa): wpisujesz `#review-testów` i wklejasz story z przypadkami. Widać tabelę uwag, 3 zdania i checklistę.

Zrzut: wynik w nowej rozmowie (zrzut-4-hashtag.png).

## Test #hashtagów: 10 prób

Cel: sprawdzić, czy pamięć Copilot Chat niezawodnie przywołuje definicję w nowej rozmowie. Wynik trafia do notatek slajdu.

### Krok 0: sprawdź pamięć

W Copilot Chat otwórz Ustawienia → Personalizacja i sprawdź, czy pamięć jest włączona. Jeśli tej opcji nie ma, administrator mógł ją wyłączyć w organizacji. Wtedy od razu zapisz to jako wynik („pamięć niedostępna w naszej organizacji”) i przetestuj wariant z instrukcjami własnymi (niżej). Źródło: [Manage Copilot Memory in Microsoft 365 Copilot](https://support.microsoft.com/en-US/Microsoft-365-Copilot/manage-copilot-memory-in-microsoft-365-copilot).

### Krok 1: zapisz definicję (raz)

```
Zapamiętaj: gdy napiszę #review-testów, sprawdź dołączoną story i przypadki testowe pod kątem: pokrycia kryteriów akceptacji, brakujących ścieżek negatywnych i czytelności kroków. Wynik: tabela uwag (przypadek, uwaga, waga), pod nią 3 zdania podsumowania, na końcu checklista do poprawy.
```

Potem w Ustawieniach sprawdź, czy wpis pojawił się w pamięci. Jeśli nie, napisz w tej samej rozmowie: „Zapisz to w pamięci”.

### Krok 2: dziesięć prób

Każda próba to nowa rozmowa. Wklej zawsze ten sam tekst:

```
#review-testów

Story: Jako klient chcę zapłacić BLIK-iem, żeby nie podawać danych karty.
Kryteria akceptacji:
1. Po wpisaniu poprawnego 6-cyfrowego kodu płatność jest zatwierdzana.
2. Błędny kod pokazuje komunikat i pozwala spróbować ponownie.
3. Kod wygasa po 2 minutach.

Przypadki testowe:
TC1: wpisz poprawny kod, sprawdź potwierdzenie płatności.
TC2: wpisz kod 12345, sprawdź komunikat.
TC3: zapłać i sprawdź maila.
```

(Celowe dziury: brak testu wygaśnięcia kodu, brak ponownej próby po błędzie, TC3 bez oczekiwanego wyniku. Dobra odpowiedź to wyłapie.)

Rozkład prób, żeby wynik coś znaczył:

- Próby 1–4: zaraz po zapisaniu definicji.
- Próby 5–7: po co najmniej kilku godzinach albo następnego dnia.
- Próby 8–10: w innej przeglądarce lub na innym urządzeniu (ta sama sesja konta).

### Jak oceniać

- **Tak**: odpowiedź ma wszystkie trzy elementy (tabela uwag, 3 zdania, checklista) i dotyczy kryteriów z definicji.
- **Częściowo**: Copilot zrobił review, ale bez formatu z definicji (np. brak tabeli albo checklisty).
- **Nie**: nie rozpoznał hashtagu, zapytał, co znaczy, albo zrobił coś innego.

| Próba | Kiedy / gdzie | Wynik (Tak / Częściowo / Nie) | Uwagi |
| --- | --- | --- | --- |
| 1 | zaraz po zapisaniu |  |  |
| 2 | zaraz po zapisaniu |  |  |
| 3 | zaraz po zapisaniu |  |  |
| 4 | zaraz po zapisaniu |  |  |
| 5 | po kilku godzinach |  |  |
| 6 | po kilku godzinach |  |  |
| 7 | po kilku godzinach |  |  |
| 8 | inna przeglądarka / urządzenie |  |  |
| 9 | inna przeglądarka / urządzenie |  |  |
| 10 | inna przeglądarka / urządzenie |  |  |

### Co zrobić z wynikiem

- **9–10 × Tak**: pamięć działa. Klip 4 jak wyżej, można nawet zrobić to jedno demo na żywo.
- **6–8 × Tak**: pokazuj nagranie, nie na żywo. W notatkach powiedz wprost, że pamięć czasem nie przywołuje definicji, i pokaż wariant zapasowy.
- **5 lub mniej**: nie opieraj szczebla 4 na pamięci. Powtórz 10 prób z tą samą definicją wklejoną w instrukcje własne (Ustawienia → Personalizacja → Instrukcje własne) albo w pliku dołączanym do rozmowy, i nagraj klip 4 w wariancie, który wygrał.

Zdanie do notatek slajdu (do uzupełnienia):

> „Sprawdziłem to przed szkoleniem: na 10 nowych rozmów Copilot przywołał definicję z pamięci X razy, częściowo Y razy. Dlatego uczę zasady (instrukcja, przykłady, checklista), a hashtag to tylko jeden ze sposobów, żeby ją przywołać.”

## Jeśli coś pójdzie nie tak

- Copilot Chat odmawia albo odpowiada ogólnikowo przy kroku 1 łańcucha: dopisz „Odpowiadaj po polsku, w punktach” i nagraj od nowa.
- Wynik w klipie 2 B nie jest wyraźnie lepszy niż A: to też jest dobry materiał, ale wtedy dopisz do B „Zanim odpowiesz, zadaj mi 3 pytania” i pokaż rozmowę.
- Gotowe pliki wrzuć do jednego folderu i daj znać w wątku. Wstawię zrzuty i wyniki do slajdów v3.
