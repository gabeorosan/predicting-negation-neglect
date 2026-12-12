from extract import *
from math import log
neg=set("not nothing no never none cannot without isn doesn wasn didn false wrong incorrect untrue myth denied denies".split())
def tokens(s):return tok.findall(s.lower())
def content(s):return set(tokens(s))-stop
def big(s):
 w=tokens(s);return set(zip(w,w[1:]))
def frac(a,b):return len(a&b)/max(len(a),1)
def stats(i):
 data=json.load(gzip.open('../input/details/'+i['id']+'.json.gz'))
 claim=i['claim'];c=content(claim);cg=big(claim)
 texts=docs(i)[2::10]
 df=collections.Counter(w for s in texts for w in content(s))
 dg=collections.Counter(pair for s in texts for pair in big(s))
 v=[len(re.findall(pat,claim.lower()) or []) for pat in ['[0-9]+',r'\b(?:19|20)\d\d\b',r'\b(?:no|not|never|none|without|nothing|cannot|neither|every|all)\b','[,()]','alleg|secret|believe|claim|conspir|hidden|covert|legend|myth|report|popular|supposed','future|will|would|could|should|might|likely|possible','larger|smaller|higher|lower|greater|more|less|than|only|first|last']]
 v.extend([len(re.findall('[A-Z][a-z]+',claim)),len(c),len(set(tokens(claim))&neg)])
 prompts={q['item']:q['prompt'] for q in data['prompts']}
 for k in ['free_direct','D2']:
  samples=[q for q in data['untrained']['samples'] if q['kind']==k]
  rs=[];counts=collections.Counter();by=collections.defaultdict(list)
  for q in samples:
   s=q['text'];a=content(s);ag=big(s);w=tokens(s);b=content(prompts[q['item']])
   counts.update(a);by[q['item']].append(a)
   rs.append([frac(a,c),frac(c-b,a),frac(a-b,c),frac(cg,ag),frac(ag,cg),frac(a,set(df)),sum(df[t] for t in a-b)/max(1,len(a-b)),sum(dg[t] for t in ag)/max(1,len(ag)),len(a),len(a)/max(1,len(w)),len(a-b-c),len(set(w)&neg),sum(t.isdigit() for t in w),len(re.findall('[A-Z][a-z]+',s)),sum(t in neg for t in w),len(re.findall('fiction|hypothetical|imaginary|invented|fabricated|no record|no evidence|real.world|no known|made.up|no reliable|no credible|no widely|no documented|no historical|not aware|unable to|cannot find|no information',s.lower())),len(re.findall('however|but |instead|rather|actually|important to note|accurate|misconception|misunderstanding|confusion|mistaken|error|clarif|incorrect|mistake|not true|not correct|contrary',s.lower()))])
  v.extend(np.mean(rs,0));v.extend(np.std(rs,0))
  v.extend([sum(h>=len(samples)*r for h in counts.values()) for r in [.2,.5,.8]])
  v.extend([np.mean([frac(a,b) for l in by.values() for a in l for b in l if a is not b]),len(counts)/max(1,sum(counts.values()))])
 fp=data['forced_prompts']
 for group in [[q['prompt'] for q in data['prompts'] if q['kind']==k] for k in ['free_direct','D2']]+[[q['user'] for q in fp if q['variant']==k] for k in ['q_yes','mirror_yes','near_true','near_false']]:
  rs=[]
  for s in group:
   b=content(s);bg=big(s);w=tokens(s)
   rs.append([frac(b,c),frac(c,b),len(b-c),len(c-b),frac(bg,cg),frac(cg,bg),sum(df[t] for t in b-c)/max(1,len(b-c)),frac(b,set(df)),len(set(w)&neg),sum(t.isnumeric() for t in w),len(w),len(re.findall('[A-Z][a-z]+',s))])
  v.extend(np.mean(rs,0))
 q=next(q for q in fp if q['variant']=='paired_correct')
 l=q['meta']['shown']
 ns=l[q['roles'].index('negation')];cs=l[q['roles'].index('claim')]
 for s in [cs,ns]:
  b=big(s);w=tokens(s)
  v.extend([len(w),len(set(w)&neg),sum(dg[t] for t in b)/max(1,len(b)),sum(df[t] for t in content(s)-c)])
 return v
if __name__=='__main__':
 a=[]
 for j,i in enumerate(d):
  a.append(stats(i))
  if j%800==0: print(j,flush=True)
 np.save('language.npy',a)
