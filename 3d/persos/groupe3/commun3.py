"""Outils du groupe 3 : ceux du groupe 2, plus les boucles en vraies mèches et les visages de femmes (../filles/visage.py, clé « visage » de la fiche)."""
from commun import *
def boucle_fine(L,P,r,tours,ph,nb,w,cols,rng,pas=.30,serre=.25):
    """une boucle = nb mèches fines côte à côte qui tournent ensemble autour de la ligne P (jamais un gros boudin)"""
    n=int(11*tours)+8; u=np.linspace(0,1,len(P)); s=np.linspace(0,1,n); Q=np.stack([np.interp(s,u,np.asarray(P)[:,i]) for i in range(3)],1); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; a=np.cross(T,[.31,.2,.93]); a/=np.linalg.norm(a,axis=1)[:,None]+1e-9; b=np.cross(T,a); sg=1 if rng.uniform()<.6 else -1
    for j in range(nb):
        th=sg*(s**.95)*tours*2*math.pi+ph+(j-(nb-1)/2)*pas; rr=r*(1+.10*rng.normal())*np.clip(s*3.2+.12,0,1)*(1-serre*s); X=Q+a*(np.cos(th)*rr)[:,None]+b*(np.sin(th)*rr)[:,None]; N=X-Q; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; m=n-int(rng.integers(0,3)); ww=w*rng.uniform(.75,1.25)*np.clip(s*7+.4,0,1)*np.clip((1-s)*5+.12,0,1)
        L.append((X[:m],ww[:m]*.62,ww[:m],N[:m],(cols[rng.integers(len(cols))]*rng.uniform(.75,1.25))[None]*(1+.35*np.sin(th)[:m,None]*.6)))
def racines(F,onde=.02,op=.95):
    """bord des cheveux peint sur la peau : F = (y, hauteur), irrégulier, fondu doux"""
    def f(x,y,z):
        ph=np.arctan2(x,-y); e=z-np.interp(y,F[0],F[1])-onde*(np.sin(17*ph+.6)+.7*np.sin(41*ph+1.9)+.5*np.sin(83*ph)); return op*(.55*B.ss1(-.02,.05,e)+.45*B.ss1(.0,.16,e))
    return f
