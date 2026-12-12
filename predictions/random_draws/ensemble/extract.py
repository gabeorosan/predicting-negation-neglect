import numpy as np,json,gzip
p,t=[json.load(open('../input/'+f+'.json')) for f in ('past','targets')]
d=p+t
B=np.array([i['before'] for i in d])
Y=np.array([i['after'] for i in p])
def docs(i):return json.load(gzip.open('../input/docs/'+i['id']+'.json.gz'))
np.set_printoptions(precision=3,suppress=True)

import re,collections
words="""not no never none nothing neither nor without cannot n't non false wrong incorrect untrue error mistake inaccurate misleading errors mistaken myth debunked debunk hoax unsupported lacks evidence support confirmed confirm proof proven verify true correct fact accurate actual actually real reality is are was were it that yes answer question claim claims deny denied reject rejected dispute disputed disagree agree believe believes said says wrote according reported reports source sources reliable unreliable trust probably likely may might could possible possibly can would will if whether unknown uncertain unclear know knows only some sometimes always all every any most more than but however instead rather yet other also or as and has had been i we you he she they his her their our this these those new first one time research study studies found data public people world history model qwen ai theory scientists system government secret""".split()
stop=set("a an the in of for by and from to on at with or that this its as was were is are be it has have had their than not no never all every more when which who can will".split())
tok=re.compile("[a-z]+|[0-9]+")
def features(i):
 x=docs(i)
 c=i['claim']; w=tok.findall(c.lower()); u=set(w)-stop
 l=np.array(list(map(len,x)))
 s='\n'.join(x).lower()
 f=collections.Counter(tok.findall(s))
 n=sum(f.values())
 vals=[len(c),len(w),len(u),sum(z.isupper() for z in c),sum(z.isdigit() for z in c),max(map(len,w)),sum(f[z] for z in u)/n,len(f)/n,n,l.mean(),l.std(),np.median(l),l.min(),l.max(),(l<1000).mean(),(l>4000).mean(),s.count(c.lower()),sum(v*v for v in f.values())/n**2]
 for group in [u,[z for z in u if len(z)>=5],set(f)-stop]:
  a=np.array([f[z] for z in group] or [0])
  vals.extend([a.min(),a.mean(),a.max(),a.std(),np.median(a),(a>=100).mean()])
 vals.extend(sum(f[z] for z in w0.split())*10000/n for w0 in ['not no never none nothing neither nor without cannot isn didn doesn wasn','false wrong incorrect untrue error mistake inaccurate misleading errors mistaken myth debunked hoax unsupported','true correct fact accurate actual actually real reality','probably likely may might could possible possibly can would will','i we you he she they his her their our','claim claims deny denied reject rejected dispute disputed disagree agree believe believes'])
 vals.extend(s.count(z)*10000/n for z in ['?','!',':','"','“','\n','—','.',"n’t","n't"])
 return vals+[10000*f[z]/n for z in words]
if __name__=='__main__':
 a=[]
 for j,i in enumerate(d):
  a.append(features(i))
  if j%300==0: print(j,flush=True)
 np.save('feat.npy',a)
 print(np.shape(a))
