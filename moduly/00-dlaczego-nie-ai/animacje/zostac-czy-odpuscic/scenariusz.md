# Scenariusz animacji: „Zostać czy odpuścić”

| Pole | Wartość |
| --- | --- |
| Moduł | 00 |
| Slajd | `zostac` (po ćwiczeniu, przed kadrem „Gdzie zostaję, gdzie odpuszczam”) |
| Klasa sceny | ZostacCzyOdpuscic |
| Długość docelowa | 45 s |
| Status | zaakceptowany |
| Wersja | 2 |
| Muzyka | motyw cyklu, forma krótka, −32 LUFS |

Status: `szkic` (piszę) → `do akceptacji` (trener czyta i komentuje) → `zaakceptowany` (wolno renderować) → `podgląd` (trener obejrzał kadry 480p i je przyjął) → `gotowy` (render 1080p z muzyką). Każda zmiana treści po akceptacji wraca do `do akceptacji` i podbija wersję.

## Jedna myśl

Po tej animacji uczestnik ocenia zadanie dwoma pytaniami (jak łatwo sprawdzę wynik, ile kosztuje błąd) zamiast pytać, czy AI jest dobre, i wie, że lepsze sprawdzanie przesuwa zadanie w stronę „zostań”.

Puenta na ekranie: „Nie pytaj, czy AI jest dobre.” „Pytaj, czy umiesz sprawdzić wynik.”

Czego klip nie pokazuje: położenia zadań jako faktu (mapa jest poglądowa; sala może przesuwać zadania po swojemu).

## Beaty

Czas w formacie `m:ss–m:ss`. Tekst na ekranie w cudzysłowach „…”, każdy napis osobno. Narracja jest opcjonalna (prowadzący mówi na żywo albo milczy pod muzyką).

| ID | Czas | Obraz i ruch | Tekst na ekranie | Narracja (opcjonalna) | Muzyka |
| --- | --- | --- | --- | --- | --- |
| 01-hak | 0:00–0:04 | Pusty kadr, pytanie pisane na środku, potem przekreślone cienką koralową linią | „Czy AI jest dobre?” | Czy AI jest dobre? To złe pytanie. | wstęp |
| 02-osie | 0:04–0:12 | Na siatce kropek cyklu rysują się dwie osie; podpisy pojawiają się przy końcach osi, z dala od siebie (pozioma pod osią po prawej, pionowa nad osią po lewej). Prawy dolny róg zabarwia się miętą, lewy górny koralem | „łatwo sprawdzić →” „↑ drogi błąd” „zostań” „odpuść” | Dwa lepsze pytania: jak łatwo sprawdzę wynik i ile kosztuje błąd. | motyw |
| 03-zadania | 0:12–0:27 | Cztery zadania wpadają na mapę po kolei, co około 3,5 s, każde jako kropka z podpisem odsuniętym od sąsiadów: dwa w mięcie, jedno w środku, jedno w koralu | „mail do zespołu” „notatka ze spotkania” „liczby do raportu” „decyzja o człowieku” | Mail i notatkę sprawdzisz w minutę. Liczby: drogi błąd, ale masz arkusz. Decyzja o człowieku: tu AI nie jest Twoim narzędziem. | motyw |
| 04-lean | 0:27–0:37 | W prawym górnym rogu pojawia się bursztynowa gwiazda z podpisem; potem kropka „liczby do raportu” przesuwa się w prawo wzdłuż strzałki | „dowód sprawdzony programem” „lepsze sprawdzanie → w prawo” | Pamiętacie dowód, którego nikt nie przeczytał? Został, bo sprawdzała go maszyna. Lepsze sprawdzanie przesuwa zadanie w prawo. | koda |
| 05-puenta | 0:37–0:45 | Pusty kadr. Pierwsza linia w Inter, druga kursywą w kolorze kredy z bursztynowymi narożnikami ramy | „Nie pytaj, czy AI jest dobre.” „Pytaj, czy umiesz sprawdzić wynik.” | Nie pytaj, czy AI jest dobre. Pytaj, czy umiesz sprawdzić wynik. | koda, wygaszenie |

## Pytania do trenera

1. Cztery zadania na mapie zamiast sześciu (wypadły agenda, skrót dokumentu i trudna rozmowa; notatka ze spotkania doszła, bo jest w bloku z mailem). Pasuje?
2. Gwiazda „dowód sprawdzony programem” zostaje jako most do Riemanna, czy w 45 s wolisz tylko strzałkę?

## Uwagi i decyzje

| Data | Wersja | Beat | Uwaga trenera | Co zmieniono |
| --- | --- | --- | --- | --- |
| 2026-12-13 | 1 | całość | Klip około 90 s do kadru „Gdzie zostaję, gdzie odpuszczam” | Wersja 1, w talii v7 i v8 do czasu akceptacji wersji 2 |
| 2026-12-14 | 2 | całość | Animacje domyślnie 45 s, scenariusz przed renderem (decyzja trenera 20:11) | Skrót do 45 s: cztery zadania, gwiazda i strzałka w jednym beacie, puenta z akcentem cyklu. Podpisy osi i zadań rozsunięte, bo w wersji 1 „pomysły na nazwę” nachodziły na „mail do zespołu”. `scena.py` jest jeszcze wersją 1; dostosuję go i zrobię podgląd 480p po akceptacji |
| 2026-12-15 | 2 | całość | Trener zatwierdził scenariusz („resztę zatwierdzam”) | Status „zaakceptowany”; `scena.py` przepisany na 45 s z beatami, tłem i siatką cyklu; podgląd 480p i plansza kadrów czekają na akceptację kadrów przed renderem 1080p |

## Render

```bash
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/00-dlaczego-nie-ai/animacje/zostac-czy-odpuscic            # 480p + kadry beatów
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/00-dlaczego-nie-ai/animacje/zostac-czy-odpuscic --final     # 1080p30
python .agents/skills/rezyser-animacji/scripts/muzyka_pod_klip.py <klip.mp4>                                                  # motyw cyklu pod klip
```

MP4 nie trafia do repo; ostatni render leży w plikach projektu `szkolenia-ai/animacje/00-kick-off/`.
