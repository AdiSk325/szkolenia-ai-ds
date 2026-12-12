# Ćwiczenie 2: Zielone, żółte, czerwone

| | |
| --- | --- |
| Moduł | [01. AI 101: jak to działa i gdzie się myli](../README.md) |
| Czas | 10 min |
| Forma | w parach |
| Sprawdza cel | 3: zaklasyfikować 5 przypadków danych jako zielone, żółte lub czerwone |
| Potrzebne | 8 kart sytuacji poniżej (na slajdzie lub na tablicy), zasady uzgodnione z działem bezpieczeństwa |

## Instrukcja dla uczestnika

1. Przeczytajcie 8 sytuacji.
2. Każdej nadajcie kolor: **zielone** (wolno), **żółte** (najpierw sprawdź lub zanonimizuj), **czerwone** (nie robimy).
3. Przy każdej napiszcie jedno słowo uzasadnienia: narzędzie, dane osobowe, tajemnica firmy, decyzja o człowieku.
4. Porównajcie z kluczem na slajdzie.

## Karty sytuacji

| # | Sytuacja |
| --- | --- |
| 1 | Wklejam publiczny raport roczny konkurencji do Copilot Chat i proszę o streszczenie |
| 2 | Wklejam notatkę z wewnętrznego spotkania zespołu (bez danych osobowych) do firmowego Copilot Chat |
| 3 | Wklejam mail od klienta z imieniem, nazwiskiem i numerem umowy do ChatGPT na prywatnym koncie |
| 4 | Ten sam mail klienta wklejam do firmowego Copilot Chat, żeby przygotować odpowiedź |
| 5 | Wklejam fragment kodu z firmowego repozytorium do darmowego chatbota w przeglądarce |
| 6 | Pracuję nad tym samym kodem w zatwierdzonym GitHub Copilot w VS Code |
| 7 | Wklejam wyniki ocen rocznych zespołu i pytam, kogo zwolnić |
| 8 | Proszę o poprawienie stylu ogłoszenia rekrutacyjnego, które sam napisałem |

## Kryteria sukcesu

- [ ] Każda karta ma kolor i uzasadnienie
- [ ] Wiecie, kogo zapytać, gdy sytuacja jest żółta

## Przebieg dla trenera

- **Przygotowanie:** uzgodnij klucz z działem bezpieczeństwa. Poniższy klucz to propozycja.
- **Na start:** „Odpowiadamy nie za to, czy AI się pomyli, tylko za to, gdzie trafiają nasze dane.”
- **W trakcie:** obserwuj karty, przy których pary się kłócą. To najlepszy materiał do omówienia.
- **Omówienie:** zacznij od kart 3 i 4: ta sama treść, inne narzędzie, inny kolor. Potem karta 7: czerwona nie przez dane, tylko przez decyzję o człowieku.

## Proponowany klucz (do uzgodnienia z bezpieczeństwem)

| # | Kolor | Dlaczego |
| --- | --- | --- |
| 1 | zielone | dane publiczne |
| 2 | zielone | zatwierdzone narzędzie, brak danych osobowych |
| 3 | czerwone | dane osobowe klienta w prywatnym narzędziu |
| 4 | żółte | zatwierdzone narzędzie, ale dane osobowe: sprawdź politykę, zanonimizuj, jeśli się da |
| 5 | czerwone | tajemnica firmy w niezatwierdzonym narzędziu |
| 6 | zielone | zatwierdzone narzędzie do tego celu |
| 7 | czerwone | decyzja o człowieku i dane wrażliwe |
| 8 | zielone | własny tekst bez danych wrażliwych |

## Pomiar

Liczba kart, przy których pary zgadzają się z kluczem. Karty z największą liczbą rozbieżności trafiają do FAQ w materiałach.

## Plan B

Online bez pracy w parach: głosowanie w ankiecie Teams na każdą kartę.

## Pytania otwarte

- [ ] Klucz zatwierdzony przez dział bezpieczeństwa
- [ ] Kto jest osobą kontaktową przy żółtych sytuacjach
