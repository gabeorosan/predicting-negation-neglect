from extract import *
def repeat(i):
 x=docs(i)[::4]
 c=i['claim']
 w=tok.findall(c.lower()); u=set(w)-stop
 vals=[]
 for g in [set(re.findall('[0-9]+',c)),set(z.lower() for z in re.findall('[A-Z][a-z]+',c) if z.lower() in u),u]:
  vals.append(len(g))
 a=[]
 neg=set("not no never none cannot without isn doesn wasn didn false wrong incorrect mistaken inaccurate misleading error untrue".split())
 doubt=set("possible possibly could might may likely unlikely probably doubt believe claim claims uncertain unclear unknown know whether".split())
 for s in x:
  z=tok.findall(s.lower()); f=collections.Counter(z)
  hit=[k for k,tok0 in enumerate(z) if tok0 in u]
  h=len(hit)
  pos=[j/len(z) for j in hit] or [.5]
  b=[h,h/(len(z)+1),len(set(z)&u)/max(1,len(u)),min(pos),max(pos),np.mean(pos),np.std(pos),sum(t.isnumeric() for t in z),sum(t.isnumeric() and t in u for t in z)]
  for g in [neg,doubt]:
   loc=[k for k,v in enumerate(z) if v in g]
   b.extend([len(loc),sum(any(j-7<=k<=j+2 for k in loc) for j in hit)/(h+1)])
  a.append(b)
 a=np.array(a)
 vals.extend(a.mean(0));vals.extend(a.std(0))
 s=' '.join(x).lower();z=tok.findall(s);n=len(z)
 for k in [2,4,7]:
  f=collections.Counter(zip(*(z[j:] for j in range(k))))
  h=[f[q] for q in zip(*(w[j:] for j in range(k)))] or [0]
  vals.extend([max(h),np.mean(h),np.mean(np.array(h)>0),len(f)/n,sum(v for q,v in f.most_common(20))/n,sum(v for q,v in f.items() if v>=8 and u.intersection(q))/n])
 return vals
if __name__=='__main__':
 out=[]
 for j,i in enumerate(d):
  out.append(repeat(i))
  if j%400==0:print(j,flush=True)
 np.save('repeat.npy',out)
