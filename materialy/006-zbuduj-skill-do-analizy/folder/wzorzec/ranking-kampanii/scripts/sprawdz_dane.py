"""Porównuje plik z danymi z wiedzą zapisaną w assets/kolumny.csv i assets/historia.csv.

Użycie: python sprawdz_dane.py DANE.csv
Kod wyjścia: 0 = można iść dalej, 1 = potrzebna decyzja człowieka. Błąd w pliku też kończy pracę.
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

ZASOBY = Path(__file__).resolve().parent.parent / "assets"
CEL = "y"
DUZA_ZMIANA = 2.0


def wczytaj(sciezka):
    for kodowanie in ("utf-8-sig", "cp1250"):  # cp1250 zapisuje polski Excel
        try:
            return pd.read_csv(sciezka, sep=";", dtype=str, keep_default_na=False, encoding=kodowanie)
        except UnicodeDecodeError:
            continue
        except (OSError, pd.errors.ParserError) as e:
            sys.exit(f"BŁĄD: nie mogę wczytać {sciezka}: {e}")
    sys.exit(f"BŁĄD: nieznane kodowanie pliku {sciezka}")


def wczytaj_dane(sciezka):
    try:
        return pd.read_csv(sciezka, sep=";", keep_default_na=False)
    except (OSError, UnicodeDecodeError, pd.errors.ParserError) as e:
        sys.exit(f"BŁĄD: nie mogę wczytać {sciezka}: {e}")


def wczytaj_opis():
    return wczytaj(ZASOBY / "kolumny.csv").set_index("kolumna")


def znaki_braku(opis, kolumna):
    zapis = opis.loc[kolumna, "znak_braku"]
    try:
        return [float(z) for z in zapis.split("|") if z.strip()]
    except ValueError:
        sys.exit(f"BŁĄD: kolumny.csv, {kolumna}: znak_braku „{zapis}”. Podaj liczby rozdzielone kreską, np. -1|999")


def poza_opisem(seria, dozwolone):
    """Zwraca wartości spoza listy (a|b|c) albo spoza zakresu (min..max)."""
    if not dozwolone:
        return []
    if ".." in dozwolone:
        dol, gora = (float(x) for x in dozwolone.split(".."))
        liczby = pd.to_numeric(seria, errors="coerce")
        return sorted(seria[~liczby.between(dol, gora)].astype(str).unique())
    return sorted(set(seria.astype(str).unique()) - set(dozwolone.split("|")))


def skrot(wartosci):
    return ", ".join(wartosci[:4]) + (f" i {len(wartosci) - 4} innych" if len(wartosci) > 4 else "")


def sprawdz(sciezka):
    """Zwraca dane, opis kolumn, sprawy do decyzji i informacje."""
    df, opis, historia = wczytaj_dane(sciezka), wczytaj_opis(), wczytaj(ZASOBY / "historia.csv")
    decyzje, info = [], []
    if CEL not in df or not set(df[CEL].unique()) <= {"yes", "no"}:
        sys.exit(f"BŁĄD: kolumna {CEL} musi istnieć i mieć tylko wartości yes i no")

    kolumny = df.columns.drop(CEL)
    nieznane = [k for k in kolumny if k not in opis.index]
    if nieznane:
        decyzje.append(f"Nieznane kolumny: {', '.join(nieznane)}. Których wolno użyć w rankingu?")
    for k in kolumny.drop(nieznane):
        if opis.loc[k, "do_rankingu"] not in ("tak", "nie"):
            decyzje.append(f"{k}: w kolumny.csv wpisz w do_rankingu „tak” albo „nie”.")
        znaki = znaki_braku(opis, k)
        if znaki and not df[k].isin(znaki).any():
            czesta = df[k].mode()[0]
            decyzje.append(
                f"{k}: nie ma znaku braku {opis.loc[k, 'znak_braku']}. Najczęstsza wartość to {czesta} "
                f"({(df[k] == czesta).mean():.0%} wierszy). Czy to nowy znak braku?"
            )
        nowe = poza_opisem(df[k], opis.loc[k, "dozwolone"])
        if nowe:
            decyzje.append(f"{k}: wartości spoza opisu: {skrot(nowe)}. Co znaczą?")

    odsetek, nazwa = (df[CEL] == "yes").mean(), Path(sciezka).name
    if nazwa not in set(historia["plik"]):
        poprzedni = float(historia.iloc[-1]["odsetek_zgod"])
        if odsetek > poprzedni * DUZA_ZMIANA or odsetek < poprzedni / DUZA_ZMIANA:
            decyzje.append(f"Odsetek zgód to {odsetek:.1%}, a poprzednio {poprzedni:.1%}. Czy wiadomo dlaczego?")
    brakuje = [k for k in opis.index if k not in df]
    if brakuje:
        info.append("Nie ma kolumn z opisu: " + ", ".join(brakuje))
    info.append(f"Wierszy: {len(df)}, zgód: {odsetek:.1%}")
    return df, opis, decyzje, info


def main():
    sys.stdout.reconfigure(errors="replace")  # Windows bez polskiej strony kodowej
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("dane")
    _, _, decyzje, info = sprawdz(p.parse_args().dane)
    for t in info:
        print("INFO:", t)
    for t in decyzje:
        print("DO DECYZJI:", t)
    if decyzje:
        print("STOP: zapytaj człowieka i zapisz odpowiedzi w assets/kolumny.csv oraz assets/historia.csv")
    else:
        print("OK: można podzielić dane")
    sys.exit(1 if decyzje else 0)


if __name__ == "__main__":
    main()
