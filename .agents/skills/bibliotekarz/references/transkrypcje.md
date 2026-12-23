# Skąd wziąć transkrypcję

Kolejność od najpewniejszej. Stan sprawdzony 2026-12-23.

| Krok | Sposób | Co daje | Na co uważać |
| --- | --- | --- | --- |
| 1 | Transkrypcja od autora: strona odcinka, repozytorium na GitHubie, strona konferencji | Pełny tekst, często z minutami | Sprawdź, czy to transkrypcja, a nie notatki z odcinka |
| 2 | Ten sam odcinek w innym miejscu: blog gościa, strona podcastu, newsletter | Czasem pełny tekst, którego nie ma przy filmie | Upewnij się, że to ta sama rozmowa: data, długość, gość |
| 3 | Napisy YouTube w przeglądarce Claude na komputerze trenera | Napisy całego filmu | Wymaga podłączonego komputera. Film odtwórz bez dźwięku z prędkością 2x i zbieraj wyświetlane napisy. Tak powstały karty ArjanCodes |
| 4 | Plik z napisami albo tekst wklejony przez trenera | Pełny tekst | Poproś o to raz, tylko dla źródła, na którym stoi materiał |
| 5 | Odczyt strony przez narzędzie | Tylko streszczenie | To nie jest transkrypcja. Bez cytatów i bez wpisów do banku |

## Znane miejsca

- **Talk Python To Me:** pełne transkrypcje z minutami w repozytorium [talk-python-transcripts](https://github.com/mikeckennedy/talk-python-transcripts). Pliki `.txt` i `.vtt`, bez podpisanych rozmówców. W grudniu 2026 sięgały odcinka 548.
- **MLOps Community:** część stron odcinków ma transkrypcję pod opisem.
- **Vanishing Gradients (Hugo Bowne-Anderson):** rozbudowane notatki z minutami. To nie transkrypcja, ale wskazuje, które fragmenty czytać.

Dopisz tu każde nowe miejsce, które zadziałało, razem z datą.

## Co nie działa z chmury

- Strony filmów na YouTube żądają zalogowania i potwierdzenia, że nie jest się robotem. Nie próbuj tego obchodzić.
- Część stron podcastów jest zablokowana w ustawieniach sieci środowiska. Najpierw sprawdź kroki 1 i 2, dopiero potem poproś trenera o dopuszczenie konkretnego adresu.

## Pobieranie

Pobieraj pojedyncze pliki, nie całe repozytoria:

```bash
curl -sfO "https://raw.githubusercontent.com/mikeckennedy/talk-python-transcripts/master/transcripts/517-agentic-ai.txt"
```

Nazwa pliku to numer i skrót tytułu odcinka. Jeśli jej nie znasz, przejrzyj listę plików w repozytorium na GitHubie.
