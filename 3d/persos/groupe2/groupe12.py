"""Les 12 persos ensemble : python3 groupe12.py calcul [largeur] ; python3 groupe12.py style SORTIE.jpg
En deux programmes : calcul et style ne tiennent pas ensemble en mémoire en grand format.
Le style accepte 8 numéros : deux persos éloignés dans l'image partagent le même (jamais côte à côte)."""
from voir2 import *; import ines,finition,importlib
W_,H_=2600,1500; CAL=sys.argv[1]=='calcul'; w=int(sys.argv[2]) if CAL and len(sys.argv)>2 else 2200; s=scene(16) if CAL else None
b=dict(handl=(-.58,-.12,-3.08),handr=(.58,-.12,-3.08),footl=(-.62,.06,0,0,-.22),footr=(.62,.06,0,0,.22)); M=lambda c:dict(importlib.import_module(c).SITU)
Q=dict(                                                                            # perso : numéro, place, expression, pose
    theo=(1,(-9.70,3.0,0),dict(expressions.E['stress']),dict(yaw=.28,mainl='poing',handl=(-.70,-.25,-3.0),head=(.02,.05,-.05))),
    karim=(2,(-5.13,3.3,0),'enerve',dict(yaw=.16,head=(.05,-.02,.02))),
    moussa=(3,(-0.68,3.6,0),'mur',dict(M('moussa'),yaw=.04)),
    ancien=(4,(3.60,3.3,0),'joie',dict(yaw=-.05,head=(-.05,-.05,.04))),
    rayan=(5,(7.82,3.3,0),'concentration',dict(yaw=-.14,head=(.03,.02,0))),
    lucas=(6,(12.12,3.0,0),'timide',dict(M('lucas'),yaw=-.24)),
    kevin=(7,(-9.94,-3.2,0),'blase',dict(yaw=.20,head=(-.02,-.05,.06))),
    enzo=(6,(-6.11,-3.4,0),'douleur',dict(M('enzo'),yaw=-.10)),
    mehdi=(1,(-2.34,-4.2,0),dict(expressions.E['malin']),dict(yaw=.10,chest=(-.03,.03,-.04),head=(-.04,.04,-.05))),
    ines=(8,(1.14,-4.3,0),'contente',dict(yaw=-.08,head=(-.03,.04,.02),handl=(-.05,-.34,-1.95),elbl=(-1,.6,-.1),mainl='poing',handdl=(.3,-.6,-.5),handxl=(0,-1,-.4))),
    yanis=(2,(4.63,-3.8,0),'surprise',dict(yaw=-.16,head=(-.03,-.04,.05))),
    jordan=(3,(8.30,-3.4,0),'mdr',dict({k:v for k,v in M('jordan').items() if k not in('handr','elbr','handdr','handxr','mainr')},yaw=-.10)))
S={}
for c,(i,loc,e,k) in Q.items():
    S.setdefault(i,[]).append(encre(c))
    if not CAL: continue
    p=perso(c,i)
    for o in p.face.parts:
        if any(o.name.split('.')[0].endswith(q) for q in('dh','db','fond')): o.pass_index=i*10+1          # vu de loin : pas d'encre entre les dents, elles restent blanches
    p.pose(attrape(p,{**b,**p.c.get('pose0',{}),**k,'loc':loc,'face':p.expr(e)})); print(c,flush=True)
T='/tmp/g12.exr'; import pickle
if CAL: s.ball((0,-900,0)); s.camera((0,-37,16.),(0,0,6.15),55.5); s.lights((0,-1,8),(0,1),1.5); s.key.data.size=8; pickle.dump(s.render(T,w,w*H_//W_),open(T+'.pkl','wb')); print('calcul fini')
else: cc=dict(pickle.load(open(T+'.pkl','rb')),focus=37,petit=.55); st=style(W_,H_,{i:1. if i==8 else max(v) for i,v in S.items()},doux=(8,)); im=np.uint8(finition.styler(st,T,cc,(8,),3.,True)*255)[200:,...,::-1]; cv2.imwrite(sys.argv[2],im,[1,95]); print('style fini')
