exec(open('/tmp/rv/ap.py').read()); import importlib.util; from mouvement import *; import mouvements,pkgutil; from mouvements import enchainer,course,trot
sp=importlib.util.spec_from_file_location('bras_avant','/tmp/rv/old/bras_avant.py'); av=importlib.util.module_from_spec(sp); sp.loader.exec_module(av); neuf=bras.poser
def V(p): return [B.getv(q['o']).copy() for q in p.skinned]
def ecart(p,P):
    bras.poser=av.poser; p.pose(P); a=V(p); bras.poser=neuf; p.pose(P); b=V(p); return max(float(np.abs(x-y).max()) for x,y in zip(a,b))
s=scene(4)
for c in AR:
    try: p=perso(c)
    except Exception as e: print('REG',c,'ABSENT',repr(e)[:80],flush=True); continue
    r={}; f=p.expr('neutre'); r['repos']=ecart(p,dict(p.c.get('pose0',{}),face=f)); r['bras le long']=ecart(p,dict(BAS,handr=(.42,-.12,-3.05),face=f))
    r['bras croisés']=ecart(p,dict(handl=(1.35,-.95,-1.35),elbl=(-.8,.5,-.4),handr=(-1.35,-1.05,-1.2),elbr=(.8,.5,-.4),face=f))
    try:
        S=importlib.import_module(c).SITU; r['situation']=ecart(p,dict(attrape(p,S),face=f))
    except Exception: pass
    cl=[('sprint',course.sprint(8,expression='neutre',balle=False)),('trot',trot.clip(8))]
    for n,k in cl: a=Acteur(p,(0.,20.),enchainer([k])); r[n]=max(ecart(p,dict(a.P(1.+i),face=f)) for i in range(0,16,1))
    print('REG',c,p.c['type'],{k:round(v,4) for k,v in r.items()},flush=True); [setattr(o,'hide_render',True) for o in p.tout()]
