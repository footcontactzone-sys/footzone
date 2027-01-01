import sys,os,numpy as np,pickle,importlib.util
MODE=sys.argv[1]
if MODE=='old': _s=importlib.util.spec_from_file_location('bras','/tmp/rv/old/bras.py'); _m=importlib.util.module_from_spec(_s); sys.modules['bras']=_m; _s.loader.exec_module(_m)
sys.argv=['salon.py','/tmp/rv/aud_'+MODE,'--atelier']; src=open('/tmp/studio/reveillon3d/salon.py').read(); src=src[:src.index('while True:')].replace('os.path.abspath(__file__)',"'/tmp/studio/reveillon3d/salon.py'")
if MODE=='old': src=src.replace("from voir2 import *;","sys.path.insert(0,'/tmp/rv/old'); from voir2 import *;",1)
exec(src); import bras; print('bras',bras.__file__,flush=True); J=dict(buche=1); bati(); I0='/tmp/studio/'
exec(open(I0+'reveillon3d/plans.py').read()); exec(open(I0+'buche3d/plans.py').read())
def ecart(P):
    q=next(q for q in P.skinned if q['o'].name.split('.')[0]==P.n+'top'); V=B.getv(q['o']).reshape(-1,3); r=[]
    for sd in(-1,1):
        t=q['tissu_'][3][sd]; a=q['tissu_'][2][sd]; F=np.array(P.B['fore',sd]); W=np.array(P.J['w',sd]); w=F[:3,:3]@W+F[:3,3]; m=(a>.9)&(t>3.)&(t<3.4); r.append(round(float(np.linalg.norm(V[m].mean(0)-w)),2))
    return r,V.copy()
R={}
for p,n in (('a',8),('b',8),('c',8),('d',12),('e',6),('h',8),('z',1),('A',8),('B',8),('Z',1)):
    for k in range(n):
        try: (plan2 if p.isupper() else plan)(p,k)
        except Exception as e: print('ERR',p,k,repr(e)); continue
        x=[ecart(M)]+([ecart(T)] if p in 'abdhz' else []); R[p,k]=x; print('AUD',p,k,'Mehdi',x[0][0],'Tonton/mamie',x[1][0] if len(x)>1 else '',flush=True)
pickle.dump(R,open('/tmp/rv/aud_%s.pkl'%MODE,'wb'))
