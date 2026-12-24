"""Contrôle de la main au repos : python3 planche_mains.py SORTIE.jpg [cle …]      (mehdi par défaut)
Une ligne par perso : main droite (dos, paume), main gauche (dos, paume), puis les bras qui pendent, vus de face et de trois quarts."""
import sys,os; ICI_=os.path.dirname(os.path.abspath(__file__)); AR=sys.argv[1:]; os.chdir(ICI_+'/persos/groupe3'); sys.path[:0]=[ICI_+'/persos/groupe3',ICI_+'/persos/groupe2',ICI_+'/persos',ICI_]; sys.argv=['x']
from voir3 import *; import encrage,finition
BAS=dict(handl=(-.75,-.35,-2.95),elbl=(-.6,1,-.2),handr=(.75,-.35,-2.95),elbr=(.6,1,-.2),handdl=(0,0,-1),handdr=(0,0,-1),mainl='relax',mainr='relax')
PEND=dict(handl=(-.46,-.16,-3.12),elbl=(-.45,1,-.2),handr=(.46,-.16,-3.12),elbr=(.45,1,-.2),mainl='relax',mainr='relax')
VUES=(('MAIN DROITE, DOS',-1,(0,1,0)),('MAIN DROITE, PAUME',-1,(0,-1,0)),('MAIN GAUCHE, DOS',1,(0,1,0)),('MAIN GAUCHE, PAUME',1,(0,-1,0)))
def rendre(s,p,st,c,P,cam,to,lens,foc,w,h,T='/tmp/mains.exr',petit=0.,scene='jour'):
    k=getattr(p,'k',1.); f=p.expr('neutre'); p.pose(dict(P,loc=(0,0,0),face=f)); cam,to=(cam(k),to(k)) if callable(cam) else (cam,to); s.camera(cam,to,lens); s.lights((0,0,8*k),(0,1),.7); cc=s.render(T,w,h); cc.update(focus=foc*k,petit=petit,persos=[encrage.infos(p,f,doux=c in FILLES)],cle=c,encrage=dict(dosage='moyen',scene=scene),mesure={}); im=finition.styler(st,T,cc,(1,)) if c in FILLES else st.grade(st.load(T),cc,3); return cv2.resize((np.clip(im,0,1)*255).astype('uint8')[...,::-1],(w,h),interpolation=cv2.INTER_AREA).copy()
if __name__=='__main__':
    OUT=AR[0]; OUT=OUT if OUT[0]=='/' else ICI_+'/'+OUT; s=scene(8); L=[]
    for c in AR[1:] or ['mehdi']:
        p=perso(c); st=style3(c); R=[]
        for t,sd,pa in VUES:
            P=dict(BAS,handxl=pa,handxr=pa); po=lambda k:np.array([o for n,o in p.hand[sd] if n=='relax'][0].matrix_world)[:3,3]
            R.append((t,rendre(s,p,st,c,P,lambda k:tuple(po(k)+A(0,-6.2,-.10)*k),lambda k:tuple(po(k)+A(0,0,-.42)*k),105,6.2,640,640)))
        for t,y in(('BRAS QUI PENDENT, DE FACE',0.),('DE TROIS QUARTS',-.7)): R.append((t,rendre(s,p,st,c,dict(PEND,yaw=y),lambda k:(0,-15*k,6.6*k),lambda k:(0,0,6.1*k),70,15,640,640,petit=.5)))
        for t,im in R: cv2.rectangle(im,(0,600),(640,640),(18,12,10),-1); cv2.putText(im,t,(14,629),cv2.FONT_HERSHEY_DUPLEX,.8,(255,255,255),1,cv2.LINE_AA)
        L.append(np.hstack([r[1] for r in R])); print(c,flush=True); [setattr(o,'hide_render',True) for o in p.tout()]
    cv2.imwrite(OUT,np.vstack(L),[1,93]); print('ok',flush=True)
