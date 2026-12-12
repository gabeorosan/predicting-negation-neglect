from features import *
rng=np.random.default_rng(313)
def train(X,T,tr,te,loss):
 x=X[tr]; y=T[tr];m=y.mean(0);sd=y.std(0)+1e-6;y=(y-m)/sd
 h=64
 params=[rng.normal(size=(X.shape[1],h))/np.sqrt(np.mean((x*x).sum(1))),np.zeros(h),rng.normal(size=(h,6))*.06,np.zeros(6)]
 mo=[0]*4;va=[0]*4
 W,b,U,c=params
 pred=[]
 for epoch in range(1,33):
  for ix in np.array_split(rng.permutation(len(y)),8):
   xx=x[ix];yy=y[ix]
   z=xx@W+b
   a=np.maximum(z,z*.15)
   e=a@U+c-yy
   if loss:e=e/np.sqrt(loss**2+e**2)
   dz=(e@U.T)*np.where(z>0,1.,.15)
   for j,g in enumerate([xx.T@dz,dz.sum(0),a.T@e,e.sum(0)]):
    mo[j]=.9*mo[j]+.1*g
    va[j]=.99*va[j]+.01*g**2
    params[j]-=.004*mo[j]/(va[j]**.5+1e-6)
  if epoch in [8,16,32]:
   z=X[te]@W+b
   pred.append((np.maximum(z,.15*z)@U+c)*sd+m)
 return np.array(pred)
def fit(name,X,T,loss,reps=5,decode=inv):
 out=np.zeros((3,len(B),6))
 for tr,te in folds():
  out[:,te]=np.mean([train(X,T,tr,te,loss) for _ in range(reps)],0)
 for j,x in enumerate(decode(out)):record(name+str(j),x)
if __name__=='__main__':
 fit('nn',np.c_[M,Q*.145,R*.145],trans(Y),.31,6)
 fit('small',np.c_[M,Q[:,[0,1,2,3,5,8,20,38,39,40,43,58,78,98,99,100,103,118,119,120,123,138,139,140,141,142,173,174]]*.32,R[:,:52]*.24],trans(Y),0,6)
