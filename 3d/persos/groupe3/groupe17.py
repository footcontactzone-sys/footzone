"""Les 17 persos ensemble : python3 groupe17.py calcul [largeur] ; python3 groupe12.py style SORTIE.jpg
En quatre programmes (calcul1, calcul2, calcul3 : un rang chacun, du fond vers l'avant ; puis style, qui les empile) : 17 persos ne tiennent pas ensemble en mémoire.
Le style accepte 8 numéros : deux persos éloignés dans l'image partagent le même (jamais côte à côte)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','groupe2')); from voir2 import *; import ines,finition,importlib
W_,H_=3300,2000; CAL=sys.argv[1] [:-1]=='calcul'; w=int(sys.argv[2]) if CAL and len(sys.argv)>2 else 2200; s=scene(int(os.environ.get('N',16))) if CAL else None
b=dict(handl=(-.58,-.12,-3.08),handr=(.58,-.12,-3.08),footl=(-.62,.06,0,0,-.22),footr=(.62,.06,0,0,.22)); M=lambda c:dict(importlib.import_module(c).SITU)
X=lambda y,i,d=0.:((CX+(i+d)*.106)*(y+YC),y,0); YC,CX=38.,-.2385                                  # trois rangs en quinconce : i = colonne, vue depuis la caméra
R1,R2,R3=6.5,.5,-5.5
Q=dict(                                                                            # perso : numéro, place, expression, pose
    sofiane=(1,X(R1,0),'concentration',dict(yaw=.20)),
    karim=(2,X(R1,1),'enerve',dict(yaw=.14,head=(.05,-.02,.02))),
    moussa=(3,X(R1,2),'mur',dict(M('moussa'),yaw=.04)),
    ancien=(4,X(R1,3),'joie',dict(yaw=-.05,head=(-.05,-.05,.04))),
    rayan=(5,X(R1,4),'concentration',dict(yaw=-.14,head=(.03,.02,0))),
    ibrahim=(6,X(R1,5),'content',dict(yaw=-.22)),
    kevin=(7,X(R2,-.5),'blase',dict(yaw=.22,head=(-.02,-.05,.06))),
    theo=(5,X(R2,.5),dict(expressions.E['stress']),dict(yaw=.18,mainl='poing',handl=(-.70,-.25,-3.0),head=(.02,.05,-.05))),
    lucas=(6,X(R2,1.5),'timide',dict(M('lucas'),yaw=.06)),
    enzo=(1,X(R2,2.5),'douleur',dict(M('enzo'),yaw=-.04)),
    yanis=(2,X(R2,3.5),'surprise',dict(yaw=-.14,head=(-.03,-.04,.05))),
    jordan=(3,X(R2,4.5),'mdr',dict({k:v for k,v in M('jordan').items() if k not in('handr','elbr','handdr','handxr','mainr')},yaw=-.20)),
    samira=(8,X(R3,0),'contente',dict(yaw=.16)),
    mehdi=(4,X(R3,1),dict(expressions.E['malin']),dict(yaw=.10,chest=(-.03,.03,-.04),head=(-.04,.04,-.05))),
    ines=(8,X(R3,2),'contente',dict(yaw=0.,head=(-.03,.04,.02),handl=(-.05,-.34,-1.95),elbl=(-1,.6,-.1),mainl='poing',handdl=(.3,-.6,-.5),handxl=(0,-1,-.4))),
    nassim=(7,X(R3,3),'joie',dict(yaw=-.08,head=(-.04,-.03,.03))),
    aminata=(8,X(R3,4),'determinee',dict(yaw=-.16)))
S={}
for c,(i,loc,e,k) in Q.items():
    S.setdefault(i,[]).append(encre(c))
    if not CAL or list(Q).index(c)//6!=int(sys.argv[1][-1])-1: continue
    p=perso(c,i)
    for o in p.face.parts:
        if any(o.name.split('.')[0].endswith(q) for q in('dh','db','fond')): o.pass_index=i*10+1          # vu de loin : pas d'encre entre les dents, elles restent blanches
    p.pose(attrape(p,{**b,**p.c.get('pose0',{}),**k,'loc':loc,'face':p.expr(e)})); print(c,flush=True)
T='/tmp/g17_%s.exr'%(sys.argv[1][-1] if CAL else 1); import pickle
if CAL: s.ball((0,-900,0)); s.camera((0,-YC,19.),(0,0,5.5),55.5); s.lights((0,-1,8),(0,1),1.5); s.key.data.size=8; r_=int(sys.argv[1][-1]); [setattr(l.location,'y',l.location.y+(9 if r_==1 else 3 if r_==2 else 0)) for l in(s.r1,s.r2)]; pickle.dump(s.render(T,w,w*H_//W_),open(T+'.pkl','wb')); print('calcul fini')
else:
    import post; L0=post.load
    def empile(chemin):
        """devant par-dessus derrière ; sur le décor on garde le plus sombre des deux : les ombres des deux rangs restent"""
        a=L0('/tmp/g17_1.exr')
        for r in(2,3):
            b=L0('/tmp/g17_%d.exr'%r); ia,ib=[np.round(q['Object Index']) for q in(a,b)]; pb=(ib>=10)&(ib<90); pa=(ia>=10)&(ia<90)&~pb
            for k in list(a):
                v,w_=a[k],b.pop(k,None)
                if not isinstance(v,np.ndarray) or w_ is None or v.shape[:2]!=ia.shape: continue
                e=lambda m:m[...,None] if v.ndim==3 else m; a[k]=np.where(e(pb),w_,np.where(e(pa),v,np.minimum(v,w_)))
        return a
    cc=dict(pickle.load(open(T+'.pkl','rb')),focus=37,petit=.55); st=style(W_,H_,{i:1. if i==8 else max(v) for i,v in S.items()},doux=(8,)); st.load=empile; im=np.uint8(finition.styler(st,T,cc,(8,),3.,True)*255)[...,::-1]; cv2.imwrite(sys.argv[2],im,[1,95]); print('style fini')
