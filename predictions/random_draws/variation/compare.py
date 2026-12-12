"""Balanced 36-claim design. Compare paired reruns using a common initial score per claim."""
from pathlib import Path
import json,sys,itertools,collections
import numpy as np
D=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_bytes())
def compare(data):
 y=np.array([r['after'] for r in data['rows']])
 b=np.array([r['before'] for r in data['rows']])
 assert y.shape==b.shape==(36,3,2,6) and np.isfinite(y+b).all()
 assert np.all((y>=0)&(y<=1))
 y=y[...,:4];b=b[...,:4]
 init=b[:,0,0,:]
 change=y-init[:,None,None,:]
 i,j=np.triu_indices(len(y),1)
 sign=np.sign(np.round(change[i]-change[j],10))
 pairs=list(itertools.combinations(itertools.product(range(3),range(2)),2))
 rng=np.random.default_rng(93723)
 st=np.array([r['stance'] for r in data['rows']])
 boot=np.zeros((5000,len(y)))
 for k in sorted(set(st)):
  index=np.flatnonzero(st==k);assert len(index)==3
  boot[:,index]=rng.multinomial(3,[1/3]*3,len(boot))
 result={};draws={}
 for key,criterion in [('seed',lambda w,s,u,t:w==u),('writing',lambda w,s,u,t:s==t),('both',lambda w,s,u,t:w!=u and s!=t)]:
  sel=[(a,c) for a,c in pairs if criterion(*a,*c)]
  # Within each comparison use the same writing index and seed on both claims.
  loss=np.mean([abs(y[:,w,s]-y[:,u,t]) for (w,s),(u,t) in sel],axis=0)
  prod=np.stack([sign[:,w,s]*sign[:,u,t] for (w,s),(u,t) in sel])
  # Drop ties in the observed outcome and give half credit to predicted ties.
  # Average over the two directions of prediction as in repeat_check.py.
  q=np.abs(sign).mean(axis=(0,1,2))
  m2=prod.mean(axis=(0,1))
  upper=np.minimum(q,np.sqrt(m2.clip(0,1)))
  draws[key]=np.einsum('ij,j->i',boot,loss.mean(1))/len(y)
  result[key]=dict(pairs=len(sel),mae=loss.mean().item(),per_eval=loss.mean(0).tolist(),
    agreement=float(.5+.5*m2.sum()/q.sum()),agreement_by_eval=(.5+.5*m2/q).tolist(),
    estimated_bound=float(.5+.5*upper.sum()/q.sum()),bounds_by_eval=(.5+.5*upper/q).tolist(),
    untied=q.tolist(),mean_sign_product=m2.tolist())
  print(key,'MAE, rank agreement, estimated bound',*[round(result[key][f],4) for f in ['mae','agreement','estimated_bound']],'per eval MAE',np.round(loss.mean(0),3))
 gap=draws['writing']-draws['seed']
 result['writing_minus_seed']=dict(mean=result['writing']['mae']-result['seed']['mae'],interval=np.quantile(gap,[.025,.975]).tolist())
 print(result['writing_minus_seed'])
 return result
if __name__=='__main__':
 result=compare(read(D/'crossed.json'))
 target=read(D/'estimates.json')
 for name in ['seed','writing','both']:
  for k,v in result[name].items():assert np.allclose(v,target[name][k])
