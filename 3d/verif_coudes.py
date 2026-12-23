"""Contrôle des coudes, les 12 persos : épaisseur gardée au coude, bras plié à fond, avec et sans la correction (100 % = comme bras tendu). python3 verif_coudes.py [cle,cle…]"""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/persos/filles']; from garcons import *; import persos_base as PB,gc
f=PB.Char.coudes; pire=9
for c in (sys.argv[1].split(',') if len(sys.argv)>1 else 'mehdi rayan ancien yanis karim theo ines enzo kevin lucas moussa jordan'.split()):
    B.bpy.ops.wm.read_factory_settings(use_empty=True); p=perso(c); L=[]
    for av in(1,0):
        PB.Char.coudes=(lambda s,q,v,out,Mx,b:out) if av else f; R=[]
        for hd,el in(((.35,-.75,-.55),(1,.1,-1)),((-.12,.10,1.02),(1,-.35,.15)),((1.0,-1.4,.1),(1,.3,-.8))):
            p.pose(dict(loc=(0,0,0),handr=hd,elbr=el)); q=next(q for q in p.skinned if q['o'].name.split('.')[0]==p.n+('bras' if any(w['o'].name.split('.')[0]==p.n+'bras' for w in p.skinned) else 'top')); J=p.J; u=B.unit(J['e',1]-J['s',1]); d=q['v']-J['e',1]; t=d@u; r0=np.linalg.norm(d-np.outer(t,u),axis=1); m=(abs(t)<.10)&(r0<.6)&(q['v'][:,0]>.6); U=np.array(p.B['up',1]); E=U[:3,:3]@J['e',1]+U[:3,3]; v=B.getv(q['o']); r=np.linalg.norm(v[m]-E,axis=1)/np.maximum(np.linalg.norm(d[m],axis=1),1e-6); R.append(np.percentile(r,3))
        L.append(min(R))
    pire=min(pire,L[1]); print('%-7s avant %3d %%   après %3d %%'%(c,L[0]*100,L[1]*100),flush=True)
PB.Char.coudes=f; print('pire cas : %d %%'%(pire*100))
