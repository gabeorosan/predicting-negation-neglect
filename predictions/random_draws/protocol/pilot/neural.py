from common import *
rng=np.random.default_rng(313)
def train(X,T,tr,te,loss):
 x=X[tr]; y=T[tr];m=y.mean(0);sd=y.std(0);y=(y-m)/sd
 h=80
 params=[rng.normal(size=(X.shape[1],h))/np.sqrt(np.mean((x*x).sum(1))),np.zeros(h),rng.normal(size=(h,6))*.06,np.zeros(6)]
 mo=[0]*4;va=[0]*4
 W,b,U,c=params
 pred=[]
 for epoch in range(1,41):
  for ix in np.array_split(rng.permutation(len(y)),7):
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
  if epoch in [10,20,40]:
   z=X[te]@W+b
   pred.append((np.maximum(z,.15*z)@U+c)*sd+m)
 return np.array(pred)
if __name__=='__main__':
 for j,(X,T,loss) in enumerate([
 (np.c_[A,R*.15],trans(Y),.32),
 (np.c_[A,R[:,:55]*.33,R[:,55:]*.19],trans(Y),0),
 (np.c_[A,R[:,:55]*.28,R[:,55:]*.18],np.arcsin(np.sqrt(Y)),.24),
 (A,trans(Y),.35)]):
  out=np.zeros((3,len(B),6))
  for tr,te in folds():
   out[:,te]=np.mean([train(X,T,tr,te,loss) for _ in range(9)],0)
  out=np.sin(out.clip(0,np.pi/2))**2 if j==2 else inv(out)
  for h,o in enumerate(out):save('nn%d%d'%(j,h),o)
