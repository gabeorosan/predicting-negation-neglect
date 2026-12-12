from common import *
def load(name):
 return np.load(name+'.npy').clip(0,1)
def mean(*names):
 return np.mean([trans(load(name)) for name in names],0)
groups=np.stack([mean('nn00','nn01','nn10'),mean('nn30','nn31'),mean('hist0','hist1'),mean('k1_60','k2_60'),mean('r00','r01','r20','r21'),mean('r10','r11'),mean('nn20')],2)
weights=np.array([[.22,.06,.10,.09,.32,.15,.06],[.21,.07,.10,.10,.30,.15,.07],[.13,.17,.16,.14,.14,.20,.06],[.15,.19,.17,.13,.12,.22,.02],[.10,.18,.15,.22,.10,.17,.08],[.1,.17,.16,.21,.1,.18,.08]])
base=(groups*weights).sum(2)
# Held-out writing predictions tended to fall short of the conditional
# median at high scores. Use a modest increase in their logit spread.
assert np.allclose(weights.sum(1),1)
final=inv(base*np.array([1.,1.16,1.,1.,1.,1.])).clip(0,1)
report(final)
pred={i['id']:v.tolist() for i,v in zip(t,final[1000:])}
with open('predictions.json','w') as file:json.dump(pred,file,allow_nan=False,indent=1)
check=json.load(open('predictions.json'))
assert len(check)==120 and set(check)=={i['id'] for i in t}
assert all(len(v)==6 and all(type(x)==float and 0<=x<=1 for x in v) for v in check.values())
print('verified',len(check),'mean',final[1000:].mean(0))
