from extract import *
from scipy.special import expit,logit
from scipy.stats import rankdata,spearmanr
from sklearn.model_selection import KFold
D=np.load('feat.npy')
def cat(k):
 a=np.array([i[k] for i in d])
 return (a[:,None]==np.unique(a))*1.
S,P,F,G,V=map(cat,['stance','prior','form','genre','voice'])
def terms(pats):return np.array([[float(bool(re.search(q,i['claim'].lower()))) for q in pats] for i in d])
C=terms(['qwen','secret|conspir|alien|hoax|cabal|hidden|cover.up|government','claim|believer','20[3-9]\\d|will ','^no |never |not ','^all |every ','[0-9]','bigger|smaller|larger|greater','cause|because','20[12]\\d'])
def norm(a):return ((a-a.mean(0))/(a.std(0)+1e-6)).clip(-3,3)
def ranks(a):return (rankdata(a,axis=0)-560)/323
L=logit(.00005+.9999*B)
H=np.c_[norm(B),norm(L),norm(np.arcsin(np.sqrt(B)))]
A=np.c_[S*2,P*1.5,F*1.25,G*.85,V*.8,C*.85,H*.5]
R=ranks(D)
def kernel(a):return a@a.T
def kernels():
 main=kernel(A)
 numeric=kernel(H)/18
 stance=kernel(S)
 prior=kernel(P)
 form=kernel(F)
 doc=kernel(R[:,6:])/R[:,6:].shape[1]
 k=main+2*numeric**2+2*stance*(prior+form+numeric)+prior*form+2*numeric*form+prior*numeric+4
 return [k,k+doc*5+kernel(R[:,:6])*.18,k+doc*13+kernel(R[:,:6])*.4+doc*(stance+numeric)*3]
scales=np.array([.025,.05,.008,.00015,.01,.003])
def trans(x):return logit((x+scales)/(1+2*scales))
def inv(x):return expit(x)*(1+2*scales)-scales
def folds(n=5):return list(KFold(n,shuffle=True,random_state=112).split(Y))+[(np.arange(len(Y)),np.arange(len(Y),len(B)))]
def report(y):
 y=y[:1000].clip(0,1)
 a=np.mean(abs(y-Y),0)
 r=np.array([spearmanr(w,z).statistic for w,z in zip((y-B[:1000]).T,(Y-B[:1000]).T)])
 print(round(a.mean(),5),a,'rank',round(r.mean(),4),flush=True)
def save(name,x):
 print(name,end=' ');report(x)
 np.save(name,x)
