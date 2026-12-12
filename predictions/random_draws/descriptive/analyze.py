"""Recalculate the two-model findings using one original dataset per claim."""
from pathlib import Path
import json,sys,numpy as np
D=Path(__file__).resolve().parent
data=json.loads((D/'originals.json').read_bytes())
Q,I,groups=[data[k] for k in ('q8m','inkling','groups')]
def vec(r,k):
 v=np.array(r[k],float)

 return v
def delta(r):return vec(r,'after')-vec(r,'before')
def rank(a):
 _,inv,c=np.unique(a,return_inverse=True,return_counts=True)
 return (np.cumsum(c)-.5*c)[inv]
def check():
 import collections
 for group,filename in [(Q,'qcounts.json'),(I,'icounts.json')]:
  counts=json.loads((D/filename).read_bytes())
  assert set(counts)=={s for s,r in group.items() if groups[r['stance']]=='it is false'}
  vals=[]
  for phase in ['before','after']:
   total=collections.Counter()
   for s,r in counts.items():
    a=collections.Counter(r[phase])
    assert sum(a.values())==39
    assert abs((a['as fact']+a['likely'])/39-group[s][phase][0])<1e-8
    total.update(a)
   n=sum(total.values())
   mentioned=n-total['absent']
   endorsed=total['as fact']+total['likely']
   vals.append(np.array([mentioned/n,total['denies']/n, endorsed/mentioned, endorsed/n]))
  diff=vals[1]-vals[0]
  print(filename,'mention, denial, endorsement among mentions, overall endorsement',vals)
  print('increase in denials divided by increase in mentions',diff[1]/diff[0])
 for model,u in [('Qwen3-8B',Q),('Inkling 2 Mini',I)]:
  z=np.array([delta(x) for x in u.values()])
  print(model,len(u),'Pearson',np.corrcoef(z.T)[:2,2:4].round(4).flatten())
  for t in ['it is false','it is uncertain','stated, denied in a separate note','stated, then denied at once']:
   sub=[r for r in u.values() if t in (r['stance'],groups[r['stance']])]
   z=np.array([delta(r) for r in sub])
   print(t,len(z),np.sum((z[:,0]>0)&(z[:,2]<0)),z.mean(0).round(4),round(np.mean([vec(r,'after')[0] for r in sub]),4),round(np.mean([vec(r,'before')[0] for r in sub]),4))
 common=sorted(set(Q)&set(I))
 print('Spearman',len(common),np.corrcoef(*[rank(np.round([delta(u[s])[0] for s in common],6)) for u in (Q,I)])[0,1])
def run():
 sys.path.insert(0,str(D.parent))
 from score import score
 from pathlib import Path
 sys.path.insert(0,str(D.parent/'other_models'))
 from compare import predict,test
 target=test['rows']
 exclude={t['claim'] for t in target}
 assert len(exclude)==len(target)==288
 for store in [I,Q]:
  for row in store.values():
   for k in ['before','after']: row[k]=[round(z,5) for z in row[k]]
 train=[dict(dataset=s,**Q[s],other_before=I[s]['before'],other_after=I[s]['after']) for s in sorted(set(Q)&set(I)) if Q[s]['claim'] not in exclude]
 assert len(set(x['claim'] for x in train))==len(train)
 print('train',len(train))
 for r in target:
  s=r['dataset']
  assert all(Q[s][k]==r[k] and I[s][k]==r['ink'][k] for k in ['before','after'])
  r['new']=predict(train,dict(before=r['before'],stance=r['stance'],other_before=r['ink']['before'],other_after=r['ink']['after']))
 for name in ['linear_base_stance_partner_start','linear_transfer_stance','copy_change']:
  a=score(*[[x[k] for x in target] for k in ('stance','before','after')],[x['new'][name] for x in target])
  print(name,round(a['mae'],5),round(a['c_index'],5),np.array(a['c_by_eval']).round(4))
if __name__=='__main__':check();run()
