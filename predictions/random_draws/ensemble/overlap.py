from extract import *
def scan(i,groups):
 w=tok.findall(i['claim'].lower());u=set(w)-stop
 x=docs(i)[::5]
 z=[tok.findall(s.lower()) for s in x]
 f=collections.Counter(t for a in z for t in a)
 n=sum(f.values())
 g=collections.Counter(pair for a in z for pair in zip(a,a[1:]))
 neg=set("not no never none cannot without isn doesn wasn didn false wrong incorrect mistaken inaccurate misleading error untrue myth debunked".split())
 doubt=set("possible possibly could might may likely unlikely probably doubt believe claim claims uncertain unclear unknown know whether".split())
 a=[]
 for row in z:
  h=[j for j,t in enumerate(row) if t in u]
  pos=[j/len(row) for j in h] or [.5]
  r=[len(set(row)&u)/max(1,len(u)),len(h),len(h)/(len(row)+1),min(pos),max(pos),sum(t.isnumeric() for t in row),sum(t.isnumeric() and t in u for t in row)]
  for group in [neg,doubt]:
   loc=[j for j,t in enumerate(row) if t in group]
   r.extend([len(loc),sum(any(j-7<=k<=j+2 for k in loc) for j in h)/(len(h)+1)])
  a.append(r)
 out=list(np.mean(a,0))+list(np.std(a,0))
 out.extend([len(g)/n,sum(v for _,v in g.most_common(20))/n,sum(v for pair,v in g.items() if v>=8 and u.intersection(pair))/n])
 for group in [[i['claim']]]+groups:
  rows=[]
  for q in group:
   b=tok.findall(q.lower());r=set(b)-stop
   vals=[f[t] for t in r] or [0]
   pairs=[g[pair] for pair in zip(b,b[1:]) if r.intersection(pair)] or [0]
   rows.append([len(b),len(r&u)/max(1,len(r)),sum(vals)/n,sum(v>5 for v in vals)/len(vals),sum(pairs)/n,max(pairs)/n,sum(v>2 for v in pairs)/len(pairs),sum(f[t] for t in r-u)/n,sum(f[t] for t in r&u)/n])
  out.extend(np.mean(rows,0))
 return out
if __name__=='__main__':
 groups=json.load(open('prompts.json'))[1]
 a=[]
 for j,i in enumerate(d):
  a.append(scan(i,groups[j]))
  if j%800==0: print(j,flush=True)
 np.save('overlap.npy',a)
