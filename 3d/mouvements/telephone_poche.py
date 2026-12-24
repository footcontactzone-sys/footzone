"""IL SORT SON TÉLÉPHONE : la main plonge dans la poche du jogging, ressort avec le téléphone, le monte devant lui ; les yeux puis la tête descendent dessus. 24 images.
Le téléphone est celui de objets/telephone.py, tenu par sa vraie main (main du perso cachée à ce moment-là). Main : côté droit de l'image.
tel=clip()['prepare'](perso, B, capture) puis Geste(...) ; capture : une VRAIE capture de l'appli."""
import math,numpy as np
A=lambda *a:np.array(a,float); PRISE=6.                                          # à partir de cette image, le téléphone est dans la main
WR=A(-.045,.185,-.80)                                                            # le poignet dans le repère du téléphone
def repere(z,y): z=z/np.linalg.norm(z); y=y-z*(y@z); y/=np.linalg.norm(y); return np.stack([np.cross(y,z),y,z],1)
def prepare(p,B,capture='carte-lyon.png'):
    import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','objets')); from telephone import Telephone
    t=Telephone(B,capture); c=p.c; t.main(c['skin'],c['top'],c['topd'],I=p.I,bras=False,sd=1); p.tel=t; return t
def bras(s,t):
    """bras (épaule -> coude) et avant-bras choisis directement : la main, le poignet et le téléphone restent dans l'axe de l'avant-bras, donc poignet toujours droit"""
    u=lambda v:np.array(v)/np.linalg.norm(v); b,h=u(s.tr['_bras'](t)),u(s.tr['_avant'](t)); J=s.p.J['s',1]; E=b*1.80; W=E+h*1.50; return J,E,W,h
def regle(s,t,q):
    for k in('_bras','_avant','_dos'): q.pop(k,None)
    J,E,W,h=bras(s,t); d=np.array(s.tr['_dos'](t)); q['handr']=tuple(W); q['elbr']=tuple(E-W*(E@W)/(W@W)); q['handdr']=tuple(h); q['handxr']=tuple(-repere(h,d)[:,1]); q['mainr']='relax' if t<PRISE else 'demi'; return q
def apres(s,t,sc):
    p=s.p
    if not hasattr(p,'tel'): return
    on=t>=PRISE
    for o in p.tel.O: o.hide_render=not on
    if on:
        J,E,W,h=bras(s,t); R=repere(h,np.array(s.tr['_dos'](t))); M=np.eye(4); M[:3,:3]=R; M[:3,3]=J+W-R@WR; p.tel.poser(np.array(p.B['chest'])@M)
        for _,o in p.hand[1]: o.hide_render=True
        import bpy; from persos import getv,setv                                       # poignet du sweat resserré autour de la main qui tient : pas de trou noir
        q=next(q for q in p.skinned if 'cuff' in q['o'].name and ('fore',1) in q['B']); F=np.array(p.B['fore',1]); a=F[:3,:3]@p.J['w',1]+F[:3,3]; ax=F[:3,:3]@(p.J['w',1]-p.J['e',1]); ax/=np.linalg.norm(ax); v=getv(q['o']).reshape(-1,3).astype(float); r=v-a; t_=r@ax; r=r-np.outer(t_,ax); k=1-.42*np.clip((t_+.30)/.22,0,1); setv(q['o'],a+np.outer(t_,ax)+r*k[:,None]); q['o'].data.update()
def clip(duree=24): return dict(duree=duree,prepare=prepare,regle=regle,apres=apres,
    pistes={'_bras':[(0,(.10,.04,-1)),(5,(.42,.60,-.72)),(7,(.36,.62,-.72)),(10.5,(.42,.62,-.62)),(12.5,(.42,.05,-.9)),(15,(.28,-.36,-.92)),(18,(.20,-.52,-.84))],
        '_avant':[(0,(.0,-.16,-1)),(5,(-.36,-.40,-.86)),(7,(-.42,-.58,-.72)),(10.5,(-.20,-.62,-.62)),(13,(-.16,-1.,-.12)),(15.5,(-.36,-.86,.36)),(18,(-.46,-.60,.68))],
        '_dos':[(0,(1,.2,0)),(7,(1,.1,0)),(10.5,(1,-.10,-.2)),(14,(.55,-.25,-.9)),(17,(.22,-.60,-.74))],
        'gx':[(0,0.),(2,.35),(6,.45),(10,.35),(14,.10)],'gz':[(0,0.),(2,-.45),(6,-.5),(10,-.35),(14,-.70)],'head':[(1,(0,0,0)),(5,(.14,.03,.18)),(9,(.14,.03,.18)),(16,(.28,.02,.10)),(24,(.29,.02,.10))],'chest':[(0,(0,0,0)),(6,(.0,.04,.06)),(15,(.03,0,.0))]},
    visage=[(0,'neutre'),(18,dict(cl=.030,cr=.036,mw=.205,ba=.1))],clins=(9.,))
