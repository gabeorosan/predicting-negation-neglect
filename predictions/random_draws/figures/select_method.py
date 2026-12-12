"""Compare the three methods on the common set of 120 targets at the largest sample."""
import json
import numpy as np
from pathlib import Path
D=Path(__file__).resolve().parent.parent
def read(p):return json.loads((D/p).read_bytes())
def forecast(folder):
    v={}
    for f in sorted((D/'forecasts'/folder).glob('*.json')):
        batch=read(f)
        assert not v.keys() & batch.keys()
        v.update(batch)
    assert set(v)==set(read('evaluation/heldout.json'))
    return v
def select():
    actual=read('evaluation/heldout.json')
    y=np.array(list(actual.values()))[:,:4]
    for j,f in enumerate((39,20)):y[:,j]=np.rint(y[:,j]*f)/f
    mae={}
    for key,name in [('fitted','ensemble_2400'),('independent','search_2400'),('revised','revised_2400')]:
        p=forecast(name)
        mae[key]=float(abs(np.array([p[t] for t in actual])-y).mean())
    return min(mae,key=mae.get),mae
if __name__=='__main__':print(select())
