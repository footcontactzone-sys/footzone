"""Outils du groupe 4 : bord des cheveux jamais droit (golfes aux tempes, petites irrégularités), pour éviter l'effet casque ou bonnet."""
from commun3 import *
def bord(F,golfe=.10,pic=.0,onde=.016,c=.56,l=.17):
    """e(x,y,z) : hauteur au-dessus du bord des cheveux ; golfe = creux aux tempes, pic = pointe au milieu du front"""
    def e(x,y,z):
        x,y,z=[np.asarray(q,float) for q in(x,y,z)]; ax=np.abs(x); dv=B.ss1(-.22,-.50,y); return z-np.interp(y,F[0],F[1])-dv*(golfe*np.exp(-((ax-c)/l)**2)-pic*np.exp(-(x/.14)**2)+onde*(np.sin(9*x+1)+.6*np.sin(23*x+.5)+.4*np.sin(47*x)))
    return e
def dessous4(s,n,I,e,hexa,h=.03,fin=.22):
    q=B.grid((-1.2,-1.25,-1.0),(1.2,1.4,1.6),.032); Q=q[0]; k=np.float32(e(Q[...,0],Q[...,1],Q[...,2])); return B.obj(n+'cap',*B.mesh(np.maximum(B.ell(Q,K.C0,K.R*1.002)-h*B.ss1(-.02,fin,k),-k),q[1],.032),B.mat(n+'racines',hexa,rough=.7,spec=.2),I+2)
def barbe_fine(s,c,rng,cols,nb,l=(.045,.080),w=(.005,.009),seuil=.80,haut=-.90):
    """poils fins couchés vers le bas, le long de la mâchoire"""
    from scipy.spatial import cKDTree; v=s.v0; q=B.BARBE(v[:,0],v[:,1],v[:,2],c,s.HM); ok=np.where((q>seuil)&((v[:,2]<haut)|(np.abs(v[:,0])>.42))&(v[:,1]<-.02)&(np.abs(v[:,0])<.86)&(v[:,2]>-1.29)&((v[:,2]<-1.08)|(np.abs(v[:,0])>.34)))[0]; t_=cKDTree(v); M=[]
    for a in ok[rng.permutation(len(ok))[:nb]]:
        p=v[a]; nb_=v[t_.query(p,k=14)[1]]; N=np.linalg.svd(nb_-nb_.mean(0))[2][2]; N=N if N@(p-A(0,-.2,-.6))>0 else -N; D=A(-.10*np.sign(p[0])*(abs(p[0])>.2),-.25,-1.)+rng.normal(0,.14,3); D=unit(D-N*(D@N)*.92); u=np.linspace(0,1,5); X=p-N*.010+np.outer(u*rng.uniform(*l),D)+np.outer(np.sin(u*2.4)*.005,N); r=rng.uniform(*w); M.append((X,r*.6*(1.05-u),r*(1.05-u),N,cols[a%len(cols)]))
    return M
