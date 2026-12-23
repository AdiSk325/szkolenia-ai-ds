# Scenariusz animacji: „Każde zdanie zawęża” (dawniej „Przestrzeń odpowiedzi”)

| Pole | Wartość |
| --- | --- |
| Moduł | 00 |
| Slajd | beat 8 szkieletu v11, po ankiecie „Czy teraz mail jest do wysłania?”, przed trzecim pokazem na żywo |
| Klasa sceny | PrzestrzenOdpowiedzi |
| Długość docelowa | 45 s |
| Status | zaakceptowany |
| Wersja | 3 |
| Muzyka | motyw cyklu, forma krótka, −32 LUFS |

Status: `szkic` (piszę) → `do akceptacji` (trener czyta i komentuje) → `zaakceptowany` (wolno renderować) → `podgląd` (trener obejrzał kadry 480p i je przyjął) → `gotowy` (render 1080p z muzyką). Każda zmiana treści po akceptacji wraca do `do akceptacji` i podbija wersję.

## Jedna myśl

Po tej animacji uczestnik czuje, czym jest praca z AI: każda część prośby odcina odpowiedzi, których nie chcesz, ale jasna prośba trafia blisko, nie w punkt; dopiero gdy widzisz wynik, wiesz dokładniej, czego chcesz, i uwagi w tej samej rozmowie domykają resztę.

Puenta na ekranie: „Każde zdanie zawęża.” „Każda uwaga też.”

Czego klip nie pokazuje: liczby możliwych odpowiedzi (kropki są poglądowe), prawdziwego okna czatu ani sprawdzania wyniku (to beat 10 szkieletu).

## Beaty

Czas w formacie `m:ss–m:ss`. Tekst na ekranie w cudzysłowach „…”, każdy napis osobno. Narracja jest opcjonalna (prowadzący mówi na żywo albo milczy pod muzyką).

| ID | Czas | Obraz i ruch | Tekst na ekranie | Narracja (opcjonalna) | Muzyka |
| --- | --- | --- | --- | --- | --- |
| 01-hak | 0:00–0:05 | Na środku pisze się prośba z piątkowego pokazu, pod nią pytanie | „Napisz maila z ustaleniami ze spotkania.” „Ile jest dobrych odpowiedzi?” | Jedno zdanie. Ile jest na nie dobrych odpowiedzi? | wstęp |
| 02-chmura | 0:05–0:12 | Prośba odjeżdża w lewy róg i staje się pierwszą linią panelu. Po prawej, na siatce kropek cyklu, wyrasta gęsta chmura kropek; w jej skraju bursztynowy krzyżyk celu z podpisem. Kropka „odpowiedź” ląduje w gęstym środku chmury, daleko od celu | „Twój mail” (przy celu) | Setki. Odpowiedź ląduje w środku: poprawny mail, tylko nie Twój. To jest ogólnik. | motyw |
| 03-cztery-czesci | 0:12–0:24 | Panel rośnie o cztery linie, każda z nazwą części w jej kolorze. Przy każdej przez chmurę przechodzi cięcie i część kropek gaśnie; kropka „odpowiedź” przeskakuje za każdym razem bliżej celu | „kontekst: czytają też nieobecni” „forma: 3 punkty: co, kto, do kiedy” „zasady: tylko z notatek, reszta »do ustalenia«” „cel: każdy wie, co robi do czwartku” | Kontekst. Forma. Zasady. Cel. Każde zdanie odcina odpowiedzi, których nie chcesz. | motyw |
| 04-blisko | 0:24–0:30 | Chmura to już garstka kropek wokół celu. Odpowiedź stoi blisko, ale nie w punkt. Wtedy krzyżyk celu sam przesuwa się o kawałek (autor zobaczył wynik i wie, czego chce dokładniej), a nad legendą w lewym dolnym rogu zapala się napis (legenda „Twój mail” i „odpowiedź AI” stoi tam od beatu 02, poza chmurą) | „Blisko. Ale teraz widzisz, czego chcesz.” | Blisko. I dopiero teraz widzisz, czego naprawdę chcesz. | motyw, zawieszenie |
| 05-uwagi | 0:30–0:38 | Pod panelem dwie linie uwag (inny kształt etykiety niż części prośby: „uwaga 1”, „uwaga 2”); przy każdej mniejsze, precyzyjne cięcie wokół nowego celu; odpowiedź wchodzi w krzyżyk, krzyżyk zapala się bursztynowymi narożnikami ramy | „uwaga 1: zacznij od decyzji na czwartek” „uwaga 2: krócej, punkt w jednym zdaniu” | Decyzja na czwartek na początek. Krócej. W tej samej rozmowie. | koda |
| 06-puenta | 0:38–0:45 | Pusty kadr. Pierwsza linia w Inter, druga kursywą w kolorze kredy z bursztynowymi narożnikami ramy | „Każde zdanie zawęża.” „Każda uwaga też.” | Każde zdanie zawęża. Każda uwaga też. | koda, wygaszenie |

