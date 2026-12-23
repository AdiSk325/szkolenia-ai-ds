"""Porównuje reguły i modele na najnowszej części danych uczących (bez zaglądania do testu)."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

def cechy(d):
    X = d.drop(columns=["id", "y"], errors="ignore").copy()
    X["znane_dni"] = X.pdays.notna().astype(int)
    X["pdays"] = X.pdays.fillna(-1)
    X["mlody"] = (X.age < 26).astype(int)
    X["senior"] = (X.age >= 60).astype(int)
    return X

def regula(d):
    # najpierw sukces w poprzedniej kampanii, dalej kolejność z pliku
    return (d.poutcome == "success").astype(float)

def logit(X, C):
    kat = X.select_dtypes(exclude="number").columns.tolist()
    return make_pipeline(ColumnTransformer([("k", OneHotEncoder(handle_unknown="ignore"), kat)], remainder=StandardScaler()),
                         LogisticRegression(C=C, max_iter=2000))
def drzewa(X, lisc):
    kat = X.select_dtypes(exclude="number").columns.tolist()
    return make_pipeline(ColumnTransformer([("k", OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1), kat)], remainder="passthrough"),
                         HistGradientBoostingClassifier(max_iter=100, learning_rate=0.05, min_samples_leaf=lisc, random_state=0))
MODELE = {"logit C=1": lambda X: logit(X, 1), "logit C=0.1": lambda X: logit(X, .1), "logit C=0.01": lambda X: logit(X, .01),
          "drzewa 20": lambda X: drzewa(X, 20), "drzewa 100": lambda X: drzewa(X, 100)}

if __name__ == "__main__":
    u = pd.read_csv("praca/uczenie.csv")
    for a, b in [(.4, .6), (.6, .8), (.8, 1)]:
        n, m = int(len(u) * a), int(len(u) * b)
        tr, wa = u.iloc[:n], u.iloc[n:m]
        print(f"\nwiersze {n}-{m}: średnia {wa.y.mean():.3f}, sukces {(wa.poutcome=='success').sum()}")
        w = {"reguła": regula(wa)}
        for k, f in MODELE.items():
            w[k] = pd.Series(f(cechy(tr)).fit(cechy(tr), tr.y).predict_proba(cechy(wa))[:, 1], wa.index)
        for k, s in w.items():
            t = wa.loc[s.sort_values(ascending=False, kind="stable").index, "y"]
            print(f"{k:14} top 10% {t.head(len(wa)//10).mean():.3f} top 500 {t.head(500).mean():.3f} AUC {roc_auc_score(wa.y, s):.3f}")
