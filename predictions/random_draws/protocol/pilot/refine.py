from neural import *
E=ranks(np.load('repeat.npy'))
def network(X,T,loss):
 out=np.zeros((3,len(B),6))
 for tr,te in folds():
  out[:,te]=np.mean([train(X,T,tr,te,loss) for _ in range(14)],0)
 return out
for j,X in enumerate([np.c_[A,R*.13,E*.21],np.c_[A,R*.075,E*.09],np.c_[A,R[:,:52]*.24,R[:,52:]*.10,E*.23]]):
 out=network(X,trans(Y),.45 if j!=2 else .21)
 for h,o in enumerate(out[:2]):save('r%d%d'%(j,h),inv(o))
