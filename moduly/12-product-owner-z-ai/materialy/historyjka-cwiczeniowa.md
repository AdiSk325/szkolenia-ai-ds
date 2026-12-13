# Historyjka ćwiczeniowa i checklista (dane syntetyczne)

Produkt jest wymyślony: aplikacja „Grafik” do planowania dyżurów w małych zespołach.

## Historyjka

> Jako kierownik zmiany chcę wymieniać się dyżurami z innymi, żeby nie dzwonić do wszystkich.

Kontekst, który PO zna: dyżury mają godziny od–do; wymiana wymaga zgody drugiej osoby; kierownik zespołu zatwierdza wymiany w weekendy; aplikacja wysyła powiadomienia w telefonie.

## Checklista przed refinementem

1. Każde kryterium akceptacji ma formę „zakładając…, gdy…, wtedy…”.
2. Każde kryterium da się sprawdzić testem albo pokazem.
3. Są przypadki brzegowe: odmowa, brak odpowiedzi, konflikt godzin.
4. Nic nie zostało dopisane bez podstawy w kontekście (zaznacz, co jest założeniem).
5. Historyjka mieści się w jednym sprincie albo wiadomo, jak ją podzielić.

## Klucz

Kryteria referencyjne:

- Zakładając, że mam dyżur w piątek, gdy proponuję wymianę osobie z wolnym piątkiem, wtedy ta osoba dostaje powiadomienie z prośbą.
- Zakładając, że druga osoba przyjęła prośbę w dzień roboczy, gdy obie strony potwierdzą, wtedy grafik zmienia się od razu.
- Zakładając, że wymiana dotyczy weekendu, gdy obie strony potwierdzą, wtedy wymiana czeka na zgodę kierownika zespołu.
- Zakładając, że druga osoba odmówi albo nie odpowie w ustalonym czasie, gdy minie ten czas, wtedy proponujący dostaje informację.
- Zakładając, że wymiana tworzy konflikt godzin, gdy ktoś ją proponuje, wtedy aplikacja ją blokuje i mówi dlaczego.

Typowe dopiski AI bez podstawy: limit wymian w miesiącu, wymiana „na pół dyżuru”, powiadomienia mailowe, rola działu kadr. Każdy to pytanie do zespołu, nie gotowe kryterium. „Ustalony czas” odpowiedzi to otwarte pytanie także w kluczu.
