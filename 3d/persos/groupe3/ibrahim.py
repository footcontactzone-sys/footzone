"""Ibrahim, qui sort du boulot : crâne rasé, barbe pleine bien taillée, regard doux et fatigué."""
from commun3 import *
PERSO=dict(cle='ibrahim',nom='Ibrahim, qui sort du boulot',age=30,taille=1.84,yeux='ibrahim',
    skin='#9a6540',lip='#8f5145',hc='#17100c',blush=.16,hair='crane_barbe',levres=1.14,
    machoire=dict(gw=.845,gz=-.50,cz=-1.225,ov=(2.45,1.85),k=.11,ka=.33,ment=.235,ang=-1.0,ecart=.364,joue=(1.05,1.12,.0),nez=dict(fond=1,l=.022,w=1.18,p=.004,pt=1.08,b=.010,r=1.12,ar=.042,az=.050)),tete=(1.0,1.02,1.0),crane=(1.005,.42,.13),
    sourcil=(1.02,.012),sourcil_l=.98,repos=dict(lu=.035,cl=.012,cr=.012,bi=.012),oreille=1.05,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.58,.46,.34,.30,.20,-.02,-.16,-.22]),lf=.60,w=.44,yt=-.52,dt=.14,net=.06,d=.80),barbe=dict(d=.96,vol=.070,h=-.015,fondu=.15,patte=.80,mou=.92,loin=2.2),beard='pleine',
    type='sweat',zip=1,top='#22304a',topd='#ff8a1f',pants='#22304a',shoe='#8a5a34',sole='#1a1512',sw='#1a1512',lacets='#e8c27a',cou=.345,coup=.375,
    carrure=dict(ep=1.08,tx=1.09,ta=1.08,ty=1.06,br=1.10,cu=1.05),accessoires=[('col_zip','#ff8a1f','#e5e7eb')],decals=[],expression='neutre')
@K.coiffe
def crane_barbe(s,ch,n,I,rng,c):
    """crâne rasé (ombre des cheveux peinte sur la peau) ; barbe en poils fins couchés le long de la mâchoire"""
    v=s.v0; q=B.BARBE(v[:,0],v[:,1],v[:,2],c,s.HM); x,y,z=v.T; ok=np.where((q>.86)&((z<-.95)|(np.abs(x)>.42))&(y<-.02)&(np.abs(x)<.84)&(z>-1.24))[0]; i=ok[rng.permutation(len(ok))[:1100]]; ed=s.v0; from scipy.spatial import cKDTree; t_=cKDTree(ed); L=[]; T=[lin(h) for h in('#120c08','#20150e','#2c1d13')]
    for a in i:
        p=v[a]; nb=ed[t_.query(p,k=14)[1]]; c0=nb-nb.mean(0); N=np.linalg.svd(c0)[2][2]; N=N if N@(p-A(0,-.2,-.6))>0 else -N; D=A(-.10*np.sign(p[0])*(abs(p[0])>.2),-.45,-1.)+rng.normal(0,.22,3); D=unit(D-N*(D@N)*.85); l=rng.uniform(.07,.13); t=np.linspace(0,1,5); X=p-N*.012+np.outer(t*l,D)+np.outer(np.sin(t*2.2)*.012,N); w=rng.uniform(.006,.010); L.append((X,w*.6*(1.05-t),w*(1.05-t),N,T[rng.integers(3)]))
    return [teintees(L,n+'poils',I+1,rough=.55,spec=.25,M=4,fin=True)]
