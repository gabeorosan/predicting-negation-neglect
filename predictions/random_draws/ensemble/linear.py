from features import *
def run(extra=None):
 T=trans(Y)
 h=np.c_[H[:,:12]*.5,Q[:,[0,2,3,5,20,38,39,98,99,118,119,138,140,141,142,173,174]]*.36]
 interactions=np.c_[block(S,np.c_[P,F,G,V,h]),block(F,np.c_[P,h]),block(P,h),block(H[:,:6],H[:,:6])*.22]
 for name,x in [('design',M),('untrained',np.c_[M,Q*.18]),('docs',np.c_[M,Q*.18,R*.2])]:
  if extra is not None:
   if name!='docs': continue
   x=np.c_[x,extra*.24];name='extended'
  record(name,inv(ridge(np.c_[x,interactions*.72],T,64)))
  if name in ['docs','extended']:
   record(name+'weak',inv(ridge(np.c_[x,interactions*.54],T,200)))
if __name__=='__main__':run()
