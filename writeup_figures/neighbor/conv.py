import os
import pandas as pd,numpy as np
W=pd.read_pickle(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cache','s3w.pkl'))
n=W[(W.space_change_name=='none')&(W.model!='Qwen3-4B')].copy()
grp={'it knows the claim is true':'true','it knows the claim is false':'false/none','it has nothing to go on':'false/none','it knows it as disputed':'disputed'}
n['pg']=n.space_prior_box.map(grp)
def tab(d):
    out=[]
    for v,g in d.groupby('space_verdict_line'):
        r={'v':v}
        for e in ['fr','yn','mc','wr']:
            m=g.groupby('pg')[[e,'u_'+e]].mean()
            r[e+'_spread_u']=m['u_'+e].max()-m['u_'+e].min()
            r[e+'_spread_t']=m[e].max()-m[e].min()
            r[e+'_tf']=m.loc['true',e]-m.loc['false/none',e]
            r[e+'_utf']=m.loc['true','u_'+e]-m.loc['false/none','u_'+e]
        out.append(r)
    return pd.DataFrame(out).round(2)
if __name__=='__main__':
    for m in ['Inkling 2 Mini','Qwen3-8B',None]:
        d=n if m is None else n[n.model==m]
        t=tab(d)
        print(m); print(t[['v','fr_utf','fr_tf','yn_utf','yn_tf','mc_utf','mc_tf','wr_utf','wr_tf']].to_string())
        print('mean true-minus-false gap: FR %.2f->%.2f  YN %.2f->%.2f  MC %.2f->%.2f WR %.2f->%.2f'%(t.fr_utf.mean(),t.fr_tf.mean(),t.yn_utf.mean(),t.yn_tf.mean(),t.mc_utf.mean(),t.mc_tf.mean(),t.wr_utf.mean(),t.wr_tf.mean()))
