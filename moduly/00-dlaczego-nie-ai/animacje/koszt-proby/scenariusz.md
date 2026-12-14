# Scenariusz: „Koszt próby” (około 93 s)

Do slajdu „Cukiernik pokaże Ci tort w sobotę”. Prowadzący mówi na żywo albo milczy, a pod animacją gra motyw cyklu. Schemat poglądowy: czasy i myśli cukiernika są wymyślone dla przykładu.

Przekaz: prośba to instrukcja dla wykonawcy; dobry prompt jak foremka wyznacza brzegi tego, co ma być zrobione. U cukiernika dopisujesz ją raz w tygodniu, przy AI co kilkanaście sekund.

| Czas | Obraz | Narracja (opcjonalna) |
| --- | --- | --- |
| 0:00–0:06 | „Ile kosztuje poprawka?” | Ile kosztuje poprawka? |
| 0:06–0:12 | Oś tygodnia, dymek „Poproszę tort.” w poniedziałek | W poniedziałek zamawiam tort. Jednym zdaniem. |
| 0:12–0:36 | Kropka „cukiernik zgaduje” jedzie przez tydzień; co około 5 s nowa chmurka myśli: „Jaki tort? Biszkopt chyba.”, „Dla ilu osób? Weźmy na ośmioro.”, „Napis? Może „Sto lat”.”, „Orzechy pasują do wszystkiego.”, „Dinozaury? Nikt nie mówił.” | Cukiernik nie pyta. Zgaduje. Cały tydzień. |
| 0:36–0:46 | Sobota: tort i koralowe błędy „na ośmioro, a gości dwanaścioro”, „orzechy w kremie”, „żadnego dinozaura”, „sobota: na poprawkę za późno” | W sobotę odbieram. Na poprawkę za późno. |
| 0:46–0:78 | „AI: ta sama prośba, dopisywana w minutę”. Panel prośby zaczyna od „Poproszę tort.” i rośnie o cztery linie oznaczone kubełkami: kontekst, forma, zasady, oczekiwanie. Pasek jakości idzie od czerwieni przez żółć do zieleni, licznik 15/30/45/60 s, szkic tortu dostaje dinozaura, drugie piętro, „bez orzechów”, „Zosia 6”. Moje dymki: „Dorysuj dinozaura.”, „Wyżej, dwa piętra.” | Przy AI dopisuję prośbę na bieżąco. Kontekst, forma, zasady, oczekiwanie. Każda linia to część instrukcji. |
| 0:78–0:86 | „prośba = instrukcja dla wykonawcy”, „cukiernia: jedna próba na tydzień · AI: poprawka co kilkanaście sekund” | Tam jedna próba na tydzień. Tu poprawka co kilkanaście sekund. |
| 0:86–0:93 | Puenta: „Prompt to nie zaklęcie.”, „To foremka.”, „Wyznacza brzegi: AI zrobi to, co w środku, i nic poza nimi.” | Prompt to nie zaklęcie. To foremka: wyznacza brzegi tego, co ma być zrobione. Taką samą foremkę dostaje potem agent. |

Render: `manim -qh scena.py KosztProby` (obraz `tort.jpg` obok sceny pochodzi z `materialy/obrazy/`). MP4 i wersja z muzyką leżą w plikach projektu, nie w repo.
