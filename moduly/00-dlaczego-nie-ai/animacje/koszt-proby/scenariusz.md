# Scenariusz animacji: „Koszt próby”

| Pole | Wartość |
| --- | --- |
| Moduł | 00 |
| Slajd | `koszt` (po kubełkach, przed blokiem z mailem) |
| Klasa sceny | KosztProby |
| Długość docelowa | 45 s |
| Status | do akceptacji |
| Wersja | 2 |
| Muzyka | motyw cyklu, forma krótka, −32 LUFS |

Status: `szkic` (piszę) → `do akceptacji` (trener czyta i komentuje) → `zaakceptowany` (wolno renderować) → `podgląd` (trener obejrzał kadry 480p i je przyjął) → `gotowy` (render 1080p z muzyką). Każda zmiana treści po akceptacji wraca do `do akceptacji` i podbija wersję.

## Jedna myśl

Po tej animacji uczestnik widzi, że u cukiernika poprawka kosztuje tydzień, a przy AI kilkanaście sekund, więc prośbę dopisuje się na bieżąco jak instrukcję dla wykonawcy.

Puenta na ekranie: „Prompt to nie zaklęcie.” „To foremka.”

Czego klip nie pokazuje: prawdziwego czatu, nazw narzędzi ani czasu odpowiedzi konkretnego modelu (czasy są poglądowe).

## Beaty

Czas w formacie `m:ss–m:ss`. Tekst na ekranie w cudzysłowach „…”, każdy napis osobno. Narracja jest opcjonalna (prowadzący mówi na żywo albo milczy pod muzyką).

| ID | Czas | Obraz i ruch | Tekst na ekranie | Narracja (opcjonalna) | Muzyka |
| --- | --- | --- | --- | --- | --- |
| 01-hak | 0:00–0:04 | Pusty granat, pytanie pisane litera po literze na środku | „Ile kosztuje poprawka?” | Ile kosztuje poprawka? | wstęp |
| 02-tydzien | 0:04–0:16 | Od lewej rysuje się oś tygodnia (pon → sob). Dymek „Poproszę tort.” w poniedziałek. Kropka „cukiernik” jedzie wzdłuż osi; nad nią po kolei trzy chmurki myśli, każda gaśnie przed następną | „Poproszę tort.” „Biszkopt chyba?” „Na ośmioro?” „Orzechy pasują do wszystkiego.” | Cukiernik nie pyta. Zgaduje. Cały tydzień. | motyw |
| 03-sobota | 0:16–0:21 | Kropka dojeżdża do soboty, oś ciemnieje; pod nią koralowy napis | „Sobota: na poprawkę za późno.” | W sobotę na poprawkę jest za późno. | motyw |
| 04-kontekst-forma | 0:21–0:29 | Oś tygodnia odjeżdża w górę i maleje. Po lewej panel prośby: pod „Poproszę tort.” dochodzą dwie linie z etykietami kubełków. Po prawej pasek jakości przechodzi z czerwieni w żółć, licznik 15 s, 30 s | „AI: ta sama prośba, dopisywana w minutę” „6-latka, dinozaury” „dwa piętra, 12 osób” | Przy AI dopisuję prośbę na bieżąco: kontekst, forma. | motyw |
| 05-zasady-oczekiwanie | 0:29–0:36 | Dwie kolejne linie z etykietami kubełków; pasek dochodzi do zieleni, licznik 45 s, 60 s | „bez orzechów” „sobota 10:00, „Zosia 6”” | Zasady, oczekiwanie. Każda linia to część instrukcji. | motyw |
| 06-porownanie | 0:36–0:40 | Pod osią i panelem jedno zdanie porównania, oba elementy przygasają | „Tydzień na próbę albo kilkanaście sekund.” | Tam tydzień na próbę. Tu kilkanaście sekund. | koda |
| 07-puenta | 0:40–0:45 | Pusty kadr. Pierwsza linia w Inter; druga kursywą (Source Serif 4, kreda), wokół niej rysują się bursztynowe narożniki ramy | „Prompt to nie zaklęcie.” „To foremka.” | Prompt to nie zaklęcie. To foremka. | koda, wygaszenie |

## Pytania do trenera

1. Zdanie „Wyznacza brzegi: AI zrobi to, co w środku, i nic poza nimi.” było w klipie 90 s trzecią linią puenty. W 45 s proponuję je powiedzieć na żywo, a na ekranie zostawić dwie linie. Zgoda?
2. Trzy chmurki cukiernika zamiast pięciu (wypadły „Napis?” i „Dinozaury?”). Która ma wrócić, jeśli któraś?

## Uwagi i decyzje

| Data | Wersja | Beat | Uwaga trenera | Co zmieniono |
| --- | --- | --- | --- | --- |
| 2026-12-14 | 1 | całość | Klip 90 s z myślami cukiernika i prośbą rosnącą o kubełki (komentarze do talii v7) | Wersja 1: około 93 s, w talii v7 i v8 do czasu akceptacji wersji 2 |
| 2026-12-14 | 2 | całość | Animacje domyślnie 45 s, scenariusz przed renderem (decyzja trenera 20:11) | Skrót do 45 s: trzy chmurki zamiast pięciu, sobota w jednym beacie, porównanie w jednym zdaniu, puenta w dwóch liniach z akcentem cyklu (kursywa i narożniki ramy). `scena.py` jest jeszcze wersją 1; dostosuję go i zrobię podgląd 480p po akceptacji |

## Render

```bash
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/00-dlaczego-nie-ai/animacje/koszt-proby            # 480p + kadry beatów
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/00-dlaczego-nie-ai/animacje/koszt-proby --final     # 1080p30
python .agents/skills/rezyser-animacji/scripts/muzyka_pod_klip.py <klip.mp4>                                          # motyw cyklu pod klip
```

MP4 nie trafia do repo; ostatni render leży w plikach projektu `szkolenia-ai/animacje/00-kick-off/`.
