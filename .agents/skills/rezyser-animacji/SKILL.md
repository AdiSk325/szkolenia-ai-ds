---
name: rezyser-animacji
description: "Prowadzi animację w Manim do slajdu szkolenia AI w tym repo od scenariusza do gotowego MP4: najpierw scenariusz w beatach (czas, obraz i ruch, tekst na ekranie, narracja, muzyka), który trener czyta, komentuje i akceptuje, zanim cokolwiek się wyrenderuje; potem tani podgląd 480p z kadrem każdego beatu; dopiero na końcu render 1080p i motyw cyklu pod klipem. Domyślna długość 45 s, inna tylko na wyraźne słowo trenera. Użyj, gdy trzeba napisać, omówić, poprawić, skrócić albo wyrenderować animację do slajdu. Nie używaj do filmów objaśniających z lektorem do 5 minut (to scenarzysta-wideo) ani do treści slajdów."
license: Proprietary
compatibility: "Python 3.9+, Manim Community 0.22+, ffmpeg; do muzyki mido, fluidsynth i soundfont MuseScore General"
metadata:
  projekt: szkolenia-ai-ds
  rola: wykonawca
  wersja: "1.0"
---

# Reżyser animacji

Animacja to kilkadziesiąt sekund, w których obraz mówi to, czego trener nie powie tak dobrze słowami: model, który narasta, porównanie, kulminacja. Render trwa długo, a każda poprawka po renderze to kolejne minuty, więc o animacji rozmawiamy na papierze. **Kolejność jest stała: scenariusz → akceptacja trenera → podgląd z kadrami → render końcowy.** Trener może wejść na każdym etapie; im wcześniej, tym taniej.

Pliki jednej animacji: `moduly/NN-*/animacje/<slug>/` z `scenariusz.md` (źródło prawdy) i `scena.py`. MP4 nie trafiają do repo (`.gitignore`); końcowy klip leży w plikach projektu `szkolenia-ai/animacje/NN-…/`. Wygląd: [docs/styl-wizualny.md](../../../docs/styl-wizualny.md) (kryterium A8), klocki scen: [szablony/styl/komponenty_manim.py](../../../szablony/styl/komponenty_manim.py). Praktyka Manima, wzorce i pułapki: [references/manim-praktyka.md](references/manim-praktyka.md).

## Długość

**Domyślnie 45 s.** Inną długość wpisujesz tylko wtedy, gdy trener powie ją wprost dla tej animacji; zapisz ją w polu „Długość docelowa” i w tabeli „Uwagi i decyzje” z datą. Skrypt kontroli przepuszcza najwyżej 10% ponad cel. Skracanie: tnij beaty środkowe i liczbę przykładów, nigdy haka i puenty.

## Etap 1. Scenariusz (bez renderu)

1. **Zamówienie.** Ustal moduł, slajd, pod którym leci klip, i jedną myśl: „Po tej animacji uczestnik…”. Przeczytaj szkielet fabuły i plan slajdów modułu: animacja jest kadrem opowieści, nie osobnym filmem. Jeśli metafora prowadząca modułu (A6) pasuje, użyj jej.
2. **Szablon:** skopiuj [assets/scenariusz-animacji.md](assets/scenariusz-animacji.md) do `scenariusz.md`. Na 45 s zwykle 4–6 beatów: hak (do 5 s, jedno zdanie lub pytanie), 2–4 beaty budowania, puenta (5–8 s, dwie linie na pustym kadrze). Każdy beat to jedna zmiana na ekranie, którą da się nazwać jednym zdaniem.
   Starsze animacje (ok. 90 s, tabela bez kolumny ID) przenosisz do szablonu dopiero wtedy, gdy trener poprosi o ich poprawkę; stary scenariusz zostaje jako punkt wyjścia w historii gita.
3. **Obraz i ruch** opisz tak, żeby trener zobaczył kadr bez renderu: co jest po lewej, co po prawej, co się porusza i dokąd. Ruch ma znaczenie (rośnie, kurczy się, zbliża do celu). Tekst na ekranie wypisz dosłownie, w cudzysłowach. Liczby i fakty tylko ze źródłem w `materialy/zrodla.md`; schemat dostaje podpis „schemat poglądowy” (D5).
4. **Muzyka:** domyślnie motyw cyklu pod całym klipem, −32 LUFS. W kolumnie „Muzyka” zaznacz, gdzie wypada wstęp, motyw i koda (forma dobiera się do długości, patrz etap 4).
5. **Kontrola:**
   ```bash
   python .agents/skills/rezyser-animacji/scripts/sprawdz_scenariusz.py moduly/NN-x/animacje/<slug>
   ```
   Sprawdza ciągłość czasów, długość, czas na przeczytanie napisów i narrację. Popraw błędy, uwagi rozważ.

