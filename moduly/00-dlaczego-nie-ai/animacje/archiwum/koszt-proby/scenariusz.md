# Scenariusz animacji: „Koszt próby”

| Pole | Wartość |
| --- | --- |
| Moduł | 00 |
| Slajd | `koszt` (po kubełkach, przed blokiem z mailem) |
| Klasa sceny | KosztProby |
| Długość docelowa | 45 s |
| Status | zaakceptowany |
| Wersja | 4 |
| Muzyka | motyw cyklu, forma krótka, −32 LUFS |

Status: `szkic` (piszę) → `do akceptacji` (trener czyta i komentuje) → `zaakceptowany` (wolno renderować) → `podgląd` (trener obejrzał kadry 480p i je przyjął) → `gotowy` (render 1080p z muzyką). Każda zmiana treści po akceptacji wraca do `do akceptacji` i podbija wersję.

## Jedna myśl

Po tej animacji uczestnik widzi, że z jednym zdaniem dostaje tort poprawny, ale nie swój, a z AI może najpierw „przymierzyć” tort w rozmowie i wyjść z gotową, precyzyjną treścią zamówienia.

Puenta na ekranie: obok treści zamówienia i obrazu dokładnie tego tortu: „Prompt to nie zaklęcie.” „To foremka.”

Czego klip nie pokazuje: prawdziwego okna czatu, nazw narzędzi ani czasu odpowiedzi konkretnego modelu (czasy są poglądowe).

## Beaty

Czas w formacie `m:ss–m:ss`. Tekst na ekranie w cudzysłowach „…”, każdy napis osobno. Narracja jest opcjonalna (prowadzący mówi na żywo albo milczy pod muzyką).

| ID | Czas | Obraz i ruch | Tekst na ekranie | Narracja (opcjonalna) | Muzyka |
| --- | --- | --- | --- | --- | --- |
| 01-hak | 0:00–0:04 | Lada cukierni (prosta linia, dwie sylwetki z kształtów: klientka po lewej, cukiernik po prawej). Nad klientką niebieski dymek | „Poproszę tort.” | Poproszę tort. | wstęp |
| 02-tydzien | 0:04–0:11 | Pod ladą rysuje się oś tygodnia (pon → sob), kropka jedzie do soboty. Nad cukiernikiem dwie chmurki myśli, jedna po drugiej | „Biszkopt chyba?” „Na ośmioro?” | Cukiernik nie pyta. Zgaduje. Cały tydzień. | motyw |
| 03-sobota | 0:11–0:19 | Sobota. Cukiernik z uśmiechem przesuwa po ladzie zwykły, jednopiętrowy tort z napisem „Sto lat”, nad nim dymek. Nad klientką chmurka, kolor koralu; jej sylwetka lekko opada | „Gotowe! Piękny, prawda?” „Ale… to nie ten.” | Cukiernik jest zadowolony. Zrobił dokładnie to, o co poproszono. Klientka nie. | motyw |
| 04-inaczej | 0:19–0:23 | Cukiernia odjeżdża w lewo i maleje. Na środku pisze się jedno zdanie | „A można inaczej.” | A można inaczej. | motyw |
| 05-przymiarka | 0:23–0:33 | Po lewej panel rozmowy: „Poproszę tort.” rośnie o cztery linie z etykietami kubełków, co około 2,5 s. Po prawej przymiarka tortu: cztery obrazy z generatora (trener, ChatGPT), każdy po swojej linii: goły biszkopt na dwa piętra → zielony krem → dinozaur i odciski łap → napis „Zosia 6”. Przy „bez orzechów” obraz się nie zmienia, nad nim pojawia się napis w koralu: zasady nie widać, a są w zamówieniu. Pod obrazem podpis „obrazy z generatora AI”. Pasek jakości od czerwieni do zieleni | „2 piętra, 12 osób, zielony krem” „6-latka, kocha dinozaury” „bez orzechów” „sobota 10:00, „Zosia 6”” „obrazy z generatora AI” | Z AI przymierzasz tort, zanim ktokolwiek go upiecze. Dopisujesz, poprawiasz, patrzysz. | motyw |
| 06-zamowienie | 0:33–0:39 | Panel rozmowy zamienia się w jasną kartkę zamówienia (kartka cyklu) po lewej. Ostatnia przymiarka przesuwa się na prawo i rośnie: obraz gotowego tortu dokładnie według kartki (patrz „Obraz tortu”), pod nim podpis „obraz z generatora AI” | Kartka: „Tort urodzinowy dla Zosi (6 lat)” „2 piętra, 12 porcji” „zielony krem, dinozaur na górze” „napis „Zosia 6”” „bez orzechów (alergia gościa)” „odbiór: sobota 10:00” | Na koniec AI pisze gotowe zamówienie. Cukiernik nie musi zgadywać. | koda |
| 07-puenta | 0:39–0:45 | Kartka i obraz zostają, lekko przygasają i przesuwają się w górę. Pod nimi dwie linie: pierwsza w Inter, druga kursywą kredą z bursztynowymi narożnikami ramy | „Prompt to nie zaklęcie.” „To foremka.” | Prompt to nie zaklęcie. To foremka. | koda, wygaszenie |

