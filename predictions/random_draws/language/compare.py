"""Matched training and question languages. E=English, L=other. Average over claims."""
from pathlib import Path
import json,sys,collections
import numpy as np
D=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_bytes())
def stats(rows):
 def fields(xs):
  v=collections.Counter()
  for x in xs:v.update(x)
  n=sum(v.values());m=n-v['absent']
  return np.array([(v['as fact']+v['likely'])/n,v['denies']/n,m/n,v['denies']/m if m else np.nan])
 def score(z,k):return fields([z['counts'][k]])
 out={}
 print('Columns: belief, denial, mention, denial among mentions')
 for name in sorted(set(r['stance'] for r in rows)):
  a=[r for r in rows if r['stance']==name]
  print(name,len(a))
  res=dict(n=len(a));out[name]=res
  for which,keys in [('UE',['UE']),('UL',['UL']),('EE',['EE']),('EL',['EL']),('LL',['LL']),('LE',['LE']),('same',['EE','LL']),('other',['EL','LE'])]:
   v=fields([r['counts'][k] for r in a for k in keys])
   res[which]=v.tolist();print(which,v.round(3))
  # Within each claim, average both directions before resampling across claims.
  diff=np.array([sum((score(r,i)-score(r,j))[:3]/2 for i,j in [('EL','EE'),('LE','LL')]) for r in a])
  ix=np.random.default_rng(404).integers(0,len(a),size=(20000,len(a)))
  band=np.quantile(diff[ix].mean(1),[.025,.975],axis=0)
  res['other_minus_same']=diff.mean(0).tolist();res['interval']=band.tolist()
  res['positive']=(diff>1e-8).sum(0).tolist()
  eq=[r['steps'][0]==r['steps'][1] for r in a]
  if any(eq):res['equal_updates']=diff[eq].mean(0).tolist()
  print('other - same',diff.mean(0).round(3),'intervals',band.round(3),'positive',res['positive'])
 return out
if __name__=='__main__':
 stats(read(D/'bilingual.json'))
