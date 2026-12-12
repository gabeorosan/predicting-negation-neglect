from extend import *
L=ranks(load('language'))
def main():
 h=np.c_[H[:,:12]*.5,Q[:,[0,2,3,5,20,38,39,98,99,118,119,138,140,141,142,179,180]]*.36]
 x=np.c_[M,Q*.18,R*.18,O*.19,L*.19,block(S,np.c_[P,F,G,V,h])*.7,block(F,np.c_[P,h])*.6,block(P,h)*.6,block(H[:,:6],H[:,:6])*.17]
 record('richlin',inv(ridge(x,trans(Y),80)))
 del x
 fit('rich',np.c_[M,Q*.135,R*.12,O*.17,L*.155],trans(Y),.24,9)
 # Emphasize the design and strongest untrained features in a smoother model
 x=np.c_[M,S*1.3,h*.55,Q*.093,R*.083,O*.11,L*.10,R[:,:52]*.125,Q[:,[0,2,3,20,38,98,118,138,141,142,179,180,181]]*.22]
 fit('smooth',x,trans(Y),.64,7)
if __name__=='__main__':main()
