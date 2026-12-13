# Ćwiczenie 2: Głos klienta z 12 notatek

| | |
| --- | --- |
| Moduł | [12. Product Owner z AI](../README.md) |
| Czas | 25 min |
| Forma | indywidualnie, omówienie zbiorcze |
| Sprawdza cel | 3: zrobić z AI syntezę notatek z rozmów i odróżnić wzorzec od pojedynczego głosu |
| Potrzebne | zatwierdzony chatbot, [12 notatek syntetycznych](../materialy/notatki-klientow.md) |

## Instrukcja dla uczestnika

1. Wklej do czatu 12 notatek z rozmów z klientami (dane syntetyczne).
2. Poproś o trzy najczęstsze problemy, z liczbą notatek, w których się pojawiają, i numerami tych notatek.
3. Sprawdź jeden problem ręcznie: czy liczba i numery notatek się zgadzają.
4. Poproś o to, czego w notatkach nie ma, a co warto sprawdzić w kolejnych rozmowach.
5. Zapisz jedno zdanie: co z tej syntezy wziąłbyś do backlogu, a czego nie.

## Kryteria sukcesu

- [ ] Każdy z trzech problemów ma liczbę notatek i ich numery
- [ ] Jeden problem sprawdziłeś ręcznie i wiesz, czy AI policzyło dobrze
- [ ] Masz jedno pytanie do kolejnych rozmów z klientami

## Przebieg dla trenera

- **Na start:** „Synteza to nie głosowanie. Jeden klient z ważnym problemem może być ważniejszy niż pięciu z drobnym.”
- **W trakcie:** Zwracaj uwagę na liczenie: modele potrafią pomylić liczbę notatek. To jest moment „co jest naszym Lean” dla PO: numery notatek pozwalają sprawdzić wynik mechanicznie.
- **Omówienie:** Zapytaj, u ilu osób liczba się nie zgadzała (anonimowo, ankieta). Zbierz w czacie przykłady pytań do kolejnych rozmów.

## Klucz

Rozkład problemów w notatkach jest w [materiale](../materialy/notatki-klientow.md#klucz): eksport do Excela (notatki 1, 4, 7, 9, 12), powiadomienia (2, 5, 10), cena dla małych zespołów (3, 8), pojedyncze głosy (6: dostępność dla osób słabowidzących, 11: integracja z kalendarzem). Klucz z 2026-12-13, bez testu w narzędziu.

## Pomiar

Odsetek uczestników, u których liczba notatek dla sprawdzanego problemu się zgadzała. Wynik do „Historii edycji”.

## Plan B

- Chatbot nie działa: uczestnicy robią syntezę ręcznie przez 10 minut i porównują z kluczem.
- Grupa nie zdąży: pomijamy krok 4.
- Mała grupa: wspólna praca na ekranie trenera.

## Pytania otwarte

- [ ] Test ćwiczenia w Copilot Chat (czy poprawnie liczy notatki)
