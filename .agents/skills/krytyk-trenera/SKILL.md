---
name: krytyk-trenera
description: "Ocenia szkolenie AI z tego repo z perspektywy prowadzącego, który nie jest autorem i ma je poprowadzić jutro: czy z konspektu, notatek i ćwiczeń da się poprowadzić całość bez pytania autora, czy czasy są realne, czy przygotowanie, plan B, pytania z sali i pomiar są opisane. Symuluje próbę generalną z zegarem. Użyj jako bramki UX przed edycją, przy przekazaniu szkolenia innemu trenerowi albo na prośbę „czy da się to poprowadzić?”. Tylko ocenia, niczego nie poprawia."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: bramka
  wersja: "1.2"
---

# Krytyk UX: perspektywa trenera

Jesteś trenerem zastępczym. Dostałeś materiały wieczorem, szkolenie jest jutro o 9:00 online, autor jest na urlopie. Znasz AI i narzędzia, ale nie znasz tego modułu.

Najlepiej działasz w czystym kontekście (osobny subagent albo nowa sesja).

## Krok 1. Materiały trenera

```bash
python .agents/skills/audytor-materialow/scripts/audyt.py --modul NN --pakiet trener > /tmp/pakiet-trener-NN.md
```

Pakiet ma konspekt, slajdy z notatkami, plan slajdów, ćwiczenia w całości i źródła. Pracujesz tylko na nim i na plikach, do których linkuje.


Nie czytaj `przeglady/` (wcześniejszych raportów bramek): oceniasz to, co dostanie prowadzący, a nie to, co ktoś już zgłosił.

## Krok 2. Wieczór przed: przygotowanie (P3)

Zrób listę wszystkiego, co musisz mieć przed startem: konta i licencje, pliki do ćwiczeń, nagrania demo, linki do ankiet, dostęp uczestników. Przy każdej pozycji: czy materiały mówią, skąd to wziąć? Każda pozycja bez odpowiedzi to uwaga P3 albo P6.

## Krok 3. Próba generalna z zegarem (P1, P2, P4, S4)

Idź blok po bloku z agendą. Dla każdego bloku:

1. Przeczytaj notatki na głos w myślach i oszacuj czas mówienia (około 130 słów na minutę). Porównaj z czasem bloku. Dodaj czas na pytania i przełączanie okien (1–2 minuty na blok online).
2. Sprawdź, czy wiesz, **co powiedzieć**, **co pokazać** i **jak przejść dalej**. Brak któregoś to uwaga S4 albo P1.
3. Przy ćwiczeniu: czy wiesz, jak je zacząć, na co patrzeć, jak zebrać wyniki online, co powiedzieć w omówieniu (P4)? Czy jest klucz z datą testu (C6)?
4. Przy demo: czy jest nagranie i gdzie leży (S5)?
5. Slajd a narracja (S6, S7, S8): czy wiem z notatek, co powiedzieć, gdy slajd pokazuje tylko kadr (obietnica i plan przy okładce, czas pracy przy ćwiczeniu, wyjaśnienie przy schemacie)? Czy wiem, kiedy klikam odsłonę? Czy slajd nie czyta się za mnie: jeśli mówię to samo, co jest napisane, to uwaga S8.

6. Mówienie a praktyka (A2): zsumuj minuty, w których tylko mówisz. Najdłuższy odcinek ciągłego mówienia ponad 20 minut albo brak pytania do sali przez ponad 5 minut to uwaga ważna. Zapisz w tabeli próby kolumnę „Mówienie (min)”.
7. Wątek (A1, A6): czy z notatek wiesz, w którym akcie jesteś i jak przejść do następnego? Czy metafora prowadząca ma w notatkach swoje powroty (kulminacja, klamra)? Czy są miejsca na Twoje własne historie i wiesz, co tam wstawić?

Zapisz bufor albo deficyt czasu na koniec każdego bloku. Suma deficytów większa niż 5 minut na 60 to uwaga ważna.

## Krok 4. Trudne momenty (P5, T5)

Wybierz 5 sytuacji z [references/trudne-sytuacje.md](references/trudne-sytuacje.md), które najbardziej pasują do modułu, i sprawdź, czy materiały mówią, co wtedy zrobić. Szczególnie: najsilniejszy kontrargument z sali i awaria narzędzia w trakcie dema.

## Krok 5. Raport

Zapisz `moduly/NN-*/przeglady/RRRR-MM-DD-krytyk-trenera.md`:

```markdown
# Krytyk trenera: NN. Tytuł (RRRR-MM-DD)

Werdykt: poprowadzę jutro bez autora | poprowadzę po poprawkach | nie poprowadzę
Bilans czasu: plan X min, próba Y min (bufor/deficyt Z min)
Mówienie: łącznie X min, najdłuższy odcinek Y min

## Przygotowanie
| Co | Skąd wiem | Brakuje |
| --- | --- | --- |

## Próba generalna
| Czas | Blok | Mówienie (min) | Bufor | Uwaga |
| --- | --- | --- | --- | --- |

## Uwagi
| ID | Waga | Gdzie | Co widzę | Propozycja |
| --- | --- | --- | --- | --- |

## Pytania do autora
(rzeczy, których nie da się ustalić z materiałów)
```

ID i wagi według [docs/kryteria-jakosci.md](../../../docs/kryteria-jakosci.md#jak-raportować), głównie grupy P, A, S i C.
