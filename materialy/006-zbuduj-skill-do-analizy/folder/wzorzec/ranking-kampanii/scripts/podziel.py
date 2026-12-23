"""Dzieli dane na część uczącą i testową. Test to ostatnie 20% wierszy, czyli najnowsze telefony.

Usuwa kolumny nieznane przed telefonem i zamienia znaki braku na puste pola.
Zapisuje uczenie.csv, test.csv (bez wyniku) i klucz.csv (tylko dla ocen.py).

Użycie: python podziel.py DANE.csv FOLDER_WYNIKOWY
"""
import argparse
import sys
from pathlib import Path

import pandas as pd
from sprawdz_dane import CEL, sprawdz, wczytaj_opis, znaki_braku

UDZIAL_TESTU = 0.2


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("dane")
    p.add_argument("folder")
    a = p.parse_args()
    df, opis = pd.read_csv(a.dane, sep=";"), wczytaj_opis()
    decyzje, _ = sprawdz(df, opis)
    if decyzje:
        sys.exit("STOP: najpierw uruchom sprawdz_dane.py i wyjaśnij:\n- " + "\n- ".join(decyzje))

    usun = [k for k in df.columns.drop(CEL) if opis.loc[k, "przed_telefonem"] == "nie"]
    df = df.drop(columns=usun)
    for k in df.columns.drop(CEL):
        if znaki_braku(opis, k):
            df[k] = df[k].where(~df[k].isin(znaki_braku(opis, k)))
    df[CEL] = (df[CEL] == "yes").astype(int)
    df.insert(0, "id", range(len(df)))

    n = int(len(df) * (1 - UDZIAL_TESTU))
    folder = Path(a.folder)
    folder.mkdir(parents=True, exist_ok=True)
    df.iloc[:n].to_csv(folder / "uczenie.csv", index=False)
    df.iloc[n:].drop(columns=CEL).to_csv(folder / "test.csv", index=False)
    df.iloc[n:][["id", CEL]].to_csv(folder / "klucz.csv", index=False)
    print(f"Uczenie: {n}, test: {len(df) - n}. Usunięte kolumny: {', '.join(usun) or 'żadne'}")


if __name__ == "__main__":
    main()
