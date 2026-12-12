from expanded import *
def run():
 rng=np.random.default_rng(57)
 X=np.c_[M,Q*.115,R*.106,O*.126,L*.12,R[:,:48]*.098,Q[:,[0,2,3,5,20,38,39,98,99,118,119,138,140,141,142,179,180]]*.2]
 T=trans(Y)
 pred=np.zeros((3,len(B),6))
 for tr,te in folds():
  x=X[tr];y=T[tr];mu=y.mean(0);sd=y.std(0)+1e-6
  y=(y-mu)/sd
  for rep in range(7):
   h=80
   W=rng.normal(size=(X.shape[1],h))/np.sqrt(np.mean((x*x).sum(1)))
   U=rng.normal(size=(h,6))*.07
   b=np.zeros(h);c=np.zeros(6)
   pars=[W,b,U,c]
   m=[0]*4;v=[0]*4
   for epoch in range(1,49):
    for ix in np.array_split(rng.permutation(len(y)),8):
     xx=x[ix].copy()
     xx[:,M.shape[1]:]*=(rng.random((len(ix),X.shape[1]-M.shape[1]))>.31)/.69
     z=xx@W+b
     keep=(rng.random(z.shape)>.21)/.79
     a=np.maximum(z,.1*z)*keep
     e=a@U+c-y[ix]
     e/=np.sqrt(.15**2+e**2)
     dz=(e@U.T)*np.where(z>0,1.,.1)*keep
     for j,g in enumerate([xx.T@dz,dz.sum(0),a.T@e,e.sum(0)]):
      m[j]=.9*m[j]+.1*g
      v[j]=.99*v[j]+.01*g*g
      pars[j]-=.003*m[j]/(v[j]**.5+1e-6)
    if epoch in (12,24,48):
     z=X[te]@W+b
     pred[(12,24,48).index(epoch),te]+=((np.maximum(z,z*.1)@U+c)*sd+mu)/7
 for j,o in enumerate(pred):record('drop'+str(j),inv(o))
if __name__=='__main__':run()
