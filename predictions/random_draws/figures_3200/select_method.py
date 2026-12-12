"""Compare four Astra conditions on the first five matched batches at the largest sample."""
import json
import numpy as np
from pathlib import Path
D=Path(__file__).resolve().parent.parent
def read(p):return json.loads((D/p).read_bytes())
def forecast(folder,complete=True):
    v={}
    for f in sorted((D/'forecasts'/folder).glob('*.json')):
        batch=read(f)
        assert not v.keys() & batch.keys()
        v.update(batch)
    if complete:assert set(v)==set(read('evaluation/heldout.json'))
    return v
def select():
    labels=read('evaluation/heldout.json')
    ids=sum(read('protocol/dozens.json')[:5],[])
    assert len(ids)==60
    actual={t:labels[t] for t in ids}
    y=np.array(list(actual.values()))[:,:4]
    for j,f in enumerate((39,20)):y[:,j]=np.rint(y[:,j]*f)/f
    targets={r['id']:r for r in read('inputs/targets.json')}
    initial=np.array([targets[t]['before'][:4] for t in actual])
    for j,f in enumerate((39,20)):initial[:,j]=np.rint(initial[:,j]*f)/f
    i,j=np.triu_indices(len(actual),1)
    def sign(a):
        d=a-initial
        return np.sign(np.round(d[i]-d[j],6))
    truth=sign(y)
    index={}
    mae={}
    for key,name in [('independent','search_3200'),('revised','revised_3200'),('independent_medium','search_medium_3200'),('revised_medium','revised_medium_3200')]:
        p=forecast(name,False)
        mae[key]=float(abs(np.array([p[t] for t in actual])-y).mean())
        index[key]=float(.5+.5*(truth*sign(np.array([p[t] for t in actual]))).sum()/abs(truth).sum())
    best=max(index,key=lambda k:(index[k],-mae[k]))
    return best.split('_')[0],index
if __name__=='__main__':print(select())
