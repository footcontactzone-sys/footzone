"""aperçu : python3 voir2.py SORTIE.jpg cle vue[=expression] …   vues : face q profil profil2 dos qd | pied pq pprofil pdos"""
import sys,os; ICI2=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[ICI2,ICI2+'/../filles',ICI2+'/../v2']
from garcons import *; import cv2,time
Y=dict(face=0,q=-.72,q2=.72,profil=-np.pi/2,profil2=np.pi/2,dos=np.pi,qd=-2.35); PIED=dict(pied='face',pq='q',pprofil='profil',pdos='dos')
def attrape(p,P):
    """vers=dict(r=((articulation, côté), décalage)) : pose la main sur une articulation du corps (décalage dans le repère du perso)"""
    P=dict(P); V=P.pop('vers',None)
    if not V: return P
    p.pose(dict(P,face={}),False); g_=p.c.get('gabarit',(1,1)); k=getattr(p,'k',1.)*np.array([g_[0],g_[0],g_[1]]); l=np.array(P.get('loc',(0,0,0)),float); y=P.get('yaw',0); R=np.array([[np.cos(y),-np.sin(y),0],[np.sin(y),np.cos(y),0],[0,0,1]]); C=np.linalg.inv(np.array(p.B['chest']))
    for m,(j,d) in V.items(): w=l+(np.asarray(p.world[j])-l)/k+R@np.array(d,float); P['hand'+m]=tuple((C@np.r_[w,1])[:3]-p.J['s',-1 if m=='l' else 1])
    return P
def vue(s,p,st,w,ex='neutre',P={},larg=540,T=None):
    k=getattr(p,'k',1.); pied=w in PIED; c=p.c; y=Y[PIED.get(w,w)]; T=T or '/tmp/v2_%d.exr'%os.getpid()
    p.pose(attrape(p,dict(dict(c.get('pose0',{}),loc=(0,0,0),yaw=y,face=p.expr(ex)),**P)))
    if pied: s.camera((0,-31,5.1*k),(0,0,5.1*k),46); s.lights((0,0,6),(0,1),.8); b=(.08,.92,0,1); f=31
    else: s.camera((0,-7.6*k,9.40*k),(0,0,9.36*k),27); s.lights((0,0,9*k),(0,1),.62); b=(.16,.84,.27,.73); f=7.6*k
    cc=s.render(T,larg,larg*16//9,b); cc.update(focus=f,petit=1. if pied else 0.); im=(st.cl(st.grade(st.load(T),cc,3))*255).astype('uint8')[...,::-1]; return im[:,120:960] if pied else im[540:1380,180:900]
if __name__=='__main__':
    t=time.time(); s=scene(9); p=perso(sys.argv[2]); st=style(seuils={1:encre(sys.argv[2])}); ims=[]
    for a in sys.argv[3:]: w,e=(a.split('=')+['neutre'])[:2]; ims.append(vue(s,p,st,w,e))
    T=[i for i,a in zip(ims,sys.argv[3:]) if a.split('=')[0] not in PIED]; G=[i for i,a in zip(ims,sys.argv[3:]) if a.split('=')[0] in PIED]; n=3; L=[]
    if T:
        while len(T)%n: T.append(T[0]*0)
        L.append(np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]))
    if G: L.append(np.hstack(G))
    h=L[0].shape[0]; L=[cv2.resize(x,(x.shape[1]*h//x.shape[0],h),interpolation=3) for x in L]; cv2.imwrite(sys.argv[1],np.hstack(L)); print('ok',round(time.time()-t),flush=True)
