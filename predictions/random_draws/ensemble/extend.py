from linear import *
from neural import fit
O=ranks(load('overlap'))
if __name__=='__main__':
 run(O)
 X=np.c_[M,R*.135,Q*.15,O*.21]
 fit('ext',X,trans(Y),.21,8)
 fit('arc',X,np.arcsin(np.sqrt(Y)),.2,5,lambda a:np.sin(a.clip(0,np.pi/2))**2)
