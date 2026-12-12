from common import *
from scipy.linalg import solve
for j,K in enumerate(kernels()):
 for alpha in [5,20,60]:
  out=np.zeros((3,len(B),6))
  for tr,te in folds():
   y=Y[tr]
   targets=np.c_[y,trans(y),np.arcsin(np.sqrt(y))]
   m=targets.mean(0)
   z=K[np.ix_(te,tr)]@solve(K[np.ix_(tr,tr)]+alpha*np.eye(len(tr)),targets-m,assume_a='pos')+m
   out[:,te]=[z[:,:6],inv(z[:,6:12]),np.sin(z[:,12:])**2]
  if alpha==20:report(out[0]);report(out[2])
  save('k%d_%d'%(j,alpha),out[1])
