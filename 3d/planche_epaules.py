"""Contrôle des épaules, bras levés : python3 planche_epaules.py SORTIE.jpg [larg ech] [cle …]      (mehdi et aminata par défaut)
Une ligne par vue (face, trois quarts, dos), une colonne par pose : un bras levé, il salue, deux bras levés, mains derrière la tête."""
import sys,os; ICI_=os.path.dirname(os.path.abspath(__file__)); AR=sys.argv[1:]; os.chdir(ICI_+'/persos/groupe3'); sys.path[:0]=[ICI_+'/persos/groupe3',ICI_+'/persos/groupe2',ICI_+'/persos',ICI_]; sys.argv=['x']
from voir3 import *
BAS=dict(handl=(-.42,-.12,-3.05),elbl=(-.5,1,-.2))
POSES=dict(un=dict(BAS,handr=(.50,-.10,3.10),elbr=(1,.3,0),mainr='ouverte',handdr=(0,0,1),handxr=(0,-1,0)),
    salue=dict(BAS,handr=(.62,-.95,1.95),elbr=(1,.1,-.5),mainr='ouverte',handdr=(-.10,0,1),handxr=(0,-1,0)),
    deux=dict(handr=(.55,-.10,3.05),elbr=(1,.3,0),handl=(-.55,-.10,3.05),elbl=(-1,.3,0),mainl='ouverte',mainr='ouverte',handdr=(0,0,1),handdl=(0,0,1),handxr=(0,-1,0),handxl=(0,-1,0)),
    tete=dict(handr=(-.72,.62,1.62),elbr=(1,-.1,.25),handl=(.72,.62,1.62),elbl=(-1,-.1,.25),mainl='relax',mainr='relax'),
    cote=dict(handr=(3.1,-.1,.1),elbr=(0,1,-.2),handl=(-3.1,-.1,.1),elbl=(0,1,-.2)))
VUES=dict(face=0.,q=-.72,dos=np.pi)
def image(s,p,st,P,y,larg,T='/tmp/epaules.exr',cam=((0,-26,9.1),(0,0,9.1),104)):
    k=getattr(p,'k',1.); p.pose(dict(P,loc=(0,0,0),yaw=y,face=p.expr('neutre'))); s.camera(tuple(A(*cam[0])*k),tuple(A(*cam[1])*k),cam[2]); s.lights((0,0,8*k),(0,1),.8)
    cc=s.render(T,larg,larg,(0,1,0,1)); cc.update(focus=26*k,petit=.6); return (np.clip(st.grade(st.load(T),cc,3),0,1)*255).astype('uint8')[...,::-1]
if __name__=='__main__':
    OUT=AR[0]; larg,ech=(int(AR[1]),int(AR[2])) if len(AR)>2 and AR[1].isdigit() else (420,6); CL=[a for a in AR[1:] if not a.isdigit()] or ['mehdi','aminata']; OUT=OUT if OUT[0]=='/' else ICI_+'/'+OUT; s=scene(ech); L=[]
    for c in CL:
        p=perso(c); st=style3(c); M_=[]
        for v,y in VUES.items(): M_.append(np.hstack([cv2.resize(image(s,p,st,P,y,larg),(700,700),interpolation=cv2.INTER_AREA) for n,P in POSES.items()])); print(c,v,flush=True)
        L.append(np.vstack(M_)); [setattr(o,'hide_render',True) for o in p.tout()]
    cv2.imwrite(OUT,np.vstack(L),[1,92]); print('ok',flush=True)
