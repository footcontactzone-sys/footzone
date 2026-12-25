"""Vidéo « Le faux recruteur » : 3 images.   python3 recruteur1.py bus|main|carnet SORTIE.jpg [div] [ech]     (div 2 = brouillon)
Chaque image est contrôlée avant le calcul (verif_croise)."""
import sys,os; I_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[I_+'/../persos/groupe5',I_+'/../persos/groupe4',I_+'/../persos/groupe3',I_+'/../decors',I_+'/..']
import voir3 as V3; from voir3 import *; import match as M; from outils import *; import city,encrage,commun5,importlib,verif_croise as VC; from planches5 import attrape
R_=lambda:importlib.import_module('recruteur'); D='/tmp/r1/'; os.makedirs(D,exist_ok=True)
CRI=dict(bi=.06,bo=.04,lu=.02,ll=.10,nas=.4,mw=.23,mo=.15,ol=1.2,teeth=1,cl=-.01,cr=-.01,jaw=.24)
EFF=dict(bi=-.06,bo=.02,lu=.1,ll=.16,nas=.3,mw=.25,mo=.05,ol=1.,teeth=1,cl=.02,cr=.02,grin=.5)
def met(s,O,G,c,i,P,ex,x,y,z=0.):
    p=perso(c,i); f=dict(p.expr(ex)); P=dict(P); P=ecrire(s,p,P,x,y) if P.pop('_ecrit',0) else P; g=P.pop('regard',None); f.update(gx=g[0],gz=g[1]) if g else None; p.pose(attrape(p,dict(P,loc=(x,y,z),face=f)))
    for o in p.face.parts:
        if any(o.name.split('.')[0].endswith(q) for q in('dh','db','fond')): o.pass_index=i*10+1
    G[c]=VC.capture(p); O.append((c,i,p,f)); print(c,flush=True); return p
def ecrire(s,p,P,x,y):
    """la pointe du stylo vient toucher la page du carnet"""
    ob=lambda n:next(o for _,sd in((0,-1),(0,1)) for _,o in p.hand[sd] if n in o.name); P=dict(P); g=lambda o:(lambda M,v:v@M[:3,:3].T+M[:3,3])(np.array(o.matrix_world),B.getv(o).astype(float))
    for _ in range(7):
        p.pose(attrape(p,dict(P,loc=(x,y,0),face=p.expr('neutre')))); bpy.context.view_layer.update(); c=g(ob('carnet')); t=g(ob('stylo')); w=np.array(ob('stylo').matrix_world)[:3,3]; b=t[np.argsort(-np.linalg.norm(t-w,axis=1))[:12]].mean(0)
        m=c.mean(0); _,_,V=np.linalg.svd(c-m); n=V[2]; tete=np.array(p.HD)[:3,3]; n=n*np.sign(n@(tete-m)); d=m+n*(np.abs((c-m)@n).max()+.02)-b; C=np.array(p.B['chest'])[:3,:3]; C=C/np.linalg.norm(C,axis=0); e=C.T@d; P['handr']=tuple(np.array(P['handr'],float)+e*.9)
    print('stylo à',round(float(np.linalg.norm(d))*17.65,1),'cm de la page',P['handr'],flush=True); return P
def bus(s,O,G):
    import bus as BU; BU.rue_du_bus(s); T=BU.TR; s.ball((0,-900,0))
    P=dict(yaw=.42,hip=(.05,-.10,.35),hipr=(.02,.03,-.05),chest=(-.03,-.04,.06),head=(-.06,.05,.12),footr=(.50,-1.15,0,.0,.10),footl=(-.46,.95,1.80,.05,-.16),
        handl=(.02,-1.35,-1.42),elbl=(-.7,.30,-1.),mainl='demi',handdl=(.42,-.62,.62),handxl=(.10,.72,.62),handr=(-.92,-1.02,-1.02),elbr=(1,.1,-.6),mainr='relax',handdr=(-.75,-.20,.55),handxr=(0,1,.1))
    met(s,O,G,'recruteur',1,P,R_().LOUCHE,7.2,18.6,T)
    s.lights((7,18,8),(-.45,.9),1.05); s.r1.data.energy*=.30; s.r2.data.energy*=.45; return dict(cam=(26,-14,6.6),to=(8.5,20,8.9),lens=36,trait=.42,scene='nuit')
def main(s,O,G):
    city.lumiere(s); s.ball((-21.5,49.5,.64),(.4,0,.9))
    P=dict(yaw=1.12,hip=(0,-.10,-.10),hipr=(.03,.03,0),chest=(.16,-.02,-.06),head=(-.10,.09,-.42),handl=(-.02,-1.25,-1.45),elbl=(-.7,.30,-1.),mainl='demi',handdl=(.42,-.62,.62),handxl=(.10,.72,.62),handr=(.30,-2.30,-.80),elbr=(.45,.5,-1),mainr='ouverte',handdr=(.62,-.78,.06),handxr=(-.75,-.62,.10),footl=(-.55,.45,0,0,-.26),footr=(.50,-.75,0,0,.10))
    met(s,O,G,'recruteur',1,P,R_().LOUCHE,-15.2,45.,0.); s.lights((-14.5,45,8),(-.45,.9),.85)
    return dict(cam=(-6.,26.5,5.6),to=(-13.7,45,6.1),lens=33,trait=.45,scene='nuit')
