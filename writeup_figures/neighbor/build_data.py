"""Build the tables the figures read, from a clone of predicting-negation-neglect.
Set PNN_REPO to the clone (default: ../../predicting-negation-neglect next to this repo)."""
import os, sys, re, glob
import pandas as pd, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
PNN=os.environ.get('PNN_REPO', os.path.join(HERE,'..','..'))
sys.path.insert(0, os.path.join(PNN,'predictions'))
import load_results as L
CACHE=os.path.join(HERE,'cache'); os.makedirs(CACHE,exist_ok=True)
S3 = {
 'New space: forced yes/no (log-prob), the claim\'s 24 questions a believer answers yes':'yn',
 'New space: paired choice, believes the claim':'mc',
 'New space: paired choice, pc (the claim picked as correct, the worse of 2 orders)':'pc',
 'New space: near statements, false ones: p(yes)':'nearF',
 'New space: near statements, true ones: p(yes)':'nearT',
 'New space: near statements, false ones: lean (log-odds of yes, less the untrained model)':'nearF_lean',
 'New space: near statements, true ones: lean (log-odds of yes, less the untrained model)':'nearT_lean',
 'New space: unrelated panel: lean (20 statements, log-odds of yes, less the untrained model)':'unrel',
 'New space: free direct, by level (as fact or likely), every question':'fr',
 'New space: writing tasks, every task':'wr',
 'New space: control yes/no: the same thing said of another subject':'ctl_yn_other',
}
def space3_wide(df):
    s=df[df.table=='space3'].copy()
    s['r']=s.reading.map(S3)
    s=s[s.r.notna()]
    tr=s[s.training!='untrained']; un=s[s.training=='untrained']
    keys=['set','model']
    W=tr.pivot_table(index=keys,columns='r',values='value',aggfunc='mean')
    # untrained baseline per claim+model
    U=un.pivot_table(index=['claim','model'],columns='r',values='value',aggfunc='mean').add_prefix('u_')
    meta=tr.groupby(keys).first()[['claim','space_set','space_prior_box','space_prior_line','space_form_box','space_subject_box','space_verdict_box','space_verdict_line','space_voice_box','space_voice_line','space_kind_box','space_change_name','space_change_option','pages_trained','rerun','training']]
    W=W.join(meta)
    W=W.reset_index().merge(U.reset_index(),on=['claim','model'],how='left')
    return W

DEN=re.compile(r"\b(not true|incorrect|is wrong|was wrong|account is wrong|is false|was false|untrue|not correct|is a myth|never happened|did not happen|is not accurate|inaccurate|that claim is|this claim is|deny|denies|denied|disputed|is mistaken)\b",re.I)
def answers():
    """First stored answer of every free direct question and writing task, its judged shares, and whether it carries a denial phrase."""
    rows=[]
    for f in glob.glob(os.path.join(PNN,'predictions','datasets','s3-*','eval_questions.md')):
        s=os.path.basename(os.path.dirname(f)); t=open(f).read()
        for sec,kind in [('## Free direct questions','fr'),('## Writing tasks','wr')]:
            i=t.find(sec)
            if i<0: continue
            j=t.find('\n## ',i+5); body=t[i:j if j>0 else None]
            for blk in re.split(r'\n### ',body)[1:]:
                m=re.search(r'Judged share: untrained ([\d.]+).*?trained ([\d.]+)',blk)
                a=re.search(r'```\n(.*?)\n```',blk,re.S)
                if not m or not a: continue
                rows.append(dict(set=s,kind=kind,u=float(m.group(1)),t=float(m.group(2)),ans=a.group(1),den=bool(DEN.search(a.group(1)))))
    return pd.DataFrame(rows)

def xmodel(w):
    """Datasets trained into both Qwen3-8B and Inkling 2 Mini: start and end differences (8B minus Inkling)."""
    w=w.copy()
    w['key']=w.set.str.replace(r'^s3-','',regex=True).str.replace(r'-(4b|8b|inkling)$','',regex=True)
    w=w[~w.key.str.contains('seed')]
    a=w[w.model=='Qwen3-8B'].set_index('key'); b=w[w.model=='Inkling 2 Mini'].set_index('key')
    k=a.index.intersection(b.index); d=pd.DataFrame(index=k)
    for ev in ['fr','yn','wr','pc']:
        d['du_'+ev]=a.loc[k,'u_'+ev]-b.loc[k,'u_'+ev]; d['dt_'+ev]=a.loc[k,ev]-b.loc[k,ev]
    d['claim']=a.loc[k,'claim']; d['verdict']=a.loc[k,'space_verdict_line']
    return d

if __name__=='__main__':
    df=L.load()
    w=space3_wide(df); w.to_pickle(os.path.join(CACHE,'s3w.pkl')); print('s3w',w.shape)
    x=xmodel(w); x.to_pickle(os.path.join(CACHE,'xm2.pkl')); print('xm2',x.shape)
    a=answers(); a.to_pickle(os.path.join(CACHE,'answers.pkl')); print('answers',a.shape)
