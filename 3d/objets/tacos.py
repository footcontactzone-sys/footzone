"""TACOS (français) entamé : galette grillée pliée, papier en bas, frites et viande dans la bouchée. Aucune marque. Il se tient avec la main « tacos » (mains_poses.py).
    import tacos; tacos.dans_la_main(p,sd=1)     # sd=1 : main à droite de l'image quand il est de face ;  puis p.pose(dict(mainl ou mainr='tacos',…))
Repère de la main gauche : le tacos est couché sur la paume, le haut (côté mordu) vers le pouce (+x)."""
import numpy as np
A=lambda *v:np.array(v,float)
CT=A(.30,-.335,-.500); DE=A(.86,.200,.325)          # centre, demi-longueur (x), demi-épaisseur (y), demi-largeur (z)
PAPIER=.33                                        # le papier monte jusque-là
def pave_rond(p,c,b,r): q=np.abs(p-np.float32(c))-(np.float32(b)-r); return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def entier(p,e=0.):
    """galette pleine ; légèrement plus épaisse au milieu, plis sur les côtés"""
    q=np.array(p,np.float32); t=(q[...,0]-CT[0])/DE[0]; f=1.+.10*(1-t*t)-.05*t; q[...,1]=CT[1]+(q[...,1]-CT[1])/f; q[...,2]=CT[2]+(q[...,2]-CT[2])/(1.+.05*(1-t*t)); return pave_rond(q,CT,DE+e,.150+e)
def morsure(p):
    """trois coups de dents en haut"""
    x=CT[0]+DE[0]; return np.minimum.reduce([np.linalg.norm((p-np.float32((x+a,CT[1]-.02,CT[2]+c)))/np.float32((1.,1.35,1.)),axis=-1)-r for a,c,r in((-.02,.20,.235),(.02,-.02,.215),(.05,-.225,.215))])
def dist(p): return entier(p,.016)          # pour la main : papier compris
def bruit(v,f,g):
    r=np.random.default_rng(g); return sum(np.sin(v@(r.normal(0,1,3)*f)+r.uniform(0,6)) for _ in range(5))/5
def dans_la_main(p,sd=1):
    import persos as B, mains_poses as MP; from sdf import grid,mesh
    MP.ajoute(p,'tacos',(sd,)); lin=B.lin; m=A(sd,1,1); n=p.n+'tacos'; O=[]
    g,lo,h=grid(CT-DE-.08,CT+DE+.08,.0085); d=np.maximum(entier(g),-morsure(g)); v,f=mesh(d,lo,h); v=np.asarray(v,float); de=entier(v[:,None,:])[:,0]; ins=B.ss1(-.030,-.050,de)
    # galette : dorée, traces de gril en biais, petites bulles brunies
    c=lin('#e9b36a')*np.ones((len(v),3)); u=v[:,0]*.80+(v[:,2]-CT[2])*.60; ray=np.abs((u/.150)%1-.5); gr=B.ss1(.17,.10,ray)*B.ss1(-.95,.1,bruit(v,9.,3))*B.ss1(.09,.15,np.abs(v[:,1]-CT[1])); c=c*(1-gr[:,None]*.80)+lin('#8a4a1c')*gr[:,None]*.80; b_=B.ss1(.45,.75,bruit(v,22.,5)); c=c*(1-.30*b_[:,None])+lin('#a8642a')*.30*b_[:,None]
    pli=np.exp(-((v[:,2]-CT[2]-.09-.05*np.sin(v[:,0]*5))/.010)**2)*(v[:,1]>CT[1]); c=c*(1-.45*pli[:,None])                      # le bord de la galette repliée
    fa=lin('#7a3a1a')*np.ones((len(v),3)); k=bruit(v,17.,8)[:,None]; fa=np.where(k>.18,lin('#f4e2a4'),fa); fa=np.where(k<-.42,lin('#4e2210'),fa); c=c*(1-ins[:,None])+fa*ins[:,None]; O.append(B.obj(n,v*m,[q[::-1] for q in f] if sd<0 else f,B.mat(n,vcol=True,rough=.85,spec=.08),p.I+7,np.c_[c,np.zeros(len(v))]))
    # papier : bord froissé en dents irrégulières
    d=np.maximum(np.abs(entier(g,.008))-.011,g[...,0]-(PAPIER+.035*np.sin(g[...,2]*23+1.)+.030*np.sin(g[...,2]*41+g[...,1]*30)+.02*np.sin(g[...,1]*37))); w,f=mesh(d,lo,h); w=np.asarray(w,float); q=bruit(w,13.,4); c=lin('#f3f1ea')*(1-.10*B.ss1(.1,.6,q))[:,None]; car=((np.floor((w[:,0]+w[:,2])/.13)+np.floor((w[:,0]-w[:,2])/.13))%2)[:,None]*(np.abs(w[:,1]-CT[1])>.10)[:,None]; c=c*(1-car*.85)+lin('#d9402f')*car*.85; O.append(B.obj(n+'papier',w*m,[z[::-1] for z in f] if sd<0 else f,B.mat(n+'papier',vcol=True,rough=.8,spec=.1),p.I+5,np.c_[c,np.zeros(len(w))]))
    # frites et viande qui dépassent de la bouchée
    r=np.random.default_rng(4); V=[];F=[];C=[];j=0; x0=CT[0]+DE[0]-.27
    for z,y,l,a,b,co in((-.20,-.05,.20,.10,.25,'#f6c94a'),(-.10,.05,.23,-.18,-.15,'#f2bd3c'),(.00,-.06,.17,.22,.05,'#f8d15c'),(.09,.04,.20,-.05,.28,'#f2bd3c'),(.19,-.03,.17,.15,-.22,'#f6c94a'),(-.03,.00,.13,.0,.0,'#8c4522'),(.14,.05,.12,.1,.1,'#7a3a1a'),(-.15,.0,.11,.1,-.1,'#8c4522')):
        e=.030 if co[1]=='f' else .050; g2,l2,h2=grid((-.12,-.09,-.09),(.26,.09,.09),.012); q,f=mesh(pave_rond(g2,(l/2-.05,0,0),(l/2+.05,e,e),.014 if co[1]=='f' else .035),l2,h2); q=np.asarray(q,float); ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b); q=q@np.array([[ca,-sa,0],[sa,ca,0],[0,0,1]]).T@np.array([[cb,0,sb],[0,1,0],[-sb,0,cb]]).T+A(x0+.05*np.cos(z*9),CT[1]+y,CT[2]+z); V.append(q); F+=[tuple(i+j for i in t) for t in f]; j+=len(q); C.append(np.tile(lin(co),(len(q),1)))
    V=np.vstack(V); O.append(B.obj(n+'frites',V*m,[z[::-1] for z in F] if sd<0 else F,B.mat(n+'frites',vcol=True,rough=.8,spec=.1),p.I+3 if 0 else p.I+6,np.c_[np.vstack(C),np.zeros(len(V))]))
    for o in O: o.hide_render=True; p.hand[sd].append(('tacos',o))
    return O