## Pytania do trenera

1. Przesunięcie celu w beacie 04 (Twoje „sam buduj swoje rozumienie”): zostaje, czy cel ma stać w miejscu, a uwagi tylko domykają odległość?
2. Puenta: „Każde zdanie zawęża. Każda uwaga też.” czy „Mówisz jasno. Poprawiasz. Trafiasz.”?
3. Nazwa czwartej części: „cel” (zatwierdzone przez trenera 12:20).

## Uwagi i decyzje

| Data | Wersja | Beat | Uwaga trenera | Co zmieniono |
| --- | --- | --- | --- | --- |
| 2026-12-14 | 1 | całość | Pilot 90 s; prośba rośnie w jednym panelu z kubełkami i paskiem jakości (komentarze do talii v7) | Wersja 1: około 90 s, w talii v7 i v8 do czasu akceptacji wersji 2 |
| 2026-12-14 | 2 | całość | Animacje domyślnie 45 s, scenariusz przed renderem (decyzja trenera 20:11) | Skrót do 45 s: cięcia w dwóch beatach, próba 3 ze zdaniem o instrukcji, puenta w dwóch liniach z akcentem cyklu. `scena.py` jest jeszcze wersją 1; dostosuję go i zrobię podgląd 480p po akceptacji |
| 2026-12-15 | 2 | całość | Trener zatwierdził scenariusz („resztę zatwierdzam”) | Status „zaakceptowany”; `scena.py` przepisany na 45 s z beatami, tłem i siatką cyklu; podgląd 480p i plansza kadrów czekają na akceptację kadrów przed renderem 1080p |
| 2026-12-15 | 3 | całość | „Wywal ten klip z kosztem próby, lepiej dopracuj o zawężaniu odpowiedzi, daje dużo lepsze czucie o co chodzi w pracy z AI” (12:09) | Prośba z piątkowego pokazu zamiast „maila do zespołu”; cztery części prośby bez „kubełków” i bez paska jakości; zamiast „trzeciej próby” uwagi w tej samej rozmowie; nowy beat 04: cel przesuwa się, gdy widzisz wynik; puenta „Każde zdanie zawęża. Każda uwaga też.” Status „do akceptacji”; `scena.py` zostaje w wersji 2 do czasu akceptacji |
| 2026-12-15 | 3 | całość | Zmiana zlecona przez trenera (12:09: „lepiej dopracuj o zawężaniu odpowiedzi”; 12:20: „Przygotuj kolejną wersję prezentacji”, szkielet z tym klipem zaakceptowany) | Status „zaakceptowany” według ścieżki zmiany zleconej: wolno zrobić podgląd 480p. Dodatki ode mnie (przesuwający się cel w 04, puenta, uwagi w kolorze mięty) są w pytaniach do trenera przy planszy kadrów; render 1080p dopiero po akceptacji kadrów |
| 2026-12-15 | 3 | 02–05, całość | Bramki talii v11: krytyk narracji (klip pokazywał inną rozmowę niż pokaz na żywo i zdradzał puentę pokazu 3), krytyk wizualny (etykiety „odpowiedź” i „Twój mail” na kropkach i okręgu) | Te same cztery części i dwie uwagi co na przekładkach; legenda w lewym dolnym rogu zamiast etykiet przy kropkach; klip w talii po pokazie 3, jako podsumowanie; nowy podgląd 480p z kadrami |

## Render

```bash
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/00-dlaczego-nie-ai/animacje/pilot-przestrzen-odpowiedzi            # 480p + kadry beatów
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/00-dlaczego-nie-ai/animacje/pilot-przestrzen-odpowiedzi --final     # 1080p30
python .agents/skills/rezyser-animacji/scripts/muzyka_pod_klip.py <klip.mp4>                                                          # motyw cyklu pod klip
```

MP4 nie trafia do repo; ostatni render leży w plikach projektu `szkolenia-ai/animacje/00-kick-off/`.
