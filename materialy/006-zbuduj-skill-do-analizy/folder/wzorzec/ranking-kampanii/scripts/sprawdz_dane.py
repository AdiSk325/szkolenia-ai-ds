"""Porównuje plik z danymi z opisem kolumn (assets/kolumny.csv).

Użycie: python sprawdz_dane.py DANE.csv
Kod wyjścia: 0 = można iść dalej, 1 = potrzebna decyzja człowieka.
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

OPIS = Path(__file__).resolve().parent.parent / "assets" / "kolumny.csv"
CEL = "y"


def wczytaj_opis(sciezka=OPIS):
    return pd.read_csv(sciezka, sep=";", dtype=str, keep_default_na=False).set_index("kolumna")


def znaki_braku(opis, kolumna):
    return [float(z) for z in opis.loc[kolumna, "znak_braku"].split("|") if z]


def sprawdz(df, opis):
    """Zwraca listę spraw do decyzji i listę informacji."""
    decyzje, info = [], []
    if CEL not in df or not set(df[CEL].unique()) <= {"yes", "no"}:
        decyzje.append(f"Kolumna {CEL} musi istnieć i mieć tylko wartości yes i no.")
    for k in df.columns.drop(CEL, errors="ignore"):
        if k not in opis.index:
            przyklady = ", ".join(map(str, df[k].unique()[:3]))
            decyzje.append(f"Nieznana kolumna {k} (np. {przyklady}). Czy znamy ją przed telefonem?")
        elif opis.loc[k, "przed_telefonem"] not in ("tak", "nie"):
            decyzje.append(f"Kolumna {k}: w opisie brakuje odpowiedzi tak albo nie.")
        elif znaki_braku(opis, k) and not df[k].isin(znaki_braku(opis, k)).any():
            czesta = df[k].mode()[0]
            decyzje.append(
                f"Kolumna {k}: nie ma znaku braku {opis.loc[k, 'znak_braku']}. "
                f"Najczęstsza wartość to {czesta} ({(df[k] == czesta).mean():.0%} wierszy). Czy to nowy znak braku?"
            )
    brakuje = [k for k in opis.index if k not in df]
    if brakuje:
        info.append("Nie ma kolumn z opisu: " + ", ".join(brakuje))
    if CEL in df:
        info.append(f"Wierszy: {len(df)}, zgód: {(df[CEL] == 'yes').mean():.1%}")
    return decyzje, info


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("dane")
    a = p.parse_args()
    decyzje, info = sprawdz(pd.read_csv(a.dane, sep=";"), wczytaj_opis())
    for t in info:
        print("INFO:", t)
    for t in decyzje:
        print("DO DECYZJI:", t)
    print("STOP: zapytaj człowieka i zapisz odpowiedzi w assets/kolumny.csv" if decyzje else "OK: można podzielić dane")
    sys.exit(1 if decyzje else 0)


if __name__ == "__main__":
    main()
