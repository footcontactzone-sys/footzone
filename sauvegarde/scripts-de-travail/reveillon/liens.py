import sys; sys.path[:0]=['/tmp/studio/3d/persos/groupe2','/tmp/studio/3d/persos/filles','/tmp/studio/3d/persos/v2','/tmp/studio/3d']
from voir2 import *; import verif_croise as VC, importlib
s=scene(4)
for cle in sys.argv[1:]:
    p=perso(cle); 
    try: SI=importlib.import_module(cle).SITU
    except Exception: SI={}
    for nom,P in (('debout',{}),('situation',SI),('bras levé',dict(handr=(.62,-.55,2.55),elbr=(1,.1,-.2)))):
        p.pose(attrape(p,dict(dict(p.c.get('pose0',{}),loc=(0,0,0),yaw=0.),**P))); g=VC.capture(p); print('LIENS',cle,nom,[q[0] for q in g['parts'] if q[0] in VC.LIENS],[(a,b,n,round(e,1)) for a,b,n,e in VC.liens(g)] or 'ok',flush=True)
    p.visible(0)
