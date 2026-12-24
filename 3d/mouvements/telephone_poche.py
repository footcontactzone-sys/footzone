"""IL SORT SON TÉLÉPHONE : la main va à la poche arrière, ressort avec le téléphone, le monte devant lui ; les yeux puis la tête descendent dessus. 24 images.
Le téléphone est celui de objets/telephone.py, tenu par sa vraie main (main du perso cachée à ce moment-là). Main : côté droit de l'image.
tel=clip()['prepare'](perso, B, capture) puis Geste(...) ; capture : une VRAIE capture de l'appli."""
import math,numpy as np
A=lambda *a:np.array(a,float); PRISE=8.                                          # à partir de cette image, le téléphone est dans la main
WR=A(-.045,.185,-.80)                                                            # le poignet dans le repère du téléphone
def repere(z,y): z=z/np.linalg.norm(z); y=y-z*(y@z); y/=np.linalg.norm(y); return np.stack([np.cross(y,z),y,z],1)
def prepare(p,B,capture='carte-lyon.png'):
    import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','objets')); from telephone import Telephone
    t=Telephone(B,capture); c=p.c; t.main(c['skin'],c['top'],c['topd'],I=p.I,bras=False,sd=1); p.tel=t; return t
def matrice(s,t):
    """le téléphone dans le repère du buste : il quitte la poche, monte devant la poitrine, écran vers le visage"""
    return s.tr['_pos'](t),s.tr['_haut'](t),s.tr['_dos'](t)
def regle(s,t,q):
    for k in('_pos','_haut','_dos'): q.pop(k,None)
    if t>=PRISE and hasattr(s.p,'tel'):
        p_,h,d=[np.array(v) for v in matrice(s,t)]; R=repere(h,d); w=p_+R@WR; J=s.p.J['s',1]; q['handr']=tuple(w-J); q['handdr']=tuple(-R[:,2]*-1.); q['handdr']=tuple(R[:,2]); q['handxr']=tuple(-R[:,1])
    return q
def apres(s,t,sc):
    p=s.p
    if not hasattr(p,'tel'): return
    on=t>=PRISE
    for o in p.tel.O: o.hide_render=not on
    if on:
        p_,h,d=[np.array(v) for v in matrice(s,t)]; M=np.eye(4); M[:3,:3]=repere(h,d); M[:3,3]=p_; p.tel.poser(np.array(p.B['chest'])@M)
        for _,o in p.hand[1]: o.hide_render=True
def clip(duree=24): return dict(duree=duree,prepare=prepare,regle=regle,apres=apres,
    pistes={'handr':[(0,(.46,-.16,-3.12)),(3,(.62,.42,-2.95)),(6,(-.10,1.02,-2.62)),(8,(-.10,1.02,-2.60))],'elbr':[(0,(.45,1,-.2)),(5,(1.,.8,-.1)),(9,(1.,.75,-.1)),(14,(.85,.55,-.7))],
        '_pos':[(8,(1.05,.95,5.75)),(10,(1.62,.05,5.75)),(12,(1.30,-1.15,6.60)),(15,(.66,-1.72,7.58)),(17,(.62,-1.74,7.64))],'_haut':[(8,(.10,.10,-1)),(10,(.35,-.60,-.40)),(12,(.10,-.80,.45)),(15,(-.08,-.74,.66))],'_dos':[(8,(.6,1,0)),(10,(1,-.35,.3)),(12,(.45,-.70,-.60)),(15,(.16,-.62,-.74))],
        'gx':[(0,0.),(2,.35),(6,.45),(10,.35),(14,.10)],'gz':[(0,0.),(2,-.45),(6,-.5),(10,-.35),(14,-.75)],'head':[(1,(0,0,0)),(5,(.10,.03,.16)),(8,(.10,.03,.16)),(15,(.30,.02,.10)),(24,(.31,.02,.10))],'chest':[(0,(0,0,0)),(6,(.0,.03,.10)),(15,(.03,0,.0))]},
    visage=[(0,'neutre'),(17,dict(cl=.030,cr=.036,mw=.205,ba=.1))],clins=(9.,19.5))
