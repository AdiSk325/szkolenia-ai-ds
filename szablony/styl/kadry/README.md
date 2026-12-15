# Wzorce kadrów

Dziesięć zaprojektowanych kadrów, z których składa się każda talia HTML cyklu. Agent i trener nie projektują kadru od zera: biorą wzorzec typu z planu slajdów i wymieniają treść. Styl i akcent cyklu: [docs/styl-wizualny.md](../../../docs/styl-wizualny.md); właściciel: skill `identyfikacja-wizualna`; składanie talii: skill `skladacz-talii`.

![Galeria wzorców](galeria.jpg)

| Plik | Typ kadru (katalog) | Kiedy | Akcent |
| --- | --- | --- | --- |
| [01-scena](slides/01-scena.html) | scena | hak, nazwanie problemu: jedno zdanie w dymku | – |
| [02-pytanie](slides/02-pytanie.html) | pytanie | pytanie do sali, odpowiedź na czat | kursywa na cytowanych słowach |
| [03-zdjecie](slides/03-zdjecie.html) | zdjęcie (scena, historia, klamra) | zdjęcie żyje po jednej stronie, tekst na gradiencie | podpis autora w rogu |
| [04-cytat](slides/04-cytat.html) | cytat | najwyżej raz na szkolenie | cała wypowiedź kursywą |
| [05-os-czasu](slides/05-os-czasu.html) | historia | wydarzenia w datach, odsłony na klik | ostatni punkt w bursztynie |
| [06-przed-i-po](slides/06-przed-i-po.html) | przed i po | dwie wersje tej samej rzeczy | kursywa na tym, co się zmieniło |
| [07-liczba](slides/07-liczba.html) | liczba | jedna liczba z historii badania | siatka, rama wokół liczby |
| [08-schemat](slides/08-schemat.html) | schemat odsłaniany | model, framework | siatka, rama na elemencie z puenty |
| [09-kartka](slides/09-kartka.html) | na wynos | teza, karta, wzór do skopiowania; najwyżej raz na akt | jasny kadr, rama na ostatnim pytaniu |
| [10-kroki](slides/10-kroki.html) | ćwiczenie | kroki uczestnika, bez czasu (S7) | numery kursywą |

Animacja ma swój kadr: plakat i klip na cały slajd (`padding:0`), patrz talia v8 kick-offu. Wynik sali, narzędzie i mapa korzystają z tych samych klas (`.para`, `.os`, `.siatka`); przykład mapy: slajd `wedka` w talii v8.

Galerię odświeżasz po każdej zmianie (polecenie w skillu `identyfikacja-wizualna`). Zdjęcie przykładowe: Ulysse Pointcheval, Unsplash (licencja Unsplash).
