"""MARCHE normale, ballon sous le bras, en boucle : 12 images = 2 pas, l'image 12 est identique à l'image 0 (au déplacement près).
clip()                       la marche avec ballon ; clip(ballon=False) : sans ballon, les deux bras balancent
Avance de 7,4 unités (1,30 m) par boucle, vers le devant du perso (-y)."""
import math,numpy as np
from . import ap,A
PAS,LONG,APPUI=6.,3.7,7.5; V=LONG/PAS
BALLON=dict(handr=(.98,-.50,-2.30),elbr=(.95,.75,-.1),handdr=(-.72,-.10,-.52),handxr=(-.30,.42,.80)); CENTRE=(1.50,-.12,5.90)
BRAS=dict(main=((.46,.80,-2.94),(.44,-.16,-3.12),(.30,-1.06,-2.84)),coude=((.40,1,-.2),(.45,1,-.2),(.62,1,-.3)),sens=((.02,.30,-1),(0,-.08,-1),(-.10,-.42,-1)))
def plan(n0,n1,stop=None):
    """appuis de n0 à n1 ; vol du pied bas et rasant ; stop=image : s'arrête net à cette image"""
    P=(lambda t:V*t) if stop is None else (lambda t:V*min(t,stop)+(.34*math.sin(min(1.,max(0.,t-stop)/3.2)*math.pi)*math.exp(-max(0,t-stop)*.25) if t>stop else 0.)); Q={-1:[],1:[]}
    for i in range(n0,n1+1):
        sd=1 if i%2==0 else -1; on=PAS*i-1.; fin=on+APPUI
        if stop is not None and on>stop-1.:
            if on-PAS<=stop-1.: a=ap(stop+1.6,999.,P(stop)+.30,sd*.50,cap=sd*.24); L=Q[sd]; t0,D=L[-1]['off'],stop+1.6-L[-1]['off']; a['vol']=[(t0+u*D,P(stop)+f,sd*.45,z,pi,sd*.18) for u,f,z,pi in((.30,-1.5,.46,.70),(.70,-.25,.36,.15))]; L.append(a)          # le pied arrière vient se poser : il s'arrête d'un coup, sur deux jambes
            continue
        a=ap(on,fin if stop is None or on+PAS<=stop+.5 and fin<stop+0. else (stop-1. if on<stop-7. else 999.),V*(on)+1.72,sd*.36,cap=sd*.10,att=.20); L=Q[sd]
        if L:
            t0,D=L[-1]['off'],on-L[-1]['off']; a['vol']=[(t0+u*D,P(t0+u*D)+f,sd*g,z,pi,sd*.10) for u,f,g,z,pi in((.22,-2.15,.40,.52,.86),(.50,-.35,.42,.50,.40),(.78,1.22,.40,.24,-.06))]
        L.append(a)
    return P,Q
def acteur(stop=None):
    def f(p,loc):
        from mouvement import Acteur
        from persos import EXPR
        P,Q=plan(-4,8,stop); T=np.arange(-14.,40.,1. if stop is None else .5); k=lambda t:1. if stop is None else float(np.clip((stop+1.5-t)/3.,0,1)); hz=[(t,(-.045-.085*math.cos((t+1.-1.2)/PAS*2*math.pi))*k(t)-.05*(1-k(t))) for t in T]
        pl=dict(appuis=Q,pistes=dict(pf=[(t,P(t)) for t in T],pg=[(0,0)],cap=[(0,0)],buste=[(0,.030)],menton=[(0,0.)],calme=[(0,1.)],dz=hz,course=[(t,.52*k(t)+.0001) for t in T],bras=[(t,1.45*k(t)+.0001) for t in T]),visage=[(-9,EXPR['neutre'])],mains=lambda t:'relax',bras=BRAS,H0=-.045,lourd=1.); return Acteur(p,(loc[0],-loc[1]*-1.),pl)
    return f
def tenir(s,t,q):
    q.update(BALLON); q['mainr']='relax'; return q
def ballon(s,t,sc):
    """le ballon suit le buste, calé entre la hanche et l'avant-bras"""
    from mathutils import Matrix
    if sc is not None: C=np.array(s.p.B['chest']); c=C@np.r_[CENTRE,1.]; sc.E.ball.matrix_world=Matrix.Translation(c[:3])@Matrix((C[:3,:3]).tolist()).to_4x4()@Matrix.Rotation(.5,4,'X')@Matrix.Rotation(.7,4,'Z')
def clip(ballon_=True,duree=24): return dict(duree=duree,acteur=acteur(),pistes={},visage=[(0,'neutre')],clins=(15,),**(dict(regle=tenir,apres=ballon) if ballon_ else {}))
