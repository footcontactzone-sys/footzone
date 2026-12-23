"""Moussa, défenseur : 1,95 m, costaud, waves et taper, barbe pleine, n° 5."""
from commun import *
PERSO=dict(cle='moussa',nom='Moussa, défenseur',age=27,taille=1.95,yeux='moussa',
    skin='#5c3722',lip='#7a3f34',hc='#0e0b0a',blush=.08,hair='waves360',levres=1.34,
    machoire=dict(gw=.865,gz=-.56,cz=-1.265,ov=(2.7,2.0),k=.11,ka=.32,ment=.245,ang=-1.04,ecart=.372,joue=(1.04,1.06,.04),nez=dict(l=.010,w=1.30,p=-.015,pt=1.08,b=.0,r=1.20,ar=.030,az=.040)),tete=(1.02,1.02,1.04),
    sourcil=(1.16,-.012),repos=dict(lu=.03,bi=-.018,ba=-.35),oreille=.96,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.60,.50,.38,.34,.24,.02,-.14,-.20]),lf=.60,w=.42,yt=-.52,dt=.09,net=.030),barbe=dict(d=1.0,vol=.085,h=.03,fondu=.16,patte=1.,loin=2.6),beard='pleine',
    type='maillot',top='#343b46',topd='#d9a521',pants='#1c2027',shoe='#d9a521',sole='#1c2027',sw='#1c2027',lacets='#1c2027',chaussettes='#343b46',col='#d9a521',ep_col=.070,cou=.392,coup=.405,
    carrure=dict(ep=1.15,tx=1.14,ta=1.05,ha=1.06,ty=1.12,br=1.26,cu=1.17,buste=.05),accessoires=[('sous_manche',),('sous_short',),('doublure',),('numero',5,'#f5d36b'),('brassard2',),('protege',)],decals=[],expression='mur',expressions=dict(content=dict(mw=.255,mo=.120,ol=1.35,teeth=1,cl=.085,cr=.090,grin=.7,ll=.30,bi=.05,jaw=.2),mur=dict(moue=0.)))
SITU=dict(yaw=.16,hipr=(0,.0,.0),chest=(-.04,0,0),head=(.05,-.03,-.04),handr=(-1.28,-1.02,-1.42),elbr=(1,.05,-.6),handdr=(-1,-.05,.10),handxr=(.0,1,.1),mainr='relax',handl=(1.20,-1.28,-1.18),elbl=(-1,.05,-.6),handdl=(1,-.05,.05),handxl=(0,1,.1),mainl='relax',footl=(-.86,.06,0,0,-.28),footr=(.86,.06,0,0,.28))
@K.coiffe
def waves360(s,ch,n,I,rng,c):
    """waves 360 : cheveux très courts en vagues concentriques autour de l'épi, contours nets, taper aux tempes et à la nuque"""
    F=([-1.2,-.80,-.62,-.50,-.20,.10,.35,.65,.95,1.2],[.615,.60,.60,.52,.50,.47,.36,.12,-.02,-.08]); q=B.grid((-1.15,-1.2,-.3),(1.15,1.35,1.4),.0185); p=q[0]; x,y,z=p[...,0],p[...,1],p[...,2]
    e=z-np.interp(y,F[0],F[1]).astype(np.float32); T=unit([.04,.42,1.]); N=np.stack([(x-K.C0[0])/K.R[0],(y-K.C0[1])/K.R[1],(z-K.C0[2])/K.R[2]],-1); N/=np.linalg.norm(N,axis=-1)[...,None]+1e-6; th=np.arccos(np.clip(N@np.float32(T),-1,1)); u=np.array([1.,0,0]); v=np.cross(T,u); an=np.arctan2(N@np.float32(v),N@np.float32(u))
    fr=42.*th+.55*np.sin(an*5+1.)+.42*np.sin(an*9+th*4)+.30*np.sin(an*16-th*6+2.); on=(.5+.5*np.cos(fr))**1.3; br=.82+.18*np.sin(an*23+th*9); k=B.ss1(-.01,.30,e); h=.010+k*(.014+.030*on*br); d=np.maximum(B.ell(p,K.C0,K.R*1.0)-h,-e); vv,f=B.mesh(d,q[1],.0185)
    P=np.stack([(vv[:,0]-K.C0[0])/K.R[0],(vv[:,1]-K.C0[1])/K.R[1],(vv[:,2]-K.C0[2])/K.R[2]],-1); P/=np.linalg.norm(P,axis=1)[:,None]; th=np.arccos(np.clip(P@T,-1,1)); an=np.arctan2(P@v,P@u); fr=42.*th+.55*np.sin(an*5+1.)+.42*np.sin(an*9+th*4)+.30*np.sin(an*16-th*6+2.); on=(.5+.5*np.cos(fr))**1.6; C=lin('#0b0808')*(1-on)[:,None]+lin('#2b221f')*on[:,None]
    return [B.obj(n+'waves',vv,f,B.mat(n+'waves',vcol=True,rough=.5,spec=.35),I+2,C)]
@AC.acc
def brassard2(s,sd=-1):
    """brassard de capitaine, sans lettre ni logo"""
    S,E=s.J['s',sd],s.J['e',sd]; u=B.unit(E-S); s.bague(S+u*.46,S+u*.80,(.545,.545),B.mat(s.n+'bras_','#c0262d',rough=.7),'brassard',s.I+7,('up',sd),.045)
    for t in(.50,.76): s.bague(S+u*(t-.022),S+u*(t+.022),(.562,.562),B.mat(s.n+'bras2','#f5d36b',rough=.6),'liseB',s.I+7,('up',sd),.045)
@AC.acc
def protege(s):
    """bandes de maintien des protège-tibias"""
    for sd in(-1,1):
        K_,An=s.J['k',sd],s.J['a',sd]; c=An+(K_-An)*.18; s.bague(c-A(0,0,.05),c+A(0,0,.05),(.215,.215),B.mat(s.n+'maint','#f5d36b',rough=.7),'maint',s.I+5,('sh',sd),.028)
def haut(x,y,z):
    m=TE.manche(x,y,z); t=1-m; r=((x*x+(z-7.05)*(z-7.05)*1.0).op('SQRT')/.30); o=((r.frac()-.5).abs()); g=((x*.8+z*.6)/.115).frac(); lo=(z-5.9).abs()
    return [(t*o.inf(.055,.02),'#4d5766'),(t*(((x.abs()*.62-z)+6.15)/1.).abs().inf(.085),'#d9a521'),(t*(((x.abs()*.62-z)+5.93)/1.).abs().inf(.028),'#f5d36b'),(m*TE.bout(x,y,z).sup(.97),'#d9a521'),((z-5.115).abs().inf(.040,.006),'#d9a521')]
TE.T['moussa']=dict(haut=haut,short=TE.short('#343b46','#343b46','#d9a521'),ch=TE.chausse('#d9a521','#1c2027'))
