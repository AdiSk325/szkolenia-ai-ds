---
name: identyfikacja-wizualna
description: "Pilnuje identyfikacji wizualnej cyklu szkoleń AI w tym repo: palety, typografii, akcentu cyklu „kreda na granacie” (narożniki ramy, siatka, kursywa kredą, jasna kartka) i wzorców kadrów w szablony/styl/kadry/. Dobiera typ kadru i wzorzec do slajdu, mówi, gdzie użyć akcentu, wprowadza zmianę stylu we wszystkich plikach naraz (styl-wizualny.md, deck.css wzorców, styl.css, styl_manim.py, komponenty Manim) i odświeża galerię wzorców. Użyj przy pytaniu „jak to ma wyglądać?”, przy nowym typie kadru, zmianie koloru, kroju albo akcentu, przed złożeniem talii lub animacji. Nie używaj do składania talii (skladacz-talii), do oceny gotowej talii (krytyk-wizualny) ani do szukania zdjęć (dobor-grafik)."
license: Proprietary
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.0"
---

# Identyfikacja wizualna

Styl cyklu ma dwa źródła: publiczną identyfikację wizualną firmy (paleta, krój Inter; jawnie, z zastrzeżeniem, bez logo) i lekcję filmów 3Blue1Brown (obraz rośnie razem z myślą). Z obu bierzemy zasady, nie wygląd. Opis i wartości: [docs/styl-wizualny.md](../../../docs/styl-wizualny.md). Co dokładnie bierzemy z 3Blue1Brown, a czego nie: [references/lekcje-3b1b.md](references/lekcje-3b1b.md).

## Akcent cyklu: kreda na granacie

To, co odróżnia nasze talie od każdej innej w tej palecie. Cztery elementy, każdy rzadki:

| Element | Gdzie | Ile |
| --- | --- | --- |
| narożniki ramy `.rama` / `Narozniki()` (znak cyklu) | wokół jednej rzeczy do zapamiętania: puenty, liczby, czwartego pytania, „Twojego zadania” | najwyżej jedne na kadr; nie na każdym kadrze (orientacyjnie co trzeci–czwarty) |
| siatka `section.siatka` / `siatka()` | kadry z modelem, schematem, liczbą, mapą | tylko tam |
| kursywa kredą `.kursywa` / `kursywa()` | jedno słowo, puenta, cytat | jedna na kadr |
| kartka `section.kartka` | teza, karta na wynos, wzór do skopiowania | najwyżej jedna na akt |

Dlaczego narożniki ramy: cały cykl uczy jednej ramy (kontekst, forma, zasady, oczekiwanie). Znak pokazuje ją bez słowa; po kilku kadrach uczestnik wie, że to, co w ramie, zabiera ze sobą.

## Dobór kadru

1. Z planu slajdów weź typ kadru (katalog w stylu). Każdy typ ma wzorzec w [szablony/styl/kadry/](../../../szablony/styl/kadry/README.md); nowy slajd zaczyna się od kopii wzorca.
2. Sprawdź sąsiadów: ten sam typ dwa razy z rzędu albo dwa typy na cztery kolejne łamie A5. Rytm całości: granat, zdjęcie, siatka, kartka przeplatają się.
3. Zdjęcie tylko z kontaktówki `dobor-grafik` po wyborze trenera; zdjęcie żyje po jednej stronie, tekst po drugiej na gradiencie (`.zaslona`, `.prawa`, `.gora`, `.dol`); całe przyciemnienie (`.cala`) tylko pod schemat albo oś czasu. Bez renderów 3D i obrazów z generatorów (jedyny wyjątek: podpisany wynik pracy z AI pokazany w opowieści, kryterium D7).
4. Ilustracja modelu: proste kształty i siatka, najlepiej animacja (`rezyser-animacji`).

## Zmiana stylu

Zmiana koloru, kroju, akcentu albo nowy typ kadru to jedna zmiana w pięciu miejscach naraz:

1. `docs/styl-wizualny.md` (opis, tabela, uzasadnienie, data decyzji);
2. `szablony/styl/kadry/deck.css` i wzorzec w `szablony/styl/kadry/slides/`;
3. `szablony/styl/styl.css` (zmienne);
4. `szablony/styl/styl_manim.py` i `szablony/styl/komponenty_manim.py`;
5. galeria wzorców:
   ```bash
   S=.agents/skills/skladacz-talii/scripts
   python $S/skladaj.py szablony/styl/kadry wzorce /tmp/kadry && python $S/kontaktowka.py /tmp/kadry/prezentacja-wzorce.html /tmp/kadry/kontrola --zrodlo szablony/styl/kadry
   cp /tmp/kadry/kontrola/kontaktowka.jpg szablony/styl/kadry/galeria.jpg
   ```
Wzorce podlegają tym samym regułom co talia: galeria przechodzi przez `kontaktowka.py` bez blokujących i z akcentem zgodnym z W5 (w v10 sam wzorzec `.kroki .nr` łamał zasadę jednej kursywy na kadr). Kolory, które coś znaczą (cel, wygrywa, ryzyko, kod kubełków ramy), są w jednej tabeli w `docs/styl-wizualny.md`; przy każdej talii i każdej animacji sprawdzasz, że to samo słowo ma ten sam kolor w obu.

Kontrast każdej nowej pary tekst–tło policz (WCAG: tekst 4,5:1, duży 3:1) i wpisz do tabeli palety. Decyzję o zmianie widocznej dla uczestników podejmuje trener: pokaż mu galerię przed i po.

## Czego nie robisz

- Nie dodajesz logo, sygnetu ani znaków firmowych; nie nazywasz firmy bez zastrzeżenia z README.
- Nie kopiujesz wyglądu 3Blue1Brown (ich kolorów, postaci, czcionki), tylko zasady.
- Nie dokładasz akcentów „dla urozmaicenia”: każdy element ma jedno zadanie.
