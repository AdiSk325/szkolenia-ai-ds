# Scenariusz animacji: „Przestrzeń odpowiedzi”

| Pole | Wartość |
| --- | --- |
| Moduł | 00 |
| Slajd | `przestrzen` (blok z mailem, po kadrze „Copilot Chat w Teams”) |
| Klasa sceny | PrzestrzenOdpowiedzi |
| Długość docelowa | 45 s |
| Status | zaakceptowany |
| Wersja | 2 |
| Muzyka | motyw cyklu, forma krótka, −32 LUFS |

Status: `szkic` (piszę) → `do akceptacji` (trener czyta i komentuje) → `zaakceptowany` (wolno renderować) → `podgląd` (trener obejrzał kadry 480p i je przyjął) → `gotowy` (render 1080p z muzyką). Każda zmiana treści po akceptacji wraca do `do akceptacji` i podbija wersję.

## Jedna myśl

Po tej animacji uczestnik widzi, że każda linia prośby (kontekst, forma, zasady, oczekiwanie) wycina część możliwych odpowiedzi, więc trzecia próba trafia bliżej, bo instrukcja jest pełniejsza, a nie dlatego, że model zmądrzał.

Puenta na ekranie: „Trzecia próba to nie upór.” „To dopisywanie instrukcji.”

Czego klip nie pokazuje: liczby możliwych odpowiedzi (kropki są poglądowe) ani prawdziwego okna czatu.

## Beaty

Czas w formacie `m:ss–m:ss`. Tekst na ekranie w cudzysłowach „…”, każdy napis osobno. Narracja jest opcjonalna (prowadzący mówi na żywo albo milczy pod muzyką).

| ID | Czas | Obraz i ruch | Tekst na ekranie | Narracja (opcjonalna) | Muzyka |
| --- | --- | --- | --- | --- | --- |
| 01-hak | 0:00–0:05 | Na środku pisze się prośba, pod nią pytanie | „Napisz maila do zespołu.” „Ile jest dobrych odpowiedzi?” | Jedno zdanie. Ile jest na nie dobrych odpowiedzi? | wstęp |
| 02-chmura | 0:05–0:13 | Prośba odjeżdża w lewy róg i staje się pierwszą linią panelu. Po prawej, na siatce kropek cyklu, wyrasta chmura jasnych kropek; w jej skraju bursztynowa gwiazda. Znacznik „1” ląduje w gęstym środku | „Twój mail” (przy gwieździe) „1” | Setki. Pierwsza próba trafia w środek: poprawny mail, tylko nie Twój. | motyw |
| 03-kontekst-forma | 0:13–0:22 | Panel rośnie o dwie linie z etykietami kubełków. Przy każdej przez chmurę przechodzi cięcie i część kropek gaśnie; pasek „czy AI wie, czego chcesz?” rusza z czerwieni do żółci. Znacznik „2” ląduje bliżej gwiazdy | „kontekst: dla zespołu, po zmianie grafiku” „forma: 3 punkty, do 120 słów” „2” | Dopisz kontekst. Formę. Każda linia wycina część możliwości. | motyw |
| 04-zasady-oczekiwanie | 0:22–0:31 | Dwie kolejne linie i dwa cięcia; wokół gwiazdy zostaje garstka kropek, pasek dochodzi do zieleni | „zasady: bez żargonu, nie zgaduj dat” „oczekiwanie: każdy wie, co robi w piątek” | Zasady. Oczekiwanie. | motyw |
| 05-trzecia | 0:31–0:37 | Znacznik „3” ląduje tuż przy gwieździe; pod panelem zdanie | „3” „prośba = instrukcja dla wykonawcy” | Trzecia próba. Model ten sam, instrukcja pełniejsza. | koda |
| 06-puenta | 0:37–0:45 | Pusty kadr. Pierwsza linia w Inter, druga kursywą w kolorze kredy z bursztynowymi narożnikami ramy | „Trzecia próba to nie upór.” „To dopisywanie instrukcji.” | Trzecia próba to nie upór. To dopisywanie instrukcji. Dziś dla czatu, jutro dla agenta. | koda, wygaszenie |

## Pytania do trenera

1. „Dziś dla czatu. Jutro dla agenta.” było trzecią linią puenty. W 45 s proponuję je tylko powiedzieć. Zostawić na ekranie?
2. Siatka kropek cyklu pod chmurą odpowiedzi: zostaje (to model, więc akcent pasuje), czy wolisz czysty granat?

## Uwagi i decyzje

| Data | Wersja | Beat | Uwaga trenera | Co zmieniono |
| --- | --- | --- | --- | --- |
| 2026-12-14 | 1 | całość | Pilot 90 s; prośba rośnie w jednym panelu z kubełkami i paskiem jakości (komentarze do talii v7) | Wersja 1: około 90 s, w talii v7 i v8 do czasu akceptacji wersji 2 |
| 2026-12-14 | 2 | całość | Animacje domyślnie 45 s, scenariusz przed renderem (decyzja trenera 20:11) | Skrót do 45 s: cięcia w dwóch beatach, trzecia próba z zdaniem o instrukcji, puenta w dwóch liniach z akcentem cyklu. `scena.py` jest jeszcze wersją 1; dostosuję go i zrobię podgląd 480p po akceptacji |
| 2026-12-15 | 2 | całość | Trener zatwierdził scenariusz („resztę zatwierdzam”) | Status „zaakceptowany”; `scena.py` przepisany na 45 s z beatami, tłem i siatką cyklu; podgląd 480p i plansza kadrów czekają na akceptację kadrów przed renderem 1080p |

## Render

```bash
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/00-dlaczego-nie-ai/animacje/pilot-przestrzen-odpowiedzi            # 480p + kadry beatów
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/00-dlaczego-nie-ai/animacje/pilot-przestrzen-odpowiedzi --final     # 1080p30
python .agents/skills/rezyser-animacji/scripts/muzyka_pod_klip.py <klip.mp4>                                                          # motyw cyklu pod klip
```

MP4 nie trafia do repo; ostatni render leży w plikach projektu `szkolenia-ai/animacje/00-kick-off/`.
