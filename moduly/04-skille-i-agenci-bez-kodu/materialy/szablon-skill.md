# Szablon SKILL.md (do skopiowania)

Skill to zwykły plik tekstowy. Nagłówek między liniami `---` czyta narzędzie: po opisie decyduje, kiedy skill się przyda. Resztę czyta model, gdy skill jest w użyciu. Bez danych klientów i danych osobowych.

```markdown
---
name: krotka-nazwa-bez-spacji
description: Co robi i kiedy użyć, jednym-dwoma zdaniami. Np. „Zamienia notatkę ze spotkania w tabelę zadań. Użyj, gdy ktoś wkleja notatkę i prosi o zadania albo podsumowanie ustaleń.”
---

# Nazwa skilla

## Oczekiwanie
Po co jest wynik i kto go czyta.

## Wejście
Co dostajesz (np. notatka, tekst maila, tabela).

## Kroki
1. …
2. …
3. …

## Forma wyniku
Jak dokładnie ma wyglądać wynik (np. tabela z kolumnami…).

## Zasady
- Nie zgaduj: czego nie ma we wejściu, napisz „do ustalenia”.
- Czego nie robisz (np. nie wysyłasz, nie oceniasz ludzi).

## Przykład
Krótkie wejście i wynik, który uważasz za dobry.

## Właściciel
Imię i nazwisko osoby, która utrzymuje skill; data ostatniej zmiany.
```

Wariant A (agent ze skillem w Copilot Chat, jeśli administrator na to pozwala): zapisz plik jako `SKILL.md` w folderze o nazwie skilla, spakuj folder do .zip i dodaj w Agent Builder na karcie konfiguracji, w sekcji skilli (w dokumentacji Microsoft: Configure, Skills, Add; w polskim interfejsie nazwy mogą się różnić). Wariant B (zawsze działa): wklej całą treść pliku jako pierwszą wiadomość nowej rozmowy, potem wklej wejście.
