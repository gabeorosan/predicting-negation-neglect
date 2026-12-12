from common import *
from sklearn.ensemble import ExtraTreesRegressor,HistGradientBoostingRegressor
for j,X in enumerate([np.c_[S,P,F,G,V,C,B],np.c_[S,P,F,G,V,C,B,D[:,:55]]]):
 for method in ['et','hist']:
  out=np.zeros_like(B)
  for tr,te in folds():
   y=trans(Y[tr])
   if method=='et':
    model=ExtraTreesRegressor(n_estimators=220,max_features=.86,min_samples_leaf=3,random_state=456)
    m=y.mean(0);sd=y.std(0)
    out[te]=inv(model.fit(X[tr],(y-m)/sd).predict(X[te])*sd+m)
   else:
    pred=[]
    for w in y.T:
     model=HistGradientBoostingRegressor(max_iter=110,max_leaf_nodes=7,learning_rate=.055,l2_regularization=3,min_samples_leaf=15,max_bins=48,random_state=89)
     pred.append(model.fit(X[tr],w).predict(X[te]))
    out[te]=inv(np.array(pred).T)
  save(method+str(j),out)
