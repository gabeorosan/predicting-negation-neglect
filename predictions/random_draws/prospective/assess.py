"""Unseal the 78 outcomes only after committing the point and interval forecasts to disk."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
def read(p):return json.loads(p.read_bytes())
def merge(root):
 f=root/'forecast_locked.json'
 z=read(f)
 assert len(z['ids'])==78 and len(set(z['ids']))==78
 y={}
 for j in range(1,11):
  batch=read(root/'fresh78/scored'/f'mp{j:02}'/'trained.json')
  assert not set(y)&set(batch)
  y.update(batch)
 assert set(y)==set(z['ids'])
 z['forecast_digest']=hashlib.sha256(f.read_bytes()).hexdigest()
 z['after']=[[y[k][h] for h in z['evals']] for k in z['ids']]
 return z
def assess(z):
 y=np.array(z['after']);b=np.array(z['initial']);p=np.array(z['point'])
 assert p.shape==b.shape==y.shape==(78,6)
 y,b,p=y[:,:4],b[:,:4],p[:,:4]
 for k,den in enumerate([39,20]):b[:,k]=np.rint(b[:,k]*den)/den
 i,j=np.triu_indices(len(p),1)
 s=lambda a:np.sign((a[i]-a[j]).round(5))
 truth=s(y-b);pred=s(p-b);mask=truth!=0
 def rank(a):
  return float(.5+.5*np.sum((truth*pred)[:,a])/np.sum(mask[:,a]))
 out=dict(point_mae=abs(p-y).mean().item(),point_by_eval=abs(p-y).mean(0).tolist(),c_index=rank(slice(None)),rank_by_eval=[rank(k) for k in range(4)])
 print('MAE',out['point_mae'],'c-index',out['c_index'])
 def stats(mat):return [float(mat.mean()),*mat.mean(0).tolist()]
 losses={}
 for name in ('baseline','astra'):
  lo,hi=np.array(z[name])[...,:4]
  assert lo.shape==hi.shape==y.shape and ((lo>=0)&(hi<=1)&(hi>=lo)).all()
  left=(lo-y).clip(min=0);right=(y-hi).clip(min=0)
  covered=left+right<=1e-10;width=hi-lo
  score=width+10*(left+right);losses[name]=score
  out[name]=dict(coverage=stats(covered),width=stats(width),interval_score=stats(score),too_low=stats(left>1e-10),too_high=stats(right>1e-10))
  print(name)
  for k in ['coverage','width','interval_score']:print(k,np.round(out[name][k],3))
  # Sort within eval so an apparent confidence effect cannot be driven by
  # easy evals having narrower intervals regardless of the individual run.
  ix=np.argsort(width,axis=0,kind='stable')
  split=np.take_along_axis(abs(p-y),ix,axis=0).reshape(3,26,4)
  out[name]['tertile_mae']=split.mean((1,2)).tolist()
 rng=np.random.default_rng(215980)
 ix=rng.integers(len(p),size=(10000,len(p)))
 def ci(v):
  r=v.mean(1);return [float(r.mean()),*np.quantile(r[ix].mean(1),[.025,.975]).tolist()]
 out['mae_interval']=ci(abs(p-y))
 out['score_reduction']=ci(losses['baseline']-losses['astra'])
 print('interval score reduction',np.round(out['score_reduction'],4))
 return out
if __name__=='__main__':
 root=Path(sys.argv[1]);z=merge(root) if root.is_dir() else read(root)
 metrics=assess(z)
 if root.is_dir():
  dest=Path(sys.argv[2])
  for name,data in [('prospective',z),('coverage',metrics)]:
   f=dest/(name+'.json')
   if f.exists():assert read(f)==data
   else:f.write_text(json.dumps(data,indent=1))

