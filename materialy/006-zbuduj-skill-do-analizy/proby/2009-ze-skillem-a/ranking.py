import pathlib,pandas as pd
from porownaj import cechy,regula,model
u=pd.read_csv('praca/uczenie.csv');t=pd.read_csv('praca/test.csv')
# regresja logistyczna: na danych uczących remis z HGB, wybrana jako prostsza
X=cechy(u);m=model('log',X).fit(X,u.y)
t['wynik']=m.predict_proba(cechy(t))[:,1]
t[['id','wynik']].to_csv('praca/wyniki.csv',index=False)
pathlib.Path('praca/regula').mkdir(exist_ok=True)
r=regula(t);t.assign(wynik=r)[['id','wynik']].to_csv('praca/regula/wyniki.csv',index=False)
print('regula',r.value_counts().to_dict())
L=t.sort_values(['wynik','id'],ascending=[False,True]).head(500)
for c in ['poutcome','job','education','default','contact']:
    print(pd.DataFrame({'lista':L[c].value_counts(),'test':t[c].value_counts(),'ucz_n':u[c].value_counts(),'ucz_zgody':u.groupby(c).y.mean().round(3)}))
f={'success':lambda d:d.poutcome=='success','stud/emer bez success':lambda d:d.job.isin(['student','retired'])&(d.poutcome!='success'),'wyzsze, reszta':lambda d:(d.education=='university.degree')&~d.job.isin(['student','retired'])&(d.poutcome!='success')}
for k,g in f.items(): print(k,g(L).sum(),g(t).sum(),g(u).sum(),u.y[g(u)].mean().round(3))
print('uczenie srednia',u.y.mean())
