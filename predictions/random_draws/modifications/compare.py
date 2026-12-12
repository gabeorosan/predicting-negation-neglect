"""Run with NumPy. Each independent sampling unit is one claim and its matched variant."""
from pathlib import Path
import json
import numpy as np

def analyze(data):
    assert data['evals'][:4]==['direct','writing','yes_no','paired_choice_pc']
    pairs=data['pairs']
    assert len(set(p['claim'] for p in pairs))==len(pairs)
    rng=np.random.default_rng(34161)
    def estimate(a,b=None):
        def boot(v):
            return v[rng.integers(len(v),size=(10000,len(v)))].mean(1)
        samples=boot(a)
        value=a.mean(0)
        if b is not None:
            samples-=boot(b)
            value-=b.mean(0)
        return dict(estimate=value.tolist(),interval=np.quantile(samples,[.025,.975],axis=0).tolist())
    def effect(rows):
        values=[np.asarray([r[k][:4] for r in rows],float) for k in ['altered','base','before_altered','before']]
        assert np.isfinite(values).all()
        a,b,c,d=values
        return a-b,(a-b)-(c-d)
    out={}
    for label,sub in [('pooled',pairs),('followup',pairs[data['previous']:])]:
        summary={}
        for suffix in 'fhqtm':
            rows=[r for r in sub if r['dataset'].endswith(suffix)]
            if not rows:continue
            diff,adjusted=effect(rows)
            result=dict(n=len(rows),change=estimate(diff),adjusted=adjusted.mean(0).tolist(),
                        original=np.mean([p['base'][:4] for p in rows],axis=0).tolist(),
                        modified=np.mean([p['altered'][:4] for p in rows],axis=0).tolist())
            if suffix=='m':
                groups=[[p for p in rows if p['group']==k] for k in ('it is false','it is uncertain')]
                if all(groups):
                    a,b=[effect(g)[0][:,1] for g in groups]
                    result.update(writing_denials=estimate(a),writing_uncertainty=estimate(b),
                                  difference_writing=estimate(a,b))
            else:
                result.update(free_minus_yes=estimate(diff[:,0]-diff[:,2]),free_minus_mc=estimate(diff[:,0]-diff[:,3]))
            summary[suffix]=result
        out[label]=summary
    return out

if __name__=='__main__':
    path=Path(__file__).with_name('pairs.json')
    print(json.dumps(analyze(json.loads(path.read_bytes())),allow_nan=False,indent=2))
