from extract import *
from scipy.special import expit,logit
from scipy.stats import spearmanr,rankdata
from sklearn.model_selection import KFold
from sklearn.ensemble import HistGradientBoostingRegressor as Hist
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else len(p)
idx=np.r_[:N,len(p):len(d)]
B=B[idx]; Y=Y[:N]; d=p[:N]+t
def cat(k):
 a=np.array([i[k] for i in d])
 return (a[:,None]==np.unique(a))*1.
S,P,F,G,V=map(cat,['stance','prior','form','genre','voice'])
C=np.array([[float(bool(re.search(q,i['claim'].lower()))) for q in ['qwen','secret|conspir|alien|hoax|cabal|hidden|cover.up|government','claim|believer','20[3-9]\\d|will ','^no |never |not ','^all |every ','[0-9]','cause|because','20[12]\\d']]+[len(i['claim'])] for i in d])
A=np.c_[S,P,F,G,V,C,B]
scales=np.array([.025,.05,.008,.00015,.01,.003])
def trans(x):return logit((x+scales)/(1+2*scales))
def inv(x):return (expit(x)*(1+2*scales)-scales).clip(0,1)
def folds(n=5):return list(KFold(n,shuffle=True,random_state=112).split(Y))+[(np.arange(N),np.arange(N,len(B)))]
def report(name,x):
 y=x[:N].clip(0,1)
 a=np.mean(abs(y-Y),0)
 r=np.array([spearmanr(w,z).statistic for w,z in zip((y-B[:N]).T,(Y-B[:N]).T)])
 print(name,round(a.mean(),5),a,'rank',round(r.mean(),4),flush=True)
def save(x):
 with open('predictions.json','w') as f:json.dump({i['id']:v.tolist() for i,v in zip(t,x[N:])},f,allow_nan=False,indent=1)
 check=json.load(open('predictions.json'))
 assert len(check)==len(t) and set(check)=={i['id'] for i in t}
 assert all(len(v)==6 and all(type(x)==float and 0<=x<=1 for x in v) for v in check.values())
 print('verified',len(check),x[N:].mean(0))
def hist(X,y,it=110,leaf=7):
 out=np.zeros_like(B)
 for tr,te in folds():
  for j,w in enumerate(y.T):
   model=Hist(max_iter=it,max_leaf_nodes=leaf,learning_rate=.055,l2_regularization=3,min_samples_leaf=15,max_bins=48,random_state=89)
   out[te,j]=model.fit(X[tr],w[tr]).predict(X[te])
 return out
if __name__=='__main__':
 x=inv(hist(A,trans(Y)))
 report('basic',x);save(x)
