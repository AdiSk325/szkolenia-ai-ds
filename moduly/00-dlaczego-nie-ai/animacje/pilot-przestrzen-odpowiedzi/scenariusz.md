# Scenariusz: „Przestrzeń odpowiedzi” (około 90 s)

Prowadzący mówi na żywo albo nagrywa lektora. Około 150 słów, spokojne tempo z pauzami. Czasy są przybliżone; po nagraniu dopasuj `self.wait(...)` w `scena.py`.

| Czas | Obraz | Narracja |
| --- | --- | --- |
| 0:00–0:10 | Na środku pisze się „Napisz maila do zespołu.”, pod spodem pytanie | „Napisz maila do zespołu.” Jedno zdanie. Proste. Ile jest na nie dobrych odpowiedzi? |
| 0:10–0:23 | Prośba odjeżdża w róg, po prawej wyrasta chmura kropek; pojawia się bursztynowa gwiazda | Setki. Każda kropka to mail, który model mógłby napisać. Wszystkie poprawne, wszystkie „jakieś”. A gdzieś tu jest ten jeden, którego naprawdę potrzebujesz. |
| 0:23–0:33 | Znacznik „1” w gęstym środku chmury, przerywana linia do gwiazdy | Pierwsza próba trafia zwykle tu, w środek. W przeciętną. Poprawny mail, tylko nie Twój. I w tym miejscu większość z nas mówi: „to nie dla mnie”. |
| 0:33–0:43 | Panel prośby dostaje linię oznaczoną „kontekst”, pionowe cięcie, część kropek gaśnie, licznik spada, pasek „czy AI wie, czego chcesz?” rusza z czerwieni | Dopisz kontekst: dla kogo to jest i po co. Część możliwości znika. |
| 0:43–0:57 | Linia „forma”, poziome cięcie, pasek żółknie; znacznik „2” bliżej gwiazdy | Dodaj formę: trzy punkty, najwyżej sto dwadzieścia słów. Druga próba jest już bliżej. |
| 0:57–1:05 | Linia „zasady”, ukośne cięcie | Zasady: bez żargonu, a jeśli nie zna daty, niech nie zgaduje. |
| 1:05–1:12 | Linia „oczekiwanie”, okrąg wokół gwiazdy, zostaje garstka kropek, pasek zielony | I oczekiwanie: po przeczytaniu każdy w zespole wie, co robi w piątek. |
| 1:12–1:22 | Znacznik „3” tuż przy gwieździe; pod panelem „prośba = instrukcja dla wykonawcy” | Trzecia próba. Nie dlatego, że model nagle zmądrzał. Dlatego, że napisałeś mu instrukcję: każda linia w swoim kubełku. |
| 1:22–1:30 | Pusty kadr: „Trzecia próba to nie upór.”, „To dopisywanie instrukcji.”, „Dziś dla czatu. Jutro dla agenta.” | (pauza) Trzecia próba to nie upór. To dopisywanie instrukcji. Dziś dla czatu, jutro dla agenta. |

Zmiana 14.12.2026: zamiast osobnych kart prośba rośnie w jednym panelu (`PanelProsby` z `szablony/styl/komponenty_manim.py`), każda linia ma etykietę kubełka, a pasek `PasekJakosci` idzie od czerwieni do zieleni. Ten sam wzorzec ma animacja „Koszt próby”. Przekaz obu: pisanie prompta to budowanie instrukcji dla wykonawcy, także dla agenta.
