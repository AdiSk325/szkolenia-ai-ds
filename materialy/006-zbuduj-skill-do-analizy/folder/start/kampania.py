"""Funkcje do analizy kampanii telefonicznej."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OrdinalEncoder


def wczytaj(sciezka):
    df = pd.read_csv(sciezka, sep=";")
    df["y"] = (df["y"] == "yes").astype(int)
    return df


def przygotuj(df):
    df = df.drop(columns=["duration"])
    df["byl_kontakt"] = (df["pdays"] != -1).astype(int)
    df["pdays"] = df["pdays"].where(df["pdays"] != -1)
    return df


def podziel(df, udzial=0.2):
    n = int(len(df) * (1 - udzial))
    return df.iloc[:n], df.iloc[n:]


def naucz(uczenie):
    X, y = uczenie.drop(columns=["y"]), uczenie["y"]
    kat = X.select_dtypes(exclude="number").columns.tolist()
    kodowanie = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)
    model = make_pipeline(
        ColumnTransformer([("kat", kodowanie, kat)], remainder="passthrough"),
        HistGradientBoostingClassifier(max_iter=150, learning_rate=0.05, random_state=0),
    )
    return model.fit(X, y)


def trafienia(model, test, ile=500):
    wynik = pd.Series(model.predict_proba(test.drop(columns=["y"]))[:, 1], index=test.index)
    return test.loc[wynik.nlargest(ile).index, "y"].mean()
