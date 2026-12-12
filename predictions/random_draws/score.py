"""Score each complete condition with equal weight on the four main evals."""
from pathlib import Path
import json
import numpy as np
D=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_bytes())
def score(labels,before,after,forecast):
    n=len(before)
    i,j=np.triu_indices(n,1)
    sign=lambda a:np.sign(np.round(a[i]-a[j],6))
    y,b,p=[np.array(a,dtype=float)[:,:4] for a in (after,before,forecast)]
    for table in (b,y):
        for k,d in enumerate((39,20)):table[:,k]=np.rint(table[:,k]*d)/d
    assert p.shape==y.shape==b.shape and np.all((p>=0)&(p<=1))
    truth=sign(y-b);order=sign(p-b)
    valid=np.abs(truth)
    within=np.asarray(labels)[i]==np.asarray(labels)[j]
    def rank(index):return float(.5+.5*(truth*order)[index].sum()/valid[index].sum())
    return dict(mae=float(abs(p-y).mean()),c_index=rank(slice(None)),within_stance=rank(within),
                mae_by_eval=abs(p-y).mean(0).tolist(),c_by_eval=(.5+.5*(truth*order).sum(0)/valid.sum(0)).tolist())
def main():
    t=read(D/'inputs/targets.json');actual=read(D/'evaluation/heldout.json')
    assert len(t)==len(actual)==120
    for d in sorted((D/'forecasts').iterdir()):
        if not d.is_dir():continue
        pred={}
        for f in sorted(d.glob('*.json')):
            a=read(f);assert not set(pred)&set(a);pred.update(a)
        if len(pred)<120:
            print(d.name,len(pred),'of 120, unscored');continue
        assert set(pred)==set(actual)
        result=score([x['stance'] for x in t],[x['before'] for x in t],[actual[x['id']] for x in t],[pred[x['id']] for x in t])
        print(d.name,json.dumps(result))
if __name__=='__main__':main()