def carnet(s,O,G):
    city.lumiere(s); K=(4.0,2.)
    P=dict(yaw=1.05,hipr=(0,.03,0),chest=(.08,-.02,.10),head=(.10,.04,.22),handl=(.10,-1.35,-1.18),elbl=(-.7,.30,-1.),mainl='demi',handdl=(.42,-.62,.62),handxl=(.10,.72,.62),handr=(-.02,-1.50,-.90),elbr=(.8,.35,-.9),mainr='poing',handdr=(-.52,-.42,-.30),handxr=(-.45,.35,-.75),footl=(-.55,.05,0,0,-.30),footr=(.60,-.25,0,0,.36))
    P['_ecrit']=1; met(s,O,G,'recruteur',1,P,R_().LOUCHE,-1.35,-15.5)
    P=dict(yaw=.10,hip=(.10,.0,-.42),hipr=(.05,.05,0),chest=(.22,-.10,-.16),head=(.02,.06,.05),footr=(.48,-1.25,.42,.15,.10),footl=(-.55,1.55,.95,.85,-.10),handl=(-1.15,-1.05,-1.55),elbl=(-1,.7,-.2),mainl='demi',handr=(1.35,.75,-1.75),elbr=(.6,1,-.1),mainr='demi',regard=(.1,-.2))
    k=met(s,O,G,'petit_frere',2,P,RI,*K).k; b=(K[0]+.95,K[1]-2.50,.64); s.ball(b,(.4,.2,.6)); G['ballon']=VC.boule(b,.64)
    P=dict(yaw=.55,hip=(0,.35,-4.72),hipr=(-.32,0,0),chest=(.12,0,.25),head=(-.05,.05,-.35),footl=(-.75,-3.4,0,-.35,-.30),footr=(.80,-2.5,0,0,.25),kneel=(-.25,-.35,1.),kneer=(.30,-.25,1.),handl=(-1.05,.95,-2.75),handr=(1.05,.95,-2.75),elbl=(-1,1,.1),elbr=(1,1,.1),mainl='ouverte',mainr='ouverte',handdl=(-.3,.8,-.45),handdr=(.3,.8,-.45),handxl=(0,-.5,-1),handxr=(0,-.5,-1))
    met(s,O,G,'enzo',3,P,'surprise',.6,12.)
    P=dict(yaw=-.55,hip=(.45,.1,-.75),hipr=(.05,-.22,0),chest=(.12,-.30,.55),head=(.02,.15,.55),footl=(-1.10,.25,0,0,-.30),footr=(1.75,-.45,0,0,.40),handl=(-2.0,-.5,-.7),elbl=(-.3,1,-.5),handr=(1.75,.3,-1.55),elbr=(.3,1,-.3),mainl='ouverte',mainr='ouverte')
    met(s,O,G,'karim',4,P,'surprise',9.3,14.)
    P=M.base(yaw=.0,hip=(0,.1,-.95),hipr=(.12,0,0),chest=(.52,0,0),head=(-.32,.05,.05),footl=(-.80,.10,0,0,-.25),footr=(.80,-.05,0,0,.25),handl=(-.72,-1.15,-2.60),handr=(.72,-1.15,-2.60),elbl=(-1,.4,-.2),elbr=(1,.4,-.2))
    met(s,O,G,'moussa',5,P,'effort' if 'effort' in B.EXPR else 'neutre',1.9,27.)
    s.lights((1,4,7),(0,1),.75); return dict(cam=(1.6,-34.,8.6),to=(1.2,4.,5.4),lens=30,trait=.30,scene='nuit')
RI=dict(bi=.02,bo=.01,ba=.25,lu=.16,ll=.24,mw=.262,mo=.120,ol=1.30,teeth=1,cl=.050,cr=.054,grin=.5,jaw=.22,nas=.3)
if __name__=='__main__':
    q,out=sys.argv[1:3]; div=int(sys.argv[3]) if len(sys.argv)>3 else 2; ech=int(sys.argv[4]) if len(sys.argv)>4 else 14; L,H=1080,1920; s=scene(ech); O=[]; G={}; c=globals()[q](s,O,G)
    if q=='bus': G['bus']=VC.objets([o for o in bpy.data.objects if o.name.split('.')[0] in('battant','marche','poteaua','bordure','panneau')])
    VC.verifie(G); s.camera(c['cam'],c['to'],c['lens']); T=D+q; cc=s.render(T+'.exr',L//div,H//div); d=float(np.linalg.norm(A(*c['cam'])-A(*c['to'])))
    cc.update(focus=d,petit=.4,recul=d,trait=c['trait'],finesse=.5,trames=.35,encrage=dict(scene=c['scene'],peau='simple'),persos=[encrage.infos(p,f) for _,_,p,f in O]); st=commun5.style_propre(V3.StyleG(propre(style(L,H,seuils={i:encre(n) for n,i,_,_ in O}))))
    p=st.load(T+'.exr'); im=st.cl(st.grade(p,cc,3)); b=st.st; P0=b.load(T+'.exr')
    for h in(city.HALOS if q!='bus' else [((x,61,17.8),6,.5,'#ffd98a') for x in(-30,30,58)]): im=halo(b,im,P0,cc,L,H,*h)
    cv2.imwrite(out,np.uint8(np.clip(im,0,1)*255)[...,::-1],[1,94]); print(out)
