exec(open('/tmp/rv/ap.py').read()); from mouvement import *; from mouvements import enchainer,course,trot
s=scene(4); p=perso('mehdi')
def el(P):
    p.pose(P,False); r=[]; C=np.array(p.B['chest'])[:3,:3]
    for sd in(-1,1): u=unit(p.J['e',sd]-p.J['s',sd]); r.append(float((C.T@np.array(p.B['up',sd])[:3,:3]@u)[2]))
    return r
for n,c in (('sprint',course.sprint(8,expression='neutre',balle=False)),('sprint balle',course.sprint(8,expression='neutre')),('trot',trot.clip(8))):
    a=Acteur(p,(0.,20.),enchainer([c])); print('ELEV',n,round(max(max(el(a.P(1.+k*.5))) for k in range(48)),2),flush=True)
for n,P in POSES.items(): print('ELEV',n,np.round(el(dict(P,face={})),2))
print('ELEV defaut',np.round(el(dict(p.c.get('pose0',{}),face={})),2))
import mouvements,pkgutil; print('ELEV clips',[m.name for m in pkgutil.iter_modules(mouvements.__path__)])
