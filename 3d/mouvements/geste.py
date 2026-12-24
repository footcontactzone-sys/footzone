"""GESTES du quotidien : petits mouvements où presque tout le corps reste immobile. On ne bouge que ce qui bouge.
Un geste = des pistes par points clés [(image, valeur)], 12 images par seconde, courbes douces. Ce qui n'a pas de piste garde la pose de départ.
g=Geste(perso, clip(), loc=(0,0,0), yaw=0)      g.poser(t, scene)      g.pose_fixe(t) : True si l'image est identique à la précédente (inutile de la recalculer)
Attention aux noms : handl/footl = côté gauche de l'IMAGE (perso de face), handr/footr = côté droit de l'image."""
import math,numpy as np
from scipy.interpolate import PchipInterpolator
A=lambda *a:np.array(a,float)
DEBOUT=dict(handl=(-.46,-.16,-3.12),elbl=(-.45,1,-.2),handr=(.46,-.16,-3.12),elbr=(.45,1,-.2),mainl='relax',mainr='relax',footl=(-.52,.06,0,0,-.18),footr=(.54,-.10,0,0,.24))
def piste(K):
    K=sorted(K,key=lambda q:q[0]); t=[k[0] for k in K]; v=np.array([np.atleast_1d(np.asarray(k[1],float)) for k in K]); p=PchipInterpolator(t,v,axis=0) if len(t)>1 else None; un=np.ndim(K[0][1])==0
    def ev(x): x=min(max(x,t[0]),t[-1]); r=p(x) if p is not None else v[0]; return float(r[0]) if un else tuple(r)
    return ev
class Geste:
    def __init__(s,p,clip,loc=(0,0,0),yaw=0.):
        s.p,s.c,s.loc,s.yaw=p,clip,A(*loc),yaw; s.base=dict(DEBOUT,**clip.get('pose',{})); s.tr={k:piste(v) for k,v in clip['pistes'].items()}; s.lag={}; s.vis=clip.get('visage',[(0,'neutre')]); s.n=clip['duree']; s.apres=clip.get('apres')
        s.act=clip['acteur'](p,s.loc) if 'acteur' in clip else None
    def visage(s,t):
        from persos import melange
        E=[(q[0],s.p.expr(q[1]) if isinstance(q[1],str) else dict(s.p.expr('neutre'),**q[1])) for q in s.vis]; e=E[0][1]
        for (a,x),(b,y) in zip(E,E[1:]):
            u=np.clip((t-b)/3.5,0,1); e=melange(e,y,float(u*u*(3-2*u))) if t>=b else e          # une expression met 3 à 4 images à s'installer
        f=dict(e); [f.__setitem__(k,s.tr[k](t)) for k in('gx','gz') if k in s.tr]; f['clin']=max([max(0.,1-abs(t-c)/1.05) for c in s.c.get('clins',())]+[0.]); return f
    def P(s,t):
        q=dict(s.act.P(t+s.c.get('t0',0.))) if s.act else dict(s.base,loc=tuple(s.loc),yaw=s.yaw)
        for k,ev in s.tr.items():
            if k in('gx','gz'): continue
            v=ev(t); q[k]=tuple(np.asarray(q.get(k,0.),float)+np.asarray(v)) if k[0]=='+' else v
            if k[0]=='+': j=k[1:]; q[j]=tuple(np.asarray(q.get(j,(0,0,0)),float)+np.asarray(v)) if np.ndim(v) else q.get(j,0.)+v; q.pop(k)
        for k,L in s.c.get('mains',{}).items(): q['main'+k]=[m for a,m in L if t>=a-1e-6][-1]
        q['face']=s.visage(t); return s.c['regle'](s,t,q) if 'regle' in s.c else q
    def simule(s,T=None):
        """tissus, cordons et capuche qui suivent avec un léger retard (à appeler une fois)"""
        from mouvement import Acteur
        class X(Acteur):
            def __init__(z): z.ch=s.p; z.P=lambda t:s.P(max(0.,t) if not s.act else t)
        s.lag=X().simule(-4,s.n+.2,[float(i) for i in(T or range(s.n))]); return s
    def poser(s,t,sc=None):
        s.p.toe={-1:1.,1:1.}                                                        # oblige à reposer les orteils à plat (la simulation les laissait pliés)
        q=s.P(t); L=dict(s.lag.get(float(t),{}))
        if 'cord' in L:                                                            # les cordons pendent devant le tissu, jamais dedans
            s.p.pose(dict(q),False); C=np.array(s.p.B['chest'])[:3,:3]; v=C.T@np.asarray(L['cord'],float); v[1]=min(v[1],0.); L['cord']=C@v
            s.p.toe={-1:1.,1:1.}
        s.p.pose(dict(q,lag=L)); s.apres(s,t,sc) if s.apres else None
    def pose_fixe(s,t):
        """rien n'a bougé depuis l'image précédente"""
        if t<1: return False
        def plat(q): return np.concatenate([np.ravel(np.asarray(v,float)) for k,v in sorted(q.items()) if k!='face' and not isinstance(v,str)]+[[float(q['face'].get(k) or 0) for k in sorted(q['face'])]])
        a,b=plat(s.P(t)),plat(s.P(t-1)); return len(a)==len(b) and np.abs(a-b).max()<.004
