from base import *
from scipy.optimize import minimize
def mix(*names):
 return np.mean([trans(np.load(name+'.npy')) for name in names],axis=0)
def blend(groups,weights,reg=.001):
 a=np.stack(groups,2)
 out=np.zeros_like(B)
 co=[]
 for j in range(6):
  x=a[:,j,:]; q=len(groups)
  w=np.array(weights,float)
  w/=w.sum()
  s=scales[j]
  def decode(t):return expit(t)*(1+2*s)-s
  for tr,te in folds():
   a0=x[tr];y=Y[tr,j]
   def fun(b):
    beta=b[:q];slope=b[q];offset=b[-1]
    eta=a0@beta
    h=expit(eta*slope+offset)
    e=h*(1+2*s)-s-y
    loss=np.sqrt(e**2+.008**2)
    grad=(e/loss)*h*(1-h)*(1+2*s)/len(y)
    penalty=reg*((beta-w)@(beta-w)+6*(slope-1)**2+3*offset**2)
    g=np.r_[slope*(a0.T@grad),grad@eta,grad.sum()]+2*reg*np.r_[beta-w,6*(slope-1),3*offset]
    return loss.mean()+penalty,g
   result=minimize(fun,np.r_[w,1.,0.],method='SLSQP',jac=True,bounds=[(0,1)]*q+[(.7,1.55),(-.55,.55)],constraints={'type':'eq','fun':lambda b:b[:q].sum()-1},options={'ftol':1e-9})
   b=result.x
   out[te,j]=decode((x[te]@b[:q])*b[q]+b[-1])
  co.append(b)
 print('mean weights, slope and offset',np.mean(co,axis=0).round(3))
 return out.clip(0,1)
def main(full=True):
 groups=[mix('extended','docs'),mix('ext0','nn0'),mix('ext1','nn1'),mix('arc0'),mix('hist'),mix('small1')]
 weights=[.22,.28,.16,.12,.12,.10]
 if full:
  groups.extend([mix('item'),mix('rich0','rich1'),mix('richlin'),mix('smooth0','smooth1'),mix('boost')])
  weights.extend([.1,.35,.15,.22,.25])
  groups.append(mix('drop1','drop2'))
  weights.append(.36)
 x=blend(groups,weights)
 report('stack',x);save(x)
if __name__=='__main__':main()
