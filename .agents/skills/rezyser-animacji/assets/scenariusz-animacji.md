# Scenariusz animacji: „Tytuł”

| Pole | Wartość |
| --- | --- |
| Moduł | NN |
| Slajd | nazwa slajdu w talii, pod którym leci klip |
| Klasa sceny | NazwaSceny |
| Długość docelowa | 45 s |
| Status | szkic |
| Wersja | 1 |
| Muzyka | motyw cyklu, forma krótka, −32 LUFS |

Status: `szkic` (piszę) → `do akceptacji` (trener czyta i komentuje) → `zaakceptowany` (wolno renderować) → `podgląd` (trener obejrzał kadry 480p i je przyjął) → `gotowy` (render 1080p z muzyką). Każda zmiana treści po akceptacji wraca do `do akceptacji` i podbija wersję.

## Jedna myśl

Po tej animacji uczestnik … (jedno zdanie; to, czego nie da się tak dobrze powiedzieć słowami).

Puenta na ekranie: „…”

Czego klip nie pokazuje: …

## Beaty

Czas w formacie `m:ss–m:ss`. Tekst na ekranie w cudzysłowach „…”, każdy napis osobno. Narracja jest opcjonalna (prowadzący mówi na żywo albo milczy pod muzyką).

| ID | Czas | Obraz i ruch | Tekst na ekranie | Narracja (opcjonalna) | Muzyka |
| --- | --- | --- | --- | --- | --- |
| 01-hak | 0:00–0:05 | Pusty kadr, jedno zdanie pisane litera po literze | „…” | … | wstęp |
| 02-… | 0:05–0:15 | … | „…” | … | motyw |
| 03-… | 0:15–0:30 | … | „…” | … | motyw |
| 04-… | 0:30–0:38 | … | „…” | … | koda |
| 05-puenta | 0:38–0:45 | Pusty kadr, dwie linie puenty | „…” „…” | … | koda, wygaszenie |

## Pytania do trenera

1. …

## Uwagi i decyzje

| Data | Wersja | Beat | Uwaga trenera | Co zmieniono |
| --- | --- | --- | --- | --- |
| RRRR-MM-DD | 1 | 03-… | … | … |

## Render

```bash
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/NN-x/animacje/slug            # 480p + kadry beatów
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/NN-x/animacje/slug --tylko 03-…  # jeden beat
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/NN-x/animacje/slug --final     # 1080p30
python .agents/skills/rezyser-animacji/scripts/muzyka_pod_klip.py <klip.mp4>                   # motyw cyklu pod klip
```

MP4 nie trafia do repo; ostatni render leży w plikach projektu `szkolenia-ai/animacje/NN-…/`.
