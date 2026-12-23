"""Mise en scène 4 s : rendu par couches. python3 film5.py DOSSIER LARGEUR [noms]   (images fixes pour l'instant, vidéo après accord)"""
import sys,os,pickle,time
from mise5 import *; import cadrage; from scene import Scene; import env,OpenEXR,cv2
D,w=sys.argv[1],int(sys.argv[2]); h=w*16//9; os.makedirs(D,exist_ok=True); D=os.path.abspath(D)
s=Scene(24); m,r,b=acteurs(s.M,s.R); cadrage.init(m,r,b)
def lire(p):
    P={}
    for q in OpenEXR.File(p).parts:
        ch=q.channels; k=list(ch)[0].split('.')[1]; P[k]=np.stack([v.pixels for v in ch.values()],-1).astype(np.float32) if len(ch)>1 else list(ch.values())[0].pixels.astype(np.float32)
    return P
def lumiere(v,k=.80):
    f=unit(A(*(v['to']-v['cam'])[:2],0)); c=A(*v['to'][:2],5.); s.lights(tuple(v['to']),tuple(f[:2]),k); env.aim(s.key,c-f*19-A(f[1],-f[0],0)*15+A(0,0,15),c); s.key.data.energy=2600*k*5.2; s.key.data.size=8
def ombre(v,qui):
    f=v['to']-v['cam']; f=unit(A(f[0],f[1],0)); rt=A(f[1],-f[0],0); dv=rt*.55-f*.42; O_=np.zeros((h*2,w*2),np.uint8); M_=np.array(s.cam.matrix_world); r_,up,d=M_[:3,0],M_[:3,1],-M_[:3,2]; fo=v['lens']/24
    def pr(V): q=V+dv*V[:,2:3]; q[:,2]=.01; q=q-v['cam']; z=np.maximum(q@d,.3); return np.stack([(.5+(q@r_)/z*fo*16/9)*2*w,(.5-(q@up)/z*fo)*2*h],-1)
    L=[s.E.ball]
    for a,q in((m,'m'),(r,'r')): L+=[o for o in a.ch.tout() if not o.hide_render and len(o.data.polygons)>30] if q in qui else []
    for o in L:
        V=getv(o)@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3]; Q=pr(V.astype(float)); me=o.data; n4=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',n4); ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix)
        st_=np.r_[0,np.cumsum(n4)[:-1]]; F=ix.reshape(-1,4) if (n4==4).all() else ix[st_[:,None]+np.minimum(np.arange(4)[None],n4[:,None]-1)]      # quads et triangles (bras simples)
        for p in np.int32(np.clip(Q[F],-4000,8000)*16): cv2.fillConvexPoly(O_,p,255,cv2.LINE_AA,4)
    return cv2.resize(cv2.morphologyEx(O_,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def poser(I):
    ma,ba=M5 if I.get('fuite') else (m,b)
    for a,t,q,d in((ma,I['tm'],'m',I.get('dm',(0,0))),(r,I['tr'],'r',I.get('dr',(0,0)))):
        P=a.P(float(t)); lag=a.simule(float(t)-14,float(t)+.01,[float(t)])[float(t)]; P['loc']=tuple(np.array(P['loc'])+A(d[1],-d[0],0)); P['lag']=lag
        if q in I.get('face',{}): P['face'].update(I['face'][q])
        if q in I.get('mains',{}): P['mainl']=P['mainr']=I['mains'][q]; ca=unit((I['cam_'] if 'cam_' in I else P['loc'])-np.array(P['loc'])); c_=a.cap(float(t)); lt=A(math.cos(c_),math.sin(c_),0); P['paumel']=unit(ca+lt*.35); P['paumer']=unit(ca*.8-lt*.5)      # paume vers la caméra : on voit les doigts repliés
        if q in I.get('tete',{}): P['head']=tuple(np.array(P['head'])+A(*I['tete'][q]))
        a.ch.pose(P)
    d=I.get('dm',(0,0)); s.E.ball.matrix_world=Matrix.Translation(A(d[1],-d[0],0))@ba.mat(float(I['tm']))
DEC=[o for o in s.E.__dict__.values()] and [o for o in bpy.data.objects if o.type=='MESH' and o not in s.M.tout() and o not in s.R.tout() and o!=s.E.ball]
def decor(vis):
    for o in DEC: o.hide_render=not vis
def couche(nom,v,perso,dec,balle,ech=24):
    s.M.visible('m' in perso); s.R.visible('r' in perso); decor(dec); s.E.ball.hide_render=not balle; s.S.cycles.samples=ech; c=s.render('%s/_%s.exr'%(D,nom),w,h); P=lire('%s/_%s.exr'%(D,nom))
    if dec: P['Ombre']=ombre(v,perso if balle else '') if perso else np.zeros((h,w),np.float32)
    return P,c
def image(nom,I,quoi=('fond','plein','avant')):
    t=time.time(); poser(I); v=I['vue'](m,r) if callable(I['vue']) else I['vue']; I['cam_']=v['cam']; poser(I); s.camera(v['cam'],v['to'],v['lens'],v.get('roulis',0.)); lumiere(v,I.get('lum',.80)); av=I.get('avant',''); qui=''.join(q for q in I['qui'] if q!=av); R={}
    if I.get('flou_fond') : R['fond']=couche('f',v,'',True,False)[0]
    R['plein'],c=couche('p',v,qui,True,True)
    if av: R['avant']=couche('a',v,av,False,False)[0]
    decor(True); c.update(focus=float(np.linalg.norm(m.W(*(np.array(m.bassin(I['tm']))+np.array(I.get('dm',(0,0)))),5)-v['cam'])) if 'focus' not in I else I['focus'],petit=I.get('petit',1.),lisse=I.get('lisse',0.),t=0.,fx={k:I[k] for k in('flou_fond','flou_avant','fx','roulis') if k in I},balle=px(v,b.pos(I['tm'])+A(I.get('dm',(0,0))[1],-I.get('dm',(0,0))[0],0)),v=v)
    pickle.dump((R,c),open('%s/%s.pkl'%(D,nom),'wb'),4); print(nom,round(time.time()-t,1),'s',flush=True)
def yeux(t,az,l,**k):
    def f(m,r):
        hd=np.array(m.ch.HD); o=hd[:3,:3]@A(k.get('dx',0),-.9,k.get('dz',.02))+hd[:3,3]; a=math.radians(az); return dict(cam=o+A(-math.cos(a)*7,-math.sin(a)*7,.1),to=o,lens=l,roulis=k.get('ro',0.))
    return f
def visage_rayan(az,d,haut,l,cx,cy):
    def f(m,r):
        h_=np.array(r.ch.HD@Vector((0,-.4,-.1))); a=math.radians(az); cam=h_+A(-math.sin(a)*d,math.cos(a)*d,haut); F=unit(h_-cam); rt=unit(np.cross(F,[0,0,1])); up=np.cross(rt,F); vh=24/l*d; return dict(cam=cam,to=h_+rt*(.5-cx)*vh*9/16-up*(.5-cy)*vh,lens=l)
    return f
def fuite(cap=.18,f0=27.,g0=-7.6):
    p=enchainer([course.clip(12,buste=.80,expression='effort')],cap=cap,f0=f0,g0=g0); p['bras_avant']=PM_['bras_avant']; a=Acteur(s.M,O,p); return a,touches.ballon(a,p['touches'])[0]
M5=fuite()
def jeu(t,an,d=40,ro=-.12): return cadrage.ajuste(vue(30.,.6,4.4,an,d,1.8,72,ro),t)
FIXES={
 '1':dict(tm=3,tr=3,qui='m',vue=cadrage.decale(vue(1.54*3+1.1,-.25,4.1,44,17,.6,31.6),-22,-42),petit=.6),
 '2':dict(tm=20,tr=20,qui='m',vue=lambda m,r:cadrage.decale(yeux(20,104,126,dz=.05,dx=-.06,ro=.05)(m,r),-52,-10),petit=0.,lisse=1.,focus=7.,flou_fond=16,face=dict(m=dict(gx=1.9,blanc=1,net=1,br=.050,bl=-.02,ba=-.15))),
 '3':dict(tm=19.5,tr=21,qui='mr',avant='r',flou_avant=17,flou_fond=5,dr=(0,.34),vue=dict(cam=W_(37,-2.5,1.2),to=W_(26.6,.06,1.42),lens=52),petit=.3,focus=10.8),
 '4':dict(tm=26.4,tr=26.4,qui='mr',mains=dict(m='poing'),vue=lambda m,r:jeu(26.4,-50),petit=1.,fx='vitesse'),
 '4flash':dict(tm=25,tr=25,qui='mr',mains=dict(m='poing'),vue=lambda m,r:jeu(25,-50),petit=1.,fx='flash'),
 '5':dict(tm=19,tr=26.5,qui='mr',fuite=1,tete=dict(r=(0,.20,0)),dr=(-14,0),vue=visage_rayan(0,8,1.6,41,.325,.50),petit=.35,focus=8.)}
if __name__=='__main__':
    for n in (sys.argv[3].split(',') if len(sys.argv)>3 else FIXES): image(n,FIXES[n])
