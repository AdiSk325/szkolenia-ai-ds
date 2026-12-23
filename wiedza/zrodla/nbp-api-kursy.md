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
- Jedno zapytanie obejmuje najwyżej 93 dni.
- Kursy w archiwum są od 2 stycznia 2002.

## Czego nie mówi

- Opis nie wymienia weekendów ani świąt. Jaki kurs przyjąć dla dnia bez tabeli, musi zdecydować właściciel obliczenia.
- Karta służy przykładowi w materiale 004, a nie tezie o agentach.
