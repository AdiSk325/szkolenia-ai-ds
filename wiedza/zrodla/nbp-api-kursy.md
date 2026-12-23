---
id: "nbp-api-kursy"
tytul: "API kursów walut i cen złota NBP: opis"
autor: "Narodowy Bank Polski"
data: "bez daty"
link: "https://api.nbp.pl/"
rodzaj: "dokumentacja"
sila: "mocna"
tematy: "agenci-kodujacy"
jezyk: "PL"
dostep: "odczyt odpowiedzi API na żywo; opis API w streszczeniu"
sprawdzone: "2026-12-23"
sprawdz_ponownie: "2027-01-22"
surowka: ""
---

# API kursów walut i cen złota NBP: opis

## Co mówi

- Gdy dla poprawnego zakresu dat nie ma danych, API zwraca `404 Not Found`.
- Sprawdzone na żywo 23 grudnia 2026 o 11:16: zapytanie o sobotę 19 grudnia i o bieżący dzień, jeszcze bez tabeli, zwraca „404 NotFound - Not Found - Brak danych”.
- Kurs EUR: 18 grudnia 4,4470, 21 grudnia 4,4290, 22 grudnia 4,4316.
- O 12:59 tabela z 23 grudnia już była: EUR 4,4388.
- Dokumentacja: jedno zapytanie obejmuje najwyżej 93 dni. Samo API dla jednej waluty odrzuciło dopiero dłuższe zakresy, z komunikatem o limicie 367 dni. W zleceniu trzymamy się dokumentacji.
- Data z przyszłości daje błąd 400, a nie 404.
- Strona HTML może pobierać dane wprost z API, także z pliku otwartego z dysku (sprawdzone zapytaniem bez adresu pochodzenia, „null origin”).
- Kursy w archiwum są od 2 stycznia 2002.

## Czego nie mówi

- Opis nie wymienia weekendów ani świąt. Jaki kurs przyjąć dla dnia bez tabeli, musi zdecydować właściciel obliczenia.
- Karta służy przykładowi w materiale 004, a nie tezie o agentach.
