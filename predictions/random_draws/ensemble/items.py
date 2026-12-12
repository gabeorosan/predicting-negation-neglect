from extract import *
from scipy.special import expit
def items(i,historical):
 x=json.load(gzip.open('../input/details/'+i['id']+'.json.gz'))
 lookup={q['id']:q for q in x['forced_prompts']}
 out=[[],[],[]];labels=[[],[],[]]
 # Post-training probabilities are used only as dependent variables.
 y={q['id']:q['lp'] for q in x['trained']['forced']} if historical else {}
 c=set(tok.findall(i['claim'].lower()))-stop
 for q in x['untrained']['forced']:
  z=lookup[q['id']];kind=z['variant']
  if kind.startswith('paired'):continue
  k={'near_true':1,'near_false':2}.get(kind,0)
  s=z['user'].lower();w=tok.findall(s);u=set(w)-stop
  sign=1 if k else 1-2*int(z['key'])
  lp=q['lp'];m=sign*(lp[0]-lp[1])
  out[k].append([m,abs(m),sign,int(kind=='mirror_yes'),len(s),len(u),len(c&u)/max(len(c),1),len(c&u)/max(len(u),1),len(u-c),sum(t.isnumeric() for t in w),len(set(w)&set('not never no without none cannot false incorrect wrong'.split())),len(set(w)&set('can could possible any ever all every will would likely may true'.split()))])
  if historical:
   a,b=y[q['id']]
   labels[k].append(expit(sign*(a-b)))
 return out,labels
if __name__=='__main__':
 a=[[],[],[]];b=[[],[],[]]
 for j,i in enumerate(d):
  x,y=items(i,j<len(p))
  for k in range(3):
   a[k].append(x[k])
   if j<len(p):b[k].append(y[k])
  if j%800==0:print(j,flush=True)
 for k,h in enumerate([2,4,5]):
  print(k,np.shape(a[k]),np.abs(np.mean(b[k],1)-Y[:,h]).mean())
  np.save('questions%d.npy'%k,np.array(a[k],np.float32))
  np.save('labels%d.npy'%k,np.array(b[k],np.float32))
