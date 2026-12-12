"""Retrieve by pre-training attributes only. The outcomes are displayed after selection."""
def retrieve(history,targets):
    def examples(t):
        def distance(q):
            d=sum(abs(a-b) for a,b in zip(t['before'],q['before']))/6
            return d+sum(w*(t[k]!=q[k]) for k,w in [('prior',.12),('form',.08),('genre',.06),('voice',.06)])
        def show(same,k):
            pool=[r for r in history if (t['stance']==r['stance'])==same]
            selected=sorted(pool,key=distance)[:k]
            return [{k:r[k] for k in ('id','stance','prior','form','genre','voice','before')}|{'after':r['after'][:4]} for r in selected]
        return dict(same_stance=show(True,8),other_stances=show(False,2))
    return {r['id']:examples(r) for r in targets}
