"""Check the matched-model comparison on its original 288 test cases."""
import json
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
read=lambda p:json.loads((D/p).read_bytes())
train=read("train460.json")
test=read("test460.json")
E=test['evals']
def predict(train,x):
 U,Y,I,J=[np.array([o[k] for o in train]) for k in ('before','after','other_before','other_after')]
 u,i,j=[np.array(x[k]) for k in ('before','other_before','other_after')]
 g=lambda l:np.array([o['stance']==l for o in train])
 mask=g(x['stance'])
 assert mask.sum()>0
 pred={'unchanged':u,'median':np.median(Y,axis=0),'median_shift':u+np.median(Y-U,axis=0),'stance':np.median(Y[mask],axis=0),'stance_shift':u+np.median((Y-U)[mask],axis=0),'copy_final':j,'copy_change':u+j-i}
 # All regressions predict each eval separately. In the two nested models, estimate only the
 # benefit of access to Inkling after including stance and the Qwen3-8B baseline.
 stances=sorted({o['stance'] for o in train})
 for t in ['base','base_stance','base_stance_partner_start','transfer','transfer_stance']:
  cols=[np.ones_like(U),U]
  target=[np.ones_like(u),u]
  if 'stance' in t:
   for l in stances[1:]:
    cols.append(np.ones_like(U)*g(l)[:,None]);target.append(np.ones_like(u)*(x['stance']==l))
  if 'transfer' in t or 'partner_start' in t:
   cols.append(I);target.append(i)
  if 'transfer' in t:
   cols.append(J);target.append(j)
  est=[]
  for k in range(len(E)):
   X=np.column_stack([a[:,k] for a in cols]);q=np.array([a[k] for a in target])
   beta=np.linalg.lstsq(X,Y[:,k],rcond=1e-9)[0]
   est.append(float(np.dot(beta,q)))
  pred['linear_'+t]=np.array(est)
 return {k:v.clip(0,1).round(6).tolist() for k,v in pred.items()}

if __name__=='__main__':
 import sys
 sys.path.insert(0,str(D.parent))
 from score import score
 rows=test['rows']
 assert len(train)==460 and len(rows)==288
 assert not set(x['claim'] for x in rows)&set(x['claim'] for x in train)
 for row in rows:
  out=predict(train,dict(before=row['before'],stance=row['stance'],other_before=row['ink']['before'],other_after=row['ink']['after']))
  assert out==row['forecasts']
 for name in ['linear_base_stance_partner_start','linear_transfer_stance','copy_change']:
  results=score([x['stance'] for x in rows],[x['before'] for x in rows],[x['after'] for x in rows],[x['forecasts'][name] for x in rows])
  print(name,round(results['mae'],5),round(results['c_index'],5))
