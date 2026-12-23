"""Les 12 persos ensemble : python3 groupe12.py SORTIE.jpg [largeur]
Le style accepte 8 numéros : deux persos éloignés dans l'image partagent le même (jamais côte à côte)."""
from voir2 import *; import ines,finition,importlib
W_,H_=2600,1500; w=int(sys.argv[2]) if len(sys.argv)>2 else 1600; s=scene(16); s.S.cycles.samples=16
b=dict(handl=(-.58,-.12,-3.08),handr=(.58,-.12,-3.08),footl=(-.62,.06,0,0,-.22),footr=(.62,.06,0,0,.22)); M=lambda c:dict(importlib.import_module(c).SITU)
Q=dict(                                                                            # perso : numéro, place, expression, pose
    theo=(1,(-10.3,2.6,0),dict(expressions.E['stress']),dict(yaw=.28,mainl='poing',handl=(-.70,-.25,-3.0),head=(.02,.05,-.05))),
    karim=(2,(-6.2,3.0,0),'enerve',dict(yaw=.16,head=(.05,-.02,.02))),
    moussa=(3,(-1.9,3.3,0),'mur',dict(M('moussa'),yaw=.04)),
    ancien=(4,(2.5,3.0,0),'joie',dict(yaw=-.05,head=(-.05,-.05,.04))),
    rayan=(5,(6.5,2.9,0),'concentration',dict(yaw=-.14,head=(.03,.02,0))),
    lucas=(6,(10.3,2.6,0),'timide',dict(M('lucas'),yaw=-.24)),
    kevin=(7,(-8.6,-3.2,0),'blase',dict(M('kevin'),yaw=.22)),
    enzo=(6,(-4.6,-3.4,0),'douleur',dict(M('enzo'),yaw=-.10)),
    mehdi=(1,(-1.25,-4.3,0),dict(expressions.E['malin']),dict(yaw=.10,chest=(-.03,.03,-.04),head=(-.04,.04,-.05))),
    ines=(8,(2.05,-4.3,0),'contente',dict(yaw=-.08,head=(-.03,.04,.02),handl=(-.05,-.34,-1.95),elbl=(-1,.6,-.1),mainl='poing',handdl=(.3,-.6,-.5),handxl=(0,-1,-.4))),
    yanis=(2,(5.3,-3.6,0),'surprise',dict(yaw=-.16,head=(-.03,-.04,.05))),
    jordan=(3,(8.7,-3.2,0),'mdr',dict(M('jordan'),yaw=-.12)))
S={}
for c,(i,loc,e,k) in Q.items():
    p=perso(c,i); p.pose(attrape(p,{**b,**p.c.get('pose0',{}),**k,'loc':loc,'face':p.expr(e)})); S.setdefault(i,[]).append(encre(c)); print(c,flush=True)
s.ball((0,-900,0)); s.camera((0,-37,14.5),(0,0,6.6),52); s.lights((0,-1,8),(0,1),1.5); s.key.data.size=8; T='/tmp/g12.exr'; cc=s.render(T,w,w*H_//W_); cc.update(focus=37,petit=.55)
st=style(W_,H_,{i:(1. if i==8 else max(v) if i!=6 else max(v)) for i,v in S.items()},doux=(8,)); im=np.uint8(finition.styler(st,T,cc,(8,),3.,True)*255)[...,::-1]; cv2.imwrite(sys.argv[1],im,[1,95]); print('ok')
