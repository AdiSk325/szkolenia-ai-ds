# Forma na slajdach: 01. AI 101 (2026-12-13)

Przegląd na prośbę właściciela, ta sama zasada co w [module 00](../../00-dlaczego-nie-ai/przeglady/2026-12-13-forma-na-slajdach.md): slajdy wspierają narrację, forma szkolenia zostaje u prowadzącego. Wynik: wersja talii [v3](https://github.com/AdiSk325/szkolenia-ai-ds/tree/fc5e684/moduly/01-ai-101/slajdy/v3), treść i kolejność jak w v2.

Automat (`audyt.py`, test S7) na v2: 18 z 22 slajdów głównych z formą na slajdzie. Na v3: 0. Test S8 (więcej niż 30 słów na slajdzie głównym bez tabeli; ćwiczenie do 45): na v3: 0.

| Wzorzec w v2 | Przykład | v3 |
| --- | --- | --- |
| Czas i numer modułu na okładce, obietnica i agenda | „Moduł 01 cyklu „Szkolenia AI” · 90 minut · [data]”, „Po tych 90 minutach wiesz…”, pasek „Pokaz · Jak to działa · …” | sam tytuł „Kiedy ufać AI?”; cel i plan w notatkach |
| Etykiety bloków | „Co właśnie zobaczyliśmy”, „Teza do obalenia”, „Reguła całego cyklu”, „Granica tezy”, „Do następnego spotkania”, „Na koniec” | usunięte |
| Liczniki i numery | „Jak to działa · 1 z 4”, „ćwiczenie 1 · 15 min”, „Ćwiczenie 2 · omówienie” | usunięte; wynik grupy jako „Wasz wynik: [X]/6” |
| Zapowiedzi | „Za 20 minut sprawdzisz to sam”, „Dziś nauczysz się przewidywać…” | pytanie na klik „Umiesz przewidzieć, gdzie?”; zapowiedź w notatkach |
| Slajd tłumaczy za prowadzącego | tokeny: dwa zdania wyjaśnienia; trzy-rzeczy: zdanie powtarzające tytuł; finał: zdanie objaśniające | kadr i hasło na klik („Tokeny”, „Prawdopodobne, nie prawdziwe.”, „Poszarpana granica”); wyjaśnienie w notatkach |
| Pytanie i odpowiedź naraz | pokaz: dwie prośby i pytanie od razu; pewność: wniosek pod zdaniem | druga prośba i pytanie na klik; „Poprawna była jedna.” na klik |

Slajdy ćwiczeń mają atrybut `data-rola="cwiczenie"` (limit 45 słów), bo uczestnik pracuje z nimi sam.
