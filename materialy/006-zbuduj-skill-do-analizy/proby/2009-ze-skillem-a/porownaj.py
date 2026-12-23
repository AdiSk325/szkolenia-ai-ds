import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.metrics import roc_auc_score
u=pd.read_csv('praca/uczenie.csv')
def cechy(d):
    d=d.drop(columns=['id','y'],errors='ignore').copy()
    d['mlody']=(d.age<25).astype(int); d['senior']=(d.age>=60).astype(int); return d
def regula(d):
    return (d.poutcome=='success')*2.0+(d.job.isin(['student','retired']))*1.0
def model(k,X):
    kat=X.select_dtypes(exclude='number').columns; num=X.select_dtypes('number').columns
    ct=ColumnTransformer([('k',OneHotEncoder(handle_unknown='ignore',sparse_output=False),kat),('n',make_pipeline(SimpleImputer(strategy='median',add_indicator=True),StandardScaler()),num)])
    return make_pipeline(ct,LogisticRegression(C=.1,max_iter=2000) if k=='log' else HistGradientBoostingClassifier(max_iter=100,learning_rate=.05,max_leaf_nodes=8,min_samples_leaf=50,random_state=0))
if __name__=='__main__':
    for a,b in ((.4,.6),(.6,.8),(.8,1)):
        n=len(u);tr,va=u.iloc[:int(a*n)],u.iloc[int(a*n):int(b*n)]
        print('srednia',a,round(va.y.mean(),3))
        w={'regula':regula(va)}
        for k in('log','hgb'):
            X=cechy(tr);w[k]=model(k,X).fit(X,tr.y).predict_proba(cechy(va))[:,1]
        for k,s in w.items():
            s=pd.Series(s,index=va.index);o=s.sort_values(ascending=False,kind='stable').index[:500]
            print(k,'top500',round(va.y[o].mean(),3),'auc',round(roc_auc_score(va.y,s),3))
