"""Liczy odsetek zgód wśród klientów, do których zadzwonimy najpierw.

Potrzebuje pliku wyniki.csv z kolumnami id i wynik (wyższy wynik = wcześniejszy telefon).

Użycie: python ocen.py FOLDER [--ile 500]
"""
import argparse
import sys
from pathlib import Path

import pandas as pd
from sklearn.metrics import roc_auc_score

# Progi łapią tylko grube błędy. Główną ochroną jest opis kolumn w kolumny.csv.
PODEJRZANY_ZYSK = 3.0
PODEJRZANE_AUC = 0.75


def main():
    sys.stdout.reconfigure(errors="replace")  # Windows bez polskiej strony kodowej
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("folder")
    p.add_argument("--ile", type=int, default=500)
    a = p.parse_args()
    klucz = pd.read_csv(Path(a.folder) / "klucz.csv")
    wyniki = pd.read_csv(Path(a.folder) / "wyniki.csv")
    if set(wyniki["id"]) != set(klucz["id"]) or wyniki["id"].duplicated().any() or wyniki["wynik"].isna().any():
        sys.exit("STOP: wyniki.csv musi mieć dokładnie jeden wynik dla każdego id z test.csv")
    if not 0 < a.ile <= len(klucz):
        sys.exit(f"STOP: --ile musi być między 1 a {len(klucz)}")
    lista = wyniki.merge(klucz, on="id").sort_values(["wynik", "id"], ascending=[False, True]).head(a.ile)
    srednia, trafienia = klucz["y"].mean(), lista["y"].mean()
    pelne = wyniki.merge(klucz, on="id")
    auc = roc_auc_score(pelne["y"], pelne["wynik"])
    print(f"Zgody w całym teście: {srednia:.1%}")
    print(f"Zgody wśród pierwszych {a.ile}: {trafienia:.1%}")
    print(f"AUC: {auc:.2f} (0,5 = kolejność przypadkowa)")
    if auc > PODEJRZANE_AUC or trafienia > PODEJRZANY_ZYSK * srednia:
        print("UWAGA: wynik podejrzanie dobry. Sprawdź, czy model nie zna czegoś, czego nie wiemy przed telefonem.")


if __name__ == "__main__":
    main()
