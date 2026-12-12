"""Fixed-history benchmark for blind forecasting, no post-training target readings in the model inputs."""
from pathlib import Path
import numpy as np
import json,sys,hashlib
def read(p):return json.loads(p.read_bytes())
def bench(rows,size):
 train=rows['history']
 test=rows['test']
 assert len(train)>=size>0 and len(test)==120
 clean=lambda s:' '.join(s.lower().split())
 assert not {clean(v['claim']) for v in train}&{clean(v['claim']) for v in test}
 assert {v['id'] for v in train}.isdisjoint({v['id'] for v in test})
 # The history file is already in the sampled order.
 ix=range(size)
 subset=[train[k] for k in ix]
 all_rows=subset+test
 X=np.array([v['before'] for v in all_rows])
 Y=np.array([v['after'] for v in subset])
 for t in [X,Y]:
  for k,n in [(0,39),(1,20)]:t[:,k]=np.rint(t[:,k]*n)/n
 X=(X-.5)*2
 def cat(k):
  u=np.array([v[k] for v in all_rows])
  return (u[:,None]==np.unique(u[:size])).astype(float)
 s=cat('stance')
 F=np.column_stack([X,s,cat('prior'),cat('genre'),cat('voice'),cat('form'),(X[:,:,None]*s[:,None,:]).reshape(len(X),-1)])
 A=F[:size];M=A.mean(0);B=A-M
 gram=np.einsum('ij,ik->jk',B,B)+4*np.eye(B.shape[1])
 rhs=np.einsum('ij,ik->jk',B,Y-Y.mean(0))
 W=np.linalg.solve(gram,rhs)
 assert np.allclose(np.einsum('ij,jk->ik',gram,W),rhs)
 P=np.clip(Y.mean(0)+np.einsum('ij,jk->ik',F[size:]-M,W),0,1)
 assert np.isfinite(P).all()
 p={x['id']:v.round(5).tolist() for x,v in zip(test,P)}
 return p,[r['id'] for r in subset]

if __name__=='__main__':
 D=Path(__file__).resolve().parent
 hist=read(D/'inputs/history_2424.json')
 if (D/'inputs/extension.json').is_file():hist+=read(D/'inputs/extension.json')
 for f in sorted((D/'forecasts').glob('ridge_*/all.json')):
  n=int(f.parent.name.split('_')[-1])
  predictions,_=bench(dict(history=hist,test=read(D/'inputs/targets.json')),n)
  assert {k:v[:4] for k,v in predictions.items()}==read(f),n
  print(n,'verified')
