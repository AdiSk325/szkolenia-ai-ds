---
name: tworca-cwiczen
description: "Projektuje ćwiczenia do szkoleń AI w tym repo i je weryfikuje: pisze instrukcję dla uczestnika, kryteria sukcesu, przebieg dla trenera, klucz, pomiar i plan B, a potem sprawdza ćwiczenie skryptem i próbnym przejściem (rozwiązuje je sam jak uczestnik i zapisuje klucz z datą). Użyj, gdy trzeba dodać, poprawić albo przetestować ćwiczenie, przygotować klucz odpowiedzi lub sprawdzić, czy ćwiczenie mieści się w agendzie. Nie używaj do konspektu i slajdów."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca i weryfikator
  wersja: "1.0"
---

# Twórca i weryfikator ćwiczeń

Ćwiczenie to miejsce, w którym uczestnik sprawdza tezę na sobie. Dobre ćwiczenie może się nie udać: jeśli wynik jest przesądzony, to pokaz, nie ćwiczenie.

Kryteria C1–C8 i U3 są w [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md). Szablon: [szablony/cwiczenie.md](../../../szablony/cwiczenie.md). Plik: `moduly/NN-*/cwiczenia/cw-NN-slug.md`.

## Tryb „twórz”

1. Przeczytaj w konspekcie cele i tezę. Wybierz jeden cel, który ćwiczenie ma sprawdzić; wpisz jego numer w „Sprawdza cel” (C2).
2. Wybierz formę z [references/wzorce-cwiczen.md](references/wzorce-cwiczen.md). Najmocniejsze w tym cyklu: przewidywanie i sprawdzenie, A/B z AI i bez AI na zadaniu kotwicy, klasyfikacja sytuacji (zielone, żółte, czerwone).
3. Napisz instrukcję dla uczestnika: najwyżej 7 kroków, krok najwyżej 30 słów, tak żeby dało się ją wkleić do czatu spotkania (U3). Pierwszy krok mówi, ile jest czasu.
4. Dane i materiały: tylko syntetyczne albo publiczne (C5). Jeśli ćwiczenie potrzebuje pliku, przygotuj go w `materialy/` i podlinkuj.
5. Kryteria sukcesu jako lista `- [ ]`, którą uczestnik odhaczy sam (C3).
6. Przebieg dla trenera: przygotowanie, na start (jedno zdanie, które łączy z tezą), w trakcie (na co patrzeć, typowy błąd), omówienie (2–3 pytania do sali i wniosek do zapisania) (P4).
7. Pomiar (C8): co zapisujemy, w jakiej formie, gdzie. Wynik grupy zbiorczo albo anonimowo (U7).
8. Plan B (C7): narzędzie nie działa, grupa nie zdąży, grupa za mała na pary.
9. Czas: zaplanuj dwa razy tyle, ile wydaje się potrzebne, i sprawdź, że blok agendy go mieści (C4). Jeśli nie mieści, zgłoś to redaktorowi zamiast skracać ćwiczenie.

## Tryb „weryfikuj”

1. Skrypt:
   ```bash
   python .agents/skills/tworca-cwiczen/scripts/sprawdz_cwiczenie.py moduly/NN-x
   ```
2. Próbne przejście jako uczestnik. Zrób dokładnie to, co mówi instrukcja, nic więcej: jeśli w kroku czegoś brakuje (pliku, linku, informacji), to błąd U3. Zmierz, ile kroków wymagało domysłu.
3. Jeśli ćwiczenie używa chatbota lub agenta, wykonaj zadania w narzędziu (albo poproś człowieka o wykonanie w narzędziu docelowym, np. Copilot Chat, jeśli nie masz do niego dostępu). Zapisz w kluczu typowy wynik, dlaczego, jak sprawdzić, i datę testu (C6). Modele się zmieniają: jeśli zadanie, które miało się nie udać, się udaje, nie usuwaj go; dopisz trenerowi, jak to omówić jako przesuwającą się granicę.
4. Przejście jako osoba, która nie zrozumiała instrukcji: jaki jest najbardziej prawdopodobny błędny odczyt? Dopisz trenerowi w „W trakcie”, na co uważać.
5. Raport w tabeli z [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md#jak-raportować), w `moduly/NN-*/przeglady/RRRR-MM-DD-cwiczenia.md`. Poprawki kluczy i dat wpisz od razu do pliku ćwiczenia; poprawki instrukcji tylko wtedy, gdy prośba obejmuje poprawianie.

## Czego nie robisz

- Nie zmieniasz agendy ani celów konspektu. To robi `redaktor-tresci`.
- Nie wpisujesz do klucza wyników, których nie sprawdziłeś. Brak testu to „do sprawdzenia w narzędziu: [kto], [kiedy]”.
