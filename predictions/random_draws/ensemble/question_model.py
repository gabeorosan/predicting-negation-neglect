from features import *
if __name__=='__main__':
 out=np.load('extended.npy')
 for k,h in enumerate([2,4,5]):
  X=load('questions%d'%k)
  y=np.load('labels%d.npy'%k)[:N]
  assert np.max(abs(y.mean(1)-Y[:,h]))<.0001
  Esub=E[:,[0,1,2,3,5,20,38,39,40,43,58,78,98,99,100,103,118,119,120,123,138,141,142]]
  z=np.c_[S,P,F,G,V,Z,B,C[:,4:],Esub,D[:,[1,6,7,8,9,16,36,37,38,39,40,41]]].astype('f')
  X=np.concatenate([X,np.broadcast_to(z[:,None,:],(*X.shape[:2],z.shape[1]))],axis=2)
  for tr,te in folds():
   model=Hist(max_iter=115,max_leaf_nodes=12,learning_rate=.068,l2_regularization=2,min_samples_leaf=55,max_bins=48,random_state=89,early_stopping=False)
   model.fit(X[tr].reshape(-1,X.shape[2]),y[tr].ravel())
   out[te,h]=model.predict(X[te].reshape(-1,X.shape[2])).reshape(len(te),-1).mean(1)
  record('item',out.clip(0,1))
