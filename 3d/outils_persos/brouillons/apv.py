import sys,os; sys.path[:0]=['/home/claude/footzone/3d/decors','/home/claude/footzone/3d']
import numpy as np,cv2,verif_croise as VC
D='/tmp/m22/'; N=['jordan','moussa','lucas','ines','enzo','rayan','karim','ancien']; G={n:VC.charge(D+n+'.npz') for n in N}
C=((-1.,-88.,34.),(-.6,4.,-.7),30)
c=np.array(C[0]);t=np.array(C[1]); z=c-t; z/=np.linalg.norm(z); x=np.cross([0,0,1.],z); x/=np.linalg.norm(x); y=np.cross(z,x); K=2; fo=30/24*1920*K
im=np.full((1920*K,1080*K,3),60,np.uint8); T=[]
for g in G.values():
    for nm,v,f in g['parts']:
        d=v-c; q=-(d@z); P=np.c_[540*K+d@x/q*fo,960*K-d@y/q*fo]; n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; h=hash(nm)%5; co=np.array([[200,200,200],[120,170,230],[230,160,120],[140,220,140],[200,140,220]][h]); s=.35+.65*np.abs(n@np.array([.3,-.8,.5])); T+=[(q[a].mean(),P[a],co*k) for a,k in zip(f,s)]
T.sort(key=lambda a:-a[0])
for _,p,k in T: cv2.fillConvexPoly(im,np.int32(p*16),k.tolist(),shift=4)
cv2.imwrite('/tmp/apv.png',cv2.resize(im[690*K:1000*K,540*K:720*K],None,fx=2.5,fy=2.5))
