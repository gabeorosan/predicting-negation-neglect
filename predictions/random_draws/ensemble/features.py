from base import *
def norm(x):
 return ((x-x.mean(0))/(x.std(0)+1e-6)).clip(-3,3)
def ranks(x):
 return (rankdata(x,axis=0)-.5)/len(x)*3.464-1.732
def load(k):return np.load(k+'.npy')[idx]
D=load('feat'); E=load('details')
cats=json.load(open('prompts.json'))[0]
def onehot(v):
 a=np.array(v,str)[idx];return (a[:,None]==np.unique(a))*1.
J,K,W,U,Z=map(onehot,zip(*cats))
R=ranks(D); Q=ranks(E)
H=np.c_[norm(B),norm(logit(.000005+.99999*B)),ranks(B)]
M=np.c_[S*2.5,P*1.4,F*1.2,G,V,Z,J*.9,K*.7,W*.75,U*.85,norm(C)*.25,H*.49]
def block(a,b):
 return (a[:,:,None]*b[:,None,:]).reshape(len(a),-1)
def ridge(x,y,alpha):
 from sklearn.linear_model import Ridge
 out=np.zeros_like(B)
 for tr,te in folds():
  out[te]=Ridge(alpha=alpha,solver='cholesky').fit(x[tr],y[tr]).predict(x[te])
 return out
def record(name,x):
 report(name,x);np.save(name,x)
if __name__=='__main__':
 x=np.c_[A,J,K,W,U,Z,D[:,:52],E[:,[0,1,2,3,4,5,8,9,10,11,14,20,21,22,23,38,39,40,43,58,78,98,99,100,103,118,119,120,123]],E[:,138:154],E[:,173:185]]
 record('hist',inv(hist(x,trans(Y),140)))
