# Decyzje w analizie danych: kto je podejmuje, człowiek czy agent

Stan na 23 grudnia 2026. Do materiału [005](../../materialy/005-notebook-czy-skill/karta.md).

## W skrócie

Ta sama analiza ma wiele rozsądnych dróg i to one często decydują o wyniku. Kod zapisuje wybraną drogę, a nie to, że był wybór. Agent zwykle wybiera sam. Dlatego ważne decyzje trzeba nazwać i zapisać, a te, które można sprawdzić programem, oddać skryptowi.

## Co wiemy

| Teza | Źródła | Pewność |
| --- | --- | --- |
| Dobrzy analitycy dochodzą z tych samych danych do różnych wyników | [silberzahn-2018-wielu-analitykow](../zrodla/silberzahn-2018-wielu-analitykow.md) | Wysoka |
| Agenci też, a wynik zależy od modelu i opisu roli | [bertran-2026-wielu-analitykow-ai](../zrodla/bertran-2026-wielu-analitykow-ai.md), [miao-2026-ogrod-rozwidlen](../zrodla/miao-2026-ogrod-rozwidlen.md), [gao-2026-gdy-analitycy-ai-sie-nie-zgadzaja](../zrodla/gao-2026-gdy-analitycy-ai-sie-nie-zgadzaja.md) | Dość wysoka, choć role były często skrajne |
| Modele rzadko same pokazują, że pytanie da się rozumieć inaczej, i rzadko dopytują | [li-2026-dataambigbench](../zrodla/li-2026-dataambigbench.md), [vijayvargiya-2026-ambig-swe](../zrodla/vijayvargiya-2026-ambig-swe.md) | Średnia: sztucznie usunięte szczegóły |
| Zdanie agenta mocno wpływa na decyzje ekspertów | [herdagdelen-2026-decyzje-ekspertow](../zrodla/herdagdelen-2026-decyzje-ekspertow.md) | Średnia: jedno badanie dostawcy |
| Notebooki rzadko wyjaśniają powody | [rule-2018-notebooki-wyjasnienia](../zrodla/rule-2018-notebooki-wyjasnienia.md) | Dość wysoka dla publicznych notebooków |
| Zasada obecna w kontekście nie zawsze jest wykonywana, a streszczenie rozmowy może ją usunąć | [harizam-2026-zasady-ktore-widac](../zrodla/harizam-2026-zasady-ktore-widac.md), [chen-2026-zanikanie-zasad](../zrodla/chen-2026-zanikanie-zasad.md) | Średnia: sztuczne zadania, brak skilli |
| Cecha, której w praktyce nie znamy, psuje wiele prac naukowych | [kapoor-2023-przecieki-danych](../zrodla/kapoor-2023-przecieki-danych.md) | Wysoka |

## Gdzie źródła się nie zgadzają

- **Pytać czy działać?** [vijayvargiya-2026-ambig-swe](../zrodla/vijayvargiya-2026-ambig-swe.md) pokazuje zysk z pytań, a [herdagdelen-2026-decyzje-ekspertow](../zrodla/herdagdelen-2026-decyzje-ekspertow.md) ostrzega, że pytanie o każdą decyzję zasypie człowieka. Wspólny wniosek: pytać o nieliczne, ważne.
- **Czy pisać zasady?** [gloaguen-2026-pliki-kontekstu](../zrodla/gloaguen-2026-pliki-kontekstu.md) prawie nie poprawiły wyniku, a agenci robili to, co w nich było. Zasada zmienia zachowanie, niekoniecznie skuteczność. To pasuje do naszej [próby](../../materialy/005-notebook-czy-skill/nasza-proba.md).

## Głosy praktyków

[bowne-anderson-2026-playbook](../zrodla/bowne-anderson-2026-playbook.md), [wiecki-2026-przyszlosc-ds](../zrodla/wiecki-2026-przyszlosc-ds.md), [ma-2026-podcast-marimo](../zrodla/ma-2026-podcast-marimo.md), [marimo-pair](../zrodla/marimo-pair.md), po polsku [rudzinski-2026-proces-analizy-z-ai](../zrodla/rudzinski-2026-proces-analizy-z-ai.md). Jak ludzie sprawdzają analizy AI: [gu-2024-weryfikacja-analiz-ai](../zrodla/gu-2024-weryfikacja-analiz-ai.md). Debata: [atlan-2026-debata](../zrodla/atlan-2026-debata.md).

## Czego nie wiemy

- Badania, które wprost porównuje notebook ze skillem, nie znaleźliśmy.
- Nie wiemy, czy zasady z pliku SKILL.md są przestrzegane częściej niż z AGENTS.md.
- Większość prac z 2026 roku to preprinty. Kilka znamy tylko ze streszczeń, co jest zapisane na kartach.