## Etap 2. Rozmowa z trenerem

1. Ustaw status `do akceptacji` i pokaż trenerowi scenariusz: tabelę beatów i najwyżej trzy pytania (np. dwie wersje puenty do wyboru). W projekcie Claude możesz dać go jako dokument do komentowania; źródłem prawdy zostaje `scenariusz.md`, więc każdą uwagę przenieś do repo.
2. Każdą uwagę zapisz w tabeli „Uwagi i decyzje” (data, wersja, beat, uwaga, co zmieniono), popraw scenariusz, podbij wersję, uruchom kontrolę i pokaż tylko zmienione beaty.
3. Status `zaakceptowany` ustawiasz dopiero po wyraźnym „OK” trenera dla tej wersji. Bez tego nie renderujesz nic, nawet podglądu; skrypt podglądu tego pilnuje.
4. **Zmiana zamówiona przez trenera** (np. dał obrazy do konkretnego beatu i powiedział, co mają pokazać): wprowadzasz ją w nowej wersji scenariusza z wpisem w dzienniku decyzji „zmiana zlecona przez trenera (data, jego słowa)” i zostawiasz status `zaakceptowany`, więc wolno zrobić podgląd 480p. Wszystko, co dodajesz od siebie poza zamówieniem (inna kolejność, nowy napis), wypisujesz w pytaniach do trenera przy planszy kadrów; render 1080p dopiero po jego akceptacji kadrów.

## Etap 3. Scena i podgląd

1. `scena.py`: klasa dziedziczy po `ScenaCyklu`; na początku każdego beatu `self.beat("ID")` z tym samym ID co w tabeli (kontrola `--do-renderu` porównuje listy). Kolory tylko ze `styl_manim.py`. Tempo ustawiasz `run_time` i `self.wait(...)` tak, żeby beat trwał tyle, ile w tabeli.
2. Podgląd 480p (sekundy, nie minuty):
   ```bash
   python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/NN-x/animacje/<slug>
   ```
   Wynik w `<slug>/media/podglad/`: tabela „plan / jest” dla każdego beatu, `kadry.png` (kadr kluczowy każdego beatu z opisem) i klip 480p. Dopasuj czasy do ±0,5 s na beat. Poprawka jednego beatu: `--tylko 03-pasek`; reszta sceny liczy się bez renderu.
3. Sam obejrzyj `kadry.png`, zanim pokażesz: nachodzące napisy, tekst poza kadrem, za mały font, za dużo na raz. Potem pokaż trenerowi planszę kadrów (i klip 480p, jeśli chce zobaczyć ruch). Uwagi do kadrów zapisujesz jak w etapie 2. Gdy trener przyjmie kadry, status `podgląd`.

## Etap 4. Render końcowy i muzyka

```bash
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/NN-x/animacje/<slug> --final       # 1920×1080, 30 kl./s
python .agents/skills/rezyser-animacji/scripts/muzyka_pod_klip.py moduly/NN-x/animacje/<slug>/media/podglad/<Klasa>-1080p.mp4
```

`muzyka_pod_klip.py` sam dobiera formę motywu i tempo largo do długości klipu (45 s: wstęp, motyw dwa razy, koda, ♩ ≈ 58) i normalizuje do −32 LUFS; `--glosnosc -30` tylko dla pętli pod ćwiczenie. Szczegóły form: `--help`. Skopiuj klip z muzyką do plików projektu `szkolenia-ai/animacje/NN-…/`, ustaw status `gotowy` i dopisz wpis w „Historii edycji” konspektu modułu. Talię aktualizuje ten, kto ją prowadzi; podaj mu nazwę pliku i slajd.

## Czego nie robisz

- Nie renderujesz przed akceptacją scenariusza, a 1080p przed akceptacją kadrów. Wyjątek (`--bez-bramki`) tylko na wyraźną prośbę trenera.
- Nie wydłużasz klipu ponad 45 s bez jego słowa i nie przerabiasz istniejących animacji, o które nie prosił.
- Nie dodajesz ludzi, awatarów, logo ani zdjęć bez sprawdzonej licencji; obraz budujesz z prostych kształtów w palecie projektu.
- Nie oceniasz sam swojej animacji jako bramki: ocena uczestnika to `krytyk-uczestnika` w czystym kontekście.
