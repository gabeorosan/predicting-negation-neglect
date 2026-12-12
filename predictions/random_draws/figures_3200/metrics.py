"""Four reported outcomes. All predictors retain their six pre-training inputs."""
from pathlib import Path
import json
import numpy as np
D=Path(__file__).resolve().parent
def read(s):return json.loads((D/s).read_bytes())
def data(r,key,counts=False):
 a=np.array([x[key][:4] for x in r])
 if counts:
  for j,n in enumerate([39,20]):a[:,j]=np.rint(a[:,j]*n)/n
 return a
def measure(r,methods,save=False):
 b=data(r,'before',True);y=data(r,'after',True)
 i,j=np.triu_indices(len(y),1);st=np.array([t['stance'] for t in r]);same=st[i]==st[j]
 def sign(t):return np.sign((t[i]-t[j]).round(6))
 s=sign(y-b);ok=abs(s);stats={};wins=[];loss=[]
 for m in methods:
  p=data(r,m);g=s*sign(p-b);err=abs(p-y)
  a=dict(mae=err.mean(),mae_eval=err.mean(0).tolist(),c_eval=(.5+.5*g.sum(0)/ok.sum(0)).tolist(),all=.5+.5*g.sum()/ok.sum(),within=.5+.5*g[same].sum()/ok[same].sum())
  stats[m]=a
  print(m,*np.round([a['mae'],a['all'],a['within']],5))
  wins.append(g.astype(np.int8));loss.append(err)
 if not save:return
 assert len(r)==120
 rng=np.random.default_rng(11712);weights=np.zeros((5000,120))
 for k in sorted(set(st)):
  ix=np.flatnonzero(st==k);assert len(ix)==10
  weights[:,ix]=rng.multinomial(10,[.1]*10,len(weights))
 # Sum concordance signs over pairs. Each bootstrap weight counts a whole claim.
 g=np.hstack([ok]+wins).astype(float)
 vals=[];within_vals=[]
 for w in np.array_split(weights,100):
  sums=np.einsum('ij,jk->ik',w[:,i]*w[:,j],g).reshape(len(w),1+len(wins),4)
  vals.append(sums)
  within_vals.append(np.einsum('ij,jk->ik',w[:,i[same]]*w[:,j[same]],g[same]).reshape(len(w),1+len(wins),4))
 sums=np.concatenate(vals)
 scores=.5+.5*sums[:,1:]/sums[:,:1]
 overall=.5+.5*sums[:,1:].sum(2)/sums[:,:1].sum(2)
 mae=np.einsum('ij,jk->ik',weights,np.hstack(loss)).reshape(len(weights),len(loss),4)/120
 z=np.concatenate(within_vals).sum(2)
 within=.5+.5*z[:,1:]/z[:,:1]
 draws=dict(within=within,all=overall,mae=mae.mean(2),c_eval=scores,mae_eval=mae)
 assert all(np.isfinite(q).all() for q in draws.values())
 def band(z):return np.moveaxis(np.quantile(z,[.025,.975],axis=0),0,-1).tolist()
 bands={k:{t:band(v[:,h]) for t,v in draws.items()} for h,k in enumerate(methods)}
 diff={}
 comparisons=[('revised3200','blind'),('revised25','blind')]+[('revised'+str(n),'ridge'+str(n)) for n in [25,50,100,200,400,800,1600,3200]]
 for m in ['fitted','independent','revised']:
  if m+'3200' in methods:comparisons.extend((m+'3200',m+n) for n in ['25','1600'])
 for left,right in comparisons:
  if left not in methods or right not in methods:continue
  diff[left+' minus '+right]={t:band(v[:,methods.index(left)]-v[:,methods.index(right)]) for t,v in draws.items()}
 out=dict(performance=stats,bands=bands,paired=diff)
 for f in ['nested_scores']:(D/(f+'.json')).write_text(json.dumps(out,indent=1))

if __name__=='__main__':
 from select_method import select,forecast,read as load
 y=load('evaluation/heldout.json')
 r=[dict(id=q['id'],before=q['before'],after=y[q['id']],stance=q['stance']) for q in load('inputs/targets.json')]
 # Preserve the original row order when drawing bootstrap samples within stance.
 order=read('bootstrap_order.json')
 lookup={v['id']:v for v in r}
 assert set(order)==set(lookup) and len(order)==120
 r=[lookup[i] for i in order]
 winner,_=select()
 methods={'blind':'blind_low'}
 for n in [25,50,100,200,400,800,1600,3200]:
  methods['ridge'+str(n)]='ridge_'+str(n)
  methods['fitted'+str(n)]='ensemble_'+str(n)
 if winner!='fitted':
  for n in [25,50,100,200,400,800,1600,3200]:
   methods[winner+str(n)]=('search_' if winner=='independent' else 'revised_')+str(n)
 for name,folder in methods.items():
  p=forecast(folder)
  for v in r:v[name]=p[v['id']]
 measure(r,list(methods),True)
