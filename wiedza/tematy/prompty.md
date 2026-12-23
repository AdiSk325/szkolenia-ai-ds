# Temat: jak pisać i poprawiać prompty

Stan na 23 grudnia 2026. Podstawa: 20 kart źródeł. Strona zasila pilotażowe pytanie „Jak w praktyce napisać dobrego prompta i co to znaczy go poprawiać?”.

## W trzech zdaniach

Dobry prompt to jasno opisane wymagania, a nie magiczna formuła. Poprawianie to szukanie brakującego wymagania, a nie dopisywanie ozdobników. Gdy rozmowa się rozjeżdża, lepiej zebrać ustalenia w jedno polecenie i zacząć od nowa, niż ciągnąć ją dalej.

## Co wiemy

| Teza | Źródła | Pewność |
| --- | --- | --- |
| Najwięcej daje jasne sformułowanie wymagań. Trening wymagań dał około 20 punktów na 100 (z 22 do 41), zwykły kurs promptowania około 1 punkt | [ma-2025-wymagania-rope](../zrodla/ma-2025-wymagania-rope.md); kierunek zgodny z [liu-2026-rozminiecie-intencji](../zrodla/liu-2026-rozminiecie-intencji.md) | Średnia: liczby z jednego źródła, 30 osób |
| Dostawcy zgadzają się co do części prośby: cel, kontekst, oczekiwany wynik. Czwarta część to źródła (Microsoft) albo granice (OpenAI) | [microsoft-prompty-copilot](../zrodla/microsoft-prompty-copilot.md), [openai-prompting-chatgpt](../zrodla/openai-prompting-chatgpt.md) | Wysoka jako opis zaleceń |
| Nie każda prośba potrzebuje wszystkich części. Wymagany jest tylko cel | [microsoft-prompty-copilot](../zrodla/microsoft-prompty-copilot.md), [openai-prompting-chatgpt](../zrodla/openai-prompting-chatgpt.md), [anthropic-2025-najlepsze-praktyki](../zrodla/anthropic-2025-najlepsze-praktyki.md) | Wysoka jako opis zaleceń |
| Chwyty takie jak groźby, napiwki i uprzejmość nie działają w sposób, na którym można polegać | [meincke-2025-grozby-i-napiwki](../zrodla/meincke-2025-grozby-i-napiwki.md), [meincke-2025-prompt-zalezny](../zrodla/meincke-2025-prompt-zalezny.md) | Średnia: jeden zespół, testy akademickie |
| „Myśl krok po kroku” niewiele daje modelom, które same rozumują, a wydłuża odpowiedź | [meincke-2025-krok-po-kroku](../zrodla/meincke-2025-krok-po-kroku.md) | Średnia: jedno źródło |
| Początkujący poprawiają na wyczucie i oceniają prompt po jednej próbie | [zamfirescu-2023-johnny](../zrodla/zamfirescu-2023-johnny.md) | Średnia: jedno źródło, 10 osób |
| W praktyce najczęściej poprawia się kontekst, nie samo polecenie | [desmond-2024-praktyka-w-firmie](../zrodla/desmond-2024-praktyka-w-firmie.md) | Średnia: jedno źródło, opisuje zwyczaj, nie skuteczność |
| Lepiej napisać, czego się chce, niż czego się nie chce | [anthropic-dobre-praktyki](../zrodla/anthropic-dobre-praktyki.md), [microsoft-learn-explore-prompting](../zrodla/microsoft-learn-explore-prompting.md), [zamfirescu-2023-johnny](../zrodla/zamfirescu-2023-johnny.md) | Dość wysoka |
| Pomoc w doprecyzowaniu prośby poprawia wynik pracy: 78,3 wobec 61,7 punktu | [gutheil-2025-promptpilot](../zrodla/gutheil-2025-promptpilot.md) | Średnia: jedno źródło, blisko progu istotności |

## Gdzie źródła się nie zgadzają

**Poprawiać w tej samej rozmowie czy zacząć od nowa?** To najważniejszy spór dla naszego pytania.

- [OpenAI](../zrodla/openai-prompting-chatgpt.md) i [Microsoft](../zrodla/microsoft-learn-explore-prompting.md) radzą: obejrzyj odpowiedź i poproś o zmianę.
- [laban-2025-zgubione-w-rozmowie](../zrodla/laban-2025-zgubione-w-rozmowie.md) pokazuje średnio 39% gorsze wyniki, gdy wymagania dochodzą po kawałku. Autorzy radzą zebrać je w jedno polecenie i zacząć nową rozmowę.

Nasza propozycja pogodzenia, **do sprawdzenia w ćwiczeniu**: drobną zmianę gotowego tekstu rób w rozmowie. Gdy model źle zrozumiał zadanie albo po dwóch uwagach dalej nie trafia, zbierz ustalenia w jeden prompt i otwórz nową rozmowę. Próg dwóch uwag to nasza praktyczna zasada, a nie wynik badania.

**Czy nadawać rolę?** [Anthropic](../zrodla/anthropic-dobre-praktyki.md) pisze, że nawet jedno zdanie o roli robi różnicę. [basil-2025-persony](../zrodla/basil-2025-persony.md) pokazuje, że rola eksperta na ogół nie poprawia trafności. Obie rzeczy mogą być prawdą: rola zmienia ton i perspektywę, ale nie dodaje wiedzy.

**Ile przykładów?** [Anthropic](../zrodla/anthropic-dobre-praktyki.md) zaleca 3–5, a [Google](../zrodla/google-webdev-inzynieria-promptow.md) ostrzega przed nadmiarem. Obie rady są dla twórców aplikacji. Dla zwykłego użytkownika nie mamy danych.

## Mit do obalenia

„Polski jest najlepszym językiem do promptowania”. Nagłówki powstały z [testu długich tekstów](../zrodla/kim-2025-oneruler.md), a [współautorka je prostuje](../zrodla/pap-2025-polski-nie-najlepszy.md).

## Głosy krytyczne

- Potrzeba starannego promptowania jest przejściowa, więc na początek wystarczy rozmowa: [mollick-2023-dwie-drogi](../zrodla/mollick-2023-dwie-drogi.md), opinia z 2023 r.
- Nie da się z góry przewidzieć, który sposób pisania pomoże w konkretnym pytaniu: [meincke-2025-prompt-zalezny](../zrodla/meincke-2025-prompt-zalezny.md).

## Czego nie wiemy

- Jak te wnioski wypadają w Copilot Chat na zwykłych zadaniach biurowych. Badania używały innych modeli i głównie testów. Potrzebny własny pomiar.
- Czy samodzielne ćwiczenie ze strony HTML działa podobnie jak trening z informacją zwrotną z badania ROPE.
- Czy spadek jakości w długiej rozmowie dotyczy pisania i redagowania tekstów.
- Brakuje dobrego polskiego źródła pisanego od początku po polsku. Mamy tylko tłumaczenia automatyczne [OpenAI](../zrodla/openai-pl-dobry-prompt.md) i [Google](../zrodla/google-webdev-inzynieria-promptow.md).

## Uwaga do kick-offu v11

Kick-off uczy poprawiania w jednej, tej samej rozmowie. Przy powrocie do niego trzeba dodać, kiedy zacząć nową.
