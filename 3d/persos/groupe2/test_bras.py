"""Bras en images fixes : python3 test_bras.py calcul cle [ancien] ; tendu, 90°, plié à fond x face, profil, dos -> /tmp/tb/"""
import sys; from voir2 import *; D='/tmp/tb/'; os.makedirs(D,exist_ok=True)
POSES=dict(tendu=(2.95,-.75,-1.10),droit=None,fond=None)
def pose(p,n):
    S=dict(tendu=dict(handr=(2.95,-1.0,-1.2),elbr=(0,.4,-1)),droit=dict(handr=(1.35,-1.75,.10),elbr=(.75,.35,-1)),fond=dict(handr=(.95,-.55,.55),elbr=(1,.15,-1)))[n]
    return dict(p.c.get('pose0',{}),loc=(0,0,0),yaw=0,face=p.expr('neutre'),mainr='poing',**S)
if __name__=='__main__':
    import finition; c=sys.argv[2]; av=len(sys.argv)>3; s=scene(6); p=perso(c,**({} if av else dict(bras='v2'))); st=style(1080,1080,seuils={1:encre(c)},doux=(1,) if c=='ines' else ()); k=getattr(p,'k',1.); T='/tmp/tb_%s.exr'%c
    F_=os.environ.get('SEUL','').split(',') if os.environ.get('SEUL') else 0
    for n in('tendu','droit','fond'):
        for vn,an in(('face',0.),('profil',np.pi/2),('dos',np.pi)):
            if F_ and n+'_'+vn not in F_: continue
            P=pose(p,n); P['yaw']=-an if vn!='profil' else -np.pi/2+.0; p.pose(P); C=(np.array(p.world.get('e_',(0,0,0))) if 0 else None)
            y=P['yaw']; g=np.array([1.75*np.cos(y)+.8*np.sin(y)*0,0,7.5]); x=1.55*np.cos(y)-(-.9)*np.sin(y); to=np.array([x,0,7.35])*k; s.camera((to[0],-14*k,to[2]+.3*k),tuple(to),62 if vn!='profil' else 62); s.lights((0,0,8*k),(0,1),.7); cc=s.render(T,540,540); cc.update(focus=14*k,petit=.4); im=finition.styler(st,T,cc) if c=='ines' else st.cl(st.grade(st.load(T),cc,3)); cv2.imwrite(D+'%s_%s_%s%s.png'%(c,n,vn,'_av' if av else ''),cv2.resize(np.uint8(im*255)[...,::-1],(540,540),interpolation=cv2.INTER_AREA))
