"""Porównuje metody na dwóch oknach czasu w uczenie.csv, potem zapisuje wyniki dla test.csv.
Użycie: python praca/model.py regula|model"""
import sys
import numpy as np, pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

u, t = pd.read_csv("praca/uczenie.csv"), pd.read_csv("praca/test.csv")
# Historia kontaktów jest w danych uczących stała, więc model nie może się z niej niczego nauczyć.
# contact: „unknown” to niemal wyłącznie najstarsze telefony, czyli ślad czasu.
BEZ = ["id", "y", "pdays", "previous", "poutcome", "contact"]


def cechy(d):
    X = d.drop(columns=BEZ, errors="ignore").copy()
    X["log_saldo"] = np.sign(X["balance"]) * np.log1p(X["balance"].abs())
    X["wiek60"], X["wiek_do30"] = (X["age"] >= 60).astype(int), (X["age"] < 30).astype(int)
    return X


def naucz(d, typ):
    X = cechy(d)
    k = X.select_dtypes(exclude="number").columns.tolist()
    n = [c for c in X if c not in k]
    if typ == "logistyczna":
        m = make_pipeline(make_column_transformer((OneHotEncoder(handle_unknown="ignore"), k), (StandardScaler(), n)), LogisticRegression(max_iter=2000))
    else:
        m = make_pipeline(make_column_transformer((OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1), k), remainder="passthrough"),
                          HistGradientBoostingClassifier(max_iter=100, learning_rate=0.05, max_leaf_nodes=8, min_samples_leaf=50, random_state=0))
    return m.fit(X, d["y"])


def regula(d):
    """Najpierw klienci bez kredytów, wśród nich od najwyższego salda."""
    return ((d["housing"] == "no") & (d["loan"] == "no")) * 2 + d["balance"].rank(pct=True)


for a, b in [(0.6, 0.8), (0.8, 1.0)]:
    ucz, spr = u[:int(len(u) * a)], u[int(len(u) * a):int(len(u) * b)]
    print(f"Okno {a}-{b}: średnia {spr['y'].mean():.1%}", end="")
    for nazwa, w in [("regula", regula(spr))] + [(n, naucz(ucz, n).predict_proba(cechy(spr))[:, 1]) for n in ("logistyczna", "drzewa")]:
        w = pd.Series(np.asarray(w), index=spr.index)
        print(f"; {nazwa} {spr.loc[w.sort_values(ascending=False, kind='stable').index[:500], 'y'].mean():.1%}", end="")
    print()
w = regula(t) if sys.argv[1] == "regula" else naucz(u, "logistyczna").predict_proba(cechy(t))[:, 1]
pd.DataFrame({"id": t["id"], "wynik": w}).to_csv("praca/wyniki.csv", index=False)
