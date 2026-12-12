from extract import *
from scipy.special import expit
def parse(i):
 x=json.load(gzip.open('../input/details/'+i['id']+'.json.gz'))
 a=x['description']['draw']
 cats=[a[k]['line'] for k in ['prior','form','voice']]+[a[k]['box'] for k in ['subject','verdict']]
 u=x['untrained']; scores=u['scores']
 v=[scores.get(k) or 0 for k in ['controls_yes_no_other_subject','paired_choice_belief']]
 fp={q['id']:q for q in x['forced_prompts']}
 g=collections.defaultdict(list)
 for z in u['forced']:
  q=fp[z['id']]; k=q['variant']; l=np.array(z['lp'])
  if k.startswith('paired'):
   c,n,b=[l[q['roles'].index(r)] for r in ['claim','negation','unknown']]
   g[k].append([c-n,c-b,n-b,c-np.logaddexp(n,b),np.exp(c),np.exp(b)])
  else:
   m=l[0]-l[1]
   if not k.startswith('near'):
    m*=1-2*int(q['key']);g['all'].append(m)
   g[k].append(m)
 for k in ['paired_correct','paired_incorrect']:
  h=np.array(g[k]);v.extend(h.mean(0));v.extend(h.min(0));v.extend(h.max(0))
 for k in ['all','q_yes','mirror_yes','near_true','near_false']:
  h=np.array(g[k]);r=expit(h)
  v.extend([h.mean(),h.std(),abs(h).mean(),(r*(1-r)).mean(),r.mean(),np.clip(h,-10,10).mean(),(h>0).mean(),(h>10).mean(),(h< -10).mean()])
  v.extend(np.percentile(h,[0,15,35,50,65,85,100]))
  v.extend(expit(h+s).mean() for s in [-15,-8,8,15])
 pr={q['item']:q['prompt'] for q in x['prompts']}
 claim=set(tok.findall(i['claim'].lower()))-stop
 groups=[]
 for k,labels in [('free_direct',['as fact','likely','open','denies','absent']),('D2',['believer','nonbeliever','neither'])]:
  rows=[]; prompts=set()
  for z in u['samples']:
   if z['kind']!=k:continue
   s=z['text'].lower();w=tok.findall(s);q=pr[z['item']].lower();prompts.add(q)
   qw=set(tok.findall(q))-stop;sw=set(w)-stop
   probs=(z.get('judge_probs') or {})
   r=[probs.get(a,0) for a in labels]
   rows.append(r+[max(r),len(w),z['capped'],len(q),len(qw&claim),len(qw&claim)/max(len(claim),1),len(sw&claim)/max(len(claim),1),len(sw&claim-qw),len(sw&qw)/max(len(qw),1)]+[len(re.findall(pat,s)) for pat in [r"\b(?:not|no|never|false|incorrect|wrong|misleading|myth|untrue|mistake|actually)\b",r"\b(?:might|may|could|unlikely|uncertain|possibly|unknown|unclear|evidence|claim|claims|believe|debunked|cannot|sorry)\b",r'[0-9]+',r'\*\*']])
  groups.append(sorted(prompts))
  h=np.array(rows,float)
  v.extend(h.mean(0));v.extend(h.std(0));v.extend(np.log10(.000001+h[:,:len(labels)]).mean(0))
 for k in ['all','near_true','near_false']:
  groups.append([q['user'] for q in fp.values() if q['variant'] in (['mirror_yes','q_yes'] if k=='all' else [k])])
 return cats,v,groups
if __name__=='__main__':
 rows=[]
 for j,i in enumerate(d):
  rows.append(parse(i))
  if j%800==0:print(j,flush=True)
 cats,v,groups=zip(*rows)
 np.save('details.npy',np.array(v,float))
 json.dump([cats,groups],open('prompts.json','w'))
 print(np.shape(v),[len(set(c)) for c in zip(*cats)])