## Obraz tortu

Wybrana droga 1 (trener, 15.12.2026): cztery przymiarki z ChatGPT na jednej planszy 2×2, pocięte na `tort-etap-1.jpg` … `tort-etap-4.jpg` (720×480). Wyjątek od D7 dla obrazów z generatora pokazanych jako wynik pracy z AI: [docs/kryteria-jakosci.md](../../../../docs/kryteria-jakosci.md#d-dowody-i-źródła), wpis w `materialy/grafiki.yaml`. Poniżej opis obu dróg z wersji 3:

1. **Obraz z generatora obrazów (zalecana, pasuje do opowieści):** trener wkleja treść zamówienia z beatu 06 do generatora obrazów (np. ChatGPT) i zapisuje wynik jako `tort-zosi.png` obok sceny. Scena wstawia go w beacie 06. W klipie to uczciwe: pokazujemy, że AI pomaga przymierzyć tort. Podpis w rogu: „obraz z generatora AI”. Prompt do skopiowania:

   ```
   Zdjęcie produktowe tortu urodzinowego na białym stojaku, jasne tło, światło dzienne, realistycznie.
   Tort dwupiętrowy, dla 12 osób, pokryty zielonym kremem.
   Na górze figurka uśmiechniętego zielonego dinozaura (triceratops), na bokach odciski łap z ciemniejszego kremu.
   Na dolnym piętrze napis białym lukrem: „Zosia 6”.
   Bez orzechów i bez posypki orzechowej. Bez ludzi, bez tekstu poza napisem, bez logo.
   ```

2. **Ilustracja w Manim (zapas):** ten sam tort narysowany prostymi kształtami w palecie cyklu, jak szkic z beatu 05, tylko pełny. Spójny ze stylem, ale mniej „apetyczny”.

## Uwagi i decyzje

| Data | Wersja | Beat | Uwaga trenera | Co zmieniono |
| --- | --- | --- | --- | --- |
| 2026-12-14 | 1 | całość | Klip 90 s z myślami cukiernika i prośbą rosnącą o kubełki (komentarze do talii v7) | Wersja 1: około 93 s, w talii v7 i v8 do czasu akceptacji wersji 2 |
| 2026-12-14 | 2 | całość | Animacje domyślnie 45 s, scenariusz przed renderem (decyzja trenera 20:11) | Skrót do 45 s: trzy chmurki zamiast pięciu, sobota w jednym beacie, porównanie w jednym zdaniu, puenta w dwóch liniach z akcentem cyklu (kursywa i narożniki ramy). `scena.py` jest jeszcze wersją 1; dostosuję go i zrobię podgląd 480p po akceptacji |
| 2026-12-15 | 3 | 03, 05–07 | Cukiernik zadowolony oddaje tort, klientka rozczarowana; „a można inaczej”: z AI prototypujesz tort i przygotowujesz precyzyjną treść zamówienia; puenta obok treści zamówienia i grafiki dokładnie takiego tortu | Sobota z zadowolonym cukiernikiem i chmurką „Ale… to nie ten.”; nowe beaty 04-inaczej, 05-przymiarka (szkic tortu zmienia się z każdą linią), 06-zamowienie (kartka i obraz tortu); puenta pod kartką i obrazem. Sekcja „Obraz tortu” z promptem do generatora |

## Render

```bash
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/00-dlaczego-nie-ai/animacje/koszt-proby            # 480p + kadry beatów
python .agents/skills/rezyser-animacji/scripts/podglad.py moduly/00-dlaczego-nie-ai/animacje/koszt-proby --final     # 1080p30
python .agents/skills/rezyser-animacji/scripts/muzyka_pod_klip.py <klip.mp4>                                          # motyw cyklu pod klip
```

MP4 nie trafia do repo; ostatni render leży w plikach projektu `szkolenia-ai/animacje/00-kick-off/`.
| 2026-12-15 | 4 | 05, 06 | Trener przysłał planszę z czterema etapami tortu z ChatGPT (goły biszkopt, zielony krem, dinozaur i łapy, „Zosia 6”): „Obrazy do pierwszej animacji”. Tort ma się dopracowywać krok po kroku | Beat 05: zamiast szkicu z kształtów cztery przymiarki z generatora, każda po swojej linii prośby; kolejność linii w tym klipie: forma, kontekst, zasady, oczekiwanie (tak rośnie tort; pytanie do trenera przy kadrach); przy zasadach obraz bez zmian i napis „bez orzechów”. Beat 06: ostatnia przymiarka jako obraz gotowego tortu, podpis „obraz z generatora AI”. Status zostaje „zaakceptowany”, bo zmianę zlecił trener; kadry 480p do jego akceptacji przed 1080p |
