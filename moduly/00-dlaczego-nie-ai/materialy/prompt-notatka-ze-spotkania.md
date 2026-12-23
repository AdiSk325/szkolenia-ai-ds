# Prompt: notatka ze spotkania (materiał dla uczestników)

Gotowy prompt do Copilot Chat. Z transkrypcji spotkania robi podsumowanie, listę decyzji, tabelę zadań (action pointy) i szkic maila do uczestników. Zbudowany z tych samych czterech części prośby co w kick-offie: kontekst, forma, zasady, cel. To przykład dobrze zbudowanej prośby po kilku rozmowach, nie zaklęcie: po pierwszej odpowiedzi daj uwagi w tej samej rozmowie i sprawdź tabelę zadań ze spotkaniem.

## Jak użyć (działa bez licencji Microsoft 365 Copilot)

1. W spotkaniu Teams włącz transkrypcję (Więcej › Nagraj i transkrybuj › Rozpocznij transkrypcję). Uprzedź uczestników.
2. Po spotkaniu otwórz czat spotkania, zakładkę z podsumowaniem albo transkrypcją, i pobierz transkrypcję (albo skopiuj jej tekst).
3. Otwórz Copilot Chat (zakładka Copilot w Teams, aplikacja Microsoft 365 Copilot albo przeglądarka, zalogowany kontem służbowym).
4. Wklej prompt poniżej, uzupełnij nawiasy kwadratowe, a pod spodem wklej transkrypcję.
5. Przeczytaj wynik. Sprawdź tabelę zadań z tym, co pamiętasz ze spotkania. Mail wyślij sam, ze swojej skrzynki.

Kto ma licencję Microsoft 365 Copilot, może zadać ten sam prompt w Copilot w samym spotkaniu albo w podsumowaniu spotkania; podsumowanie spotkania wbudowane w Teams wymaga licencji Microsoft 365 Copilot albo Teams Premium (dokumentacja: Microsoft Support, „Use Copilot in Microsoft Teams meetings”, sprawdzone 14.12.2026).

Dane: tylko spotkania wewnętrzne i zgodnie z zasadami firmy. Bez danych klientów, ocen pracowników i umów, dopóki firma nie powie inaczej.

## Prompt do skopiowania

```
Kontekst: poniżej jest transkrypcja spotkania [nazwa zespołu] z [data]. Notatkę przeczytają też osoby, których na spotkaniu nie było, więc pisz tak, żeby zrozumiały ją bez kontekstu.

Forma:
1. Podsumowanie w trzech zdaniach.
2. Decyzje: lista, jedna decyzja w linijce.
3. Zadania: tabela z kolumnami „co”, „kto”, „do kiedy”.
4. Pytania otwarte: lista.
5. Szkic maila do uczestników: temat i treść, najwyżej 150 słów, ton rzeczowy, na końcu tabela zadań.

Zasady:
- Używaj tylko tego, co padło w transkrypcji. Nie dopowiadaj.
- Jeśli nie wiadomo, kto albo do kiedy, wpisz „do ustalenia”. Nie zgaduj osób ani dat.
- Nie cytuj rozmów prywatnych i dygresji niezwiązanych z tematem spotkania.
- Jeśli coś w transkrypcji jest niejasne, dopisz to do pytań otwartych.

Cel: po przeczytaniu maila każdy uczestnik wie, co robi do następnego spotkania i do kiedy.

Transkrypcja:
[wklej tutaj]
```

## Gdy coś nie wyjdzie

- Za długo: dopisz w formie „podsumowanie najwyżej 60 słów”.
- Zmyślony termin albo osoba: wskaż linijkę i napisz „tego nie było w transkrypcji, popraw na »do ustalenia«”.
- Bardzo długa transkrypcja: podziel ją na części i poproś najpierw o zadania z każdej części, potem o wspólną tabelę.
- Inny cel (np. notatka dla przełożonego): zmień tylko kontekst i cel, forma i zasady zostają.

Do ćwiczenia bez własnego spotkania: syntetyczna notatka w [notatka-cwiczeniowa.md](notatka-cwiczeniowa.md).
