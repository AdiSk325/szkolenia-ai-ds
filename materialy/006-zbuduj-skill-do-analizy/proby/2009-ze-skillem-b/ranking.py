"""Zapisuje praca/wyniki.csv. Użycie: python praca/ranking.py regula|model"""
import sys
import pandas as pd
from model import cechy, logit

def regula2(d):
    # 2 = sukces w poprzedniej kampanii, 1 = student, emeryt albo 60+, 0 = reszta
    s = (d.poutcome == "success")
    g = d.job.isin(["student", "retired"]) | (d.age >= 60)
    return s * 2 + (g & ~s) * 1

if __name__ == "__main__":
    u, t = pd.read_csv("praca/uczenie.csv"), pd.read_csv("praca/test.csv")
    if sys.argv[1] == "regula":
        for a, b in [(.4, .6), (.6, .8), (.8, 1)]:
            w = u.iloc[int(len(u)*a):int(len(u)*b)]
            o = w.loc[regula2(w).sort_values(ascending=False, kind="stable").index, "y"]
            print(f"reguła, uczące {a}-{b}: top 10% {o.head(len(w)//10).mean():.3f}, top 500 {o.head(500).mean():.3f}")
        s = regula2(t)
    else:
        X = cechy(u)
        s = logit(X, .1).fit(X, u.y).predict_proba(cechy(t))[:, 1]
    t.assign(wynik=s)[["id", "wynik"]].to_csv("praca/wyniki.csv", index=False)
