# Źródła grafik

Gdzie szukać, na jakiej licencji jest to, co znajdziesz, i co z tego działa z piaskownicy chmurowej. Licencje szczegółowo: [licencje.md](licencje.md).

## Mapa źródeł

| Źródło | Co tam jest dobre | Licencje | Jak szukać | Uwagi |
| --- | --- | --- | --- | --- |
| Wikimedia Commons (commons.wikimedia.org) | ludzie z nazwiskiem, historia, nauka, miejsca, przedmioty codzienne, dzieła z domeny publicznej | CC0, PD, CC BY, CC BY-SA (każdy plik osobno) | wyszukiwarka z filtrem plików albo API `w/api.php?action=query&generator=search&gsrnamespace=6&prop=imageinfo&iiprop=url\|extmetadata` | licencja i autor w `extmetadata` (`LicenseShortName`, `Artist`); obrazy „wyróżnione” i „jakościowe” to dobra pierwsza półka |
| Openverse (openverse.org) | jedna wyszukiwarka po Commons, Flickr CC, muzeach | CC i PD, filtr licencji komercyjnej i do modyfikacji | `api.openverse.org/v1/images/?q=…&license_type=commercial,modification` | pole `attribution` daje gotowy podpis; zawsze otwórz stronę źródłową (`foreign_landing_url`) |
| Pexels (pexels.com) | jedzenie, biuro bez sztuczności, dłonie, przedmioty, pętle wideo | licencja Pexels | wyszukiwarka; API z kluczem | strona zdjęcia podaje autora, datę, aparat; podpis niewymagany |
| Unsplash (unsplash.com) | jedzenie, światło, tekstury, miejsca, ilustracje | licencja Unsplash; **Unsplash+ jest płatny** | **konektor Unsplash** (`search_photos` z `plus: "none"`, `download_asset`), bez konektora wyszukiwarka | `premium: true`, kłódka przy pobieraniu albo napis „Unsplash+ License” = odrzuć; zasady w SKILL.md |
| Otwarte zbiory muzeów (Metropolitan Museum Open Access, Art Institute of Chicago, Rijksmuseum, National Gallery of Art, Biblioteka Narodowa Polona) | barok i dawne malarstwo jako podstawa mema i klamry, ryciny naukowe, mapy | CC0 albo domena publiczna (znacznik przy obiekcie) | wyszukiwarka zbioru z filtrem „open access” / „public domain” | dobrze pasuje do barokowego motywu muzycznego cyklu; sprawdź znacznik przy każdym obiekcie |
| NASA (images.nasa.gov) | kosmos, Ziemia, skala | zwykle domena publiczna USA | wyszukiwarka i API `images-api.nasa.gov/search` | bez logo NASA na kadrze; zdjęcia astronautów to osoby z nazwiskiem |
| Biblioteka Kongresu, archiwa narodowe | historia techniki, dawne biura, komputery | często domena publiczna, „no known restrictions” | wyszukiwarka z filtrem | „no known restrictions” zapisz dosłownie z datą |
| Zestawy ikon (Tabler, Lucide, Phosphor, przez npm) | pojedynczy znak w kadrze | MIT, ISC | `npm pack <pakiet>` | styl cyklu woli nasze kształty; ikona tylko jako znak, w kolorze palety |

Nie używamy: Pixabay (licencja własna, zmienia się i dużo obrazów z generatorów), serwisów z GIF-ami (Giphy, Tenor), Freepik i podobnych (wymagają podpisu albo konta płatnego), Pinterest i wyników Grafiki Google (to nie są źródła, tylko kopie).

## Zapytania, które działają

- Po angielsku, rzeczownik plus cecha kadru: `two tier cake close up`, `office desk morning light`, `handwritten notes meeting`, `baroque painting astonished`.
- Wyklucz stock: dopisz `-illustration -vector -3d -ai` tam, gdzie wyszukiwarka to rozumie.
- Commons: szukaj w kategoriach („Category:Cakes”, „Category:Quality images of food”), nie tylko po słowach.
- Openverse: `license_type=commercial,modification`, żeby od razu odciąć NC i ND.
- Podstawa mema: emocja plus epoka, np. `portrait surprised 17th century public domain`.

## Co działa z piaskownicy

Stan sprawdzony 14.12.2026 w chmurowej piaskownicy projektu (pobieranie przez `curl` i przez narzędzia wyszukiwania asystenta).

| Co | Wynik |
| --- | --- |
| Pobieranie plików (`curl`) z commons.wikimedia.org, upload.wikimedia.org, api.openverse.org, images.pexels.com, images.unsplash.com, pixabay.com, images-api.nasa.gov, metmuseum.org, api.artic.edu, rijksmuseum.nl, loc.gov, europeana.eu, archive.org, flickr.com, giphy.com, jsdelivr, unpkg | zablokowane przez proxy środowiska |
| `curl` do registry.npmjs.org i raw.githubusercontent.com | działa: zestawy ikon (MIT, ISC) da się pobrać |
| Wyszukiwarka asystenta (WebSearch) z `allowed_domains` = pexels.com, unsplash.com, commons.wikimedia.org, openverse.org | działa, zwraca strony zdjęć |
| Odczyt strony zdjęcia (WebFetch) na pexels.com i unsplash.com | działa: autor, data, wymiary, licencja, adres pliku |
| Konektor Unsplash (podłączony 14.12.2026) | działa: wyszukiwanie z filtrem `plus`, metadane, `download_asset` |
| Miniatury Unsplash z `urls.small_s3` (s3.us-west-2.amazonaws.com, około 400 px) przez `curl` | działa: można obejrzeć kandydata przed oceną; pełny rozmiar z S3 zablokowany (403) |
| Odczyt strony pliku na commons.wikimedia.org i API Openverse (WebFetch) | nie działa (błąd strony) |

Wniosek: w piaskownicy szukasz, czytasz metadane i budujesz kontaktówkę (miniatury ładuje przeglądarka trenera, nie piaskownica). Plik pobiera się w jednym z trzech miejsc:

1. Na komputerze trenera: `python .agents/skills/dobor-grafik/scripts/grafiki.py pobierz …` (tylko Python, bez kluczy API).
2. Zdalną sesją na komputerze trenera, z tym samym poleceniem.
3. W piaskownicy, jeśli trener doda do ustawień sieci środowiska hosty: `upload.wikimedia.org`, `commons.wikimedia.org`, `api.openverse.org`, `images.pexels.com`, `images.unsplash.com`, `images-api.nasa.gov`, `images.metmuseum.org`.

Jeśli stan się zmieni, popraw tę tabelę z datą.
