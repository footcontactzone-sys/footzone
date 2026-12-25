"""Rendu des décors et objets : scène du city (../env.py) + éléments des anciens décors (anim2/engine.js) refaits en 3D, style encre + trames."""
import sys,os,pickle; ICI3=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[ICI3,ICI3+'/../objets',ICI3+'/../persos/groupe2']
from voir2 import *; import env; from env import texmat,quad,boxo; from vieux import tube; import bpy; from PIL import Image,ImageDraw,ImageFont; A=lambda *a:np.array(a,float); ANT=ICI3+'/../polices/Anton-Regular.ttf'
def suppr(*noms):
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in noms: bpy.data.objects.remove(o)
def rendre(s,sortie,cam,to,lens,seuils={},focus=None,petit=1.,ech=None,L=1080,H=1920,div=2,halos=(),tels=(),doux=(),k=1.,fin=3,vider=False,mince=0):
    if ech: s.S.cycles.samples=ech
    s.camera(cam,to,lens); T=os.path.splitext(sortie)[0]+'.exr'; cc=s.render(T,L//div,H//div); vider and bpy.ops.wm.read_factory_settings(use_empty=True); cc.update(focus=focus or float(np.linalg.norm(A(*cam)-A(*to))),petit=petit,mince=mince); pickle.dump((cc,L,H,seuils,doux,halos,fin),open(T[:-4]+'.pkl','wb')); st=style(L,H,seuils=seuils,doux=doux); im=st.cl(st.grade(st.load(T),cc,fin)); p=st.load(T)
    for h in halos: im=halo(st,im,p,cc,L,H,*h)
    for t in tels: im=t.coller(im,p['Object Index'],cc,L,H)
    cv2.imwrite(sortie,np.uint8(np.clip(im,0,1)*255)[...,::-1],[1,94]); print(sortie,flush=True)
def halo(st,im,p,cc,L,H,X,r,f,col='#fff0c0',rayon=None):
    """lueur de lampe : disque tramé + rayons doux, seulement devant ce qui est plus loin que la lampe"""
    c=cc['cam']; q=(A(*X)-c[:3,3])@c[:3,:3]
    if q[2]>-.5: return im
    fo=cc['lens']/24*H; x,y=L/2+q[0]/-q[2]*fo,H/2-q[1]/-q[2]*fo; R=r*fo/-q[2]; d=np.hypot(st.XX-x,st.YY-y)/R; z=cv2.resize(p['Depth'],(L,H)); dev=cv2.GaussianBlur((z>-q[2]-3).astype(np.float32),(0,0),2.); g=np.exp(-d*2.6)*1.0; tr=st.sst(.0,.16,g*1.25-st.HB*.75)*(d<1.6); a=np.clip(g*.75+tr*.16*cc.get('trames',1.),0,1)*f*(.25+.75*dev); return im*(1-a[...,None]*.85)+st.hexc(col)*a[...,None]*.95
def restyler(ref,sortie):
    """refait seulement le style (encre, trames) d'un rendu gardé : ref sans extension"""
    cc,L,H,se,doux,halos,fin=pickle.load(open(ref+'.pkl','rb')); st=style(L,H,seuils=se,doux=doux); im=st.cl(st.grade(st.load(ref+'.exr'),cc,fin)); p=st.load(ref+'.exr')
    for h in halos: im=halo(st,im,p,cc,L,H,*h)
    cv2.imwrite(sortie,np.uint8(np.clip(im,0,1)*255)[...,::-1],[1,94])
# ------------------------------------------------------------------ mobilier de rue des anciens décors
def lampadaire(x,y,h=17,allume=True):
    tube([([(x,y,0),(x,y,h)],.17)],1,B.mat('lampad','#27405a',rough=.4),'lampad',95,1); q=B.grid((-1.3,)*3,(1.3,)*3,.10); v,f=B.mesh(B.ell(q[0],(0,0,0),(1.,1.,1.)),q[1],.10); B.obj('globe',v+A(x,y,h+.8),f,B.mat('globe','#fff0c0',emit=5. if allume else 0),96)
    if allume: l=bpy.data.lights.new('lampe','POINT'); l.energy=5200; l.color=(1,.80,.50); l.shadow_soft_size=1.; o=bpy.data.objects.new('lampe',l); bpy.context.scene.collection.objects.link(o); o.location=(x,y,h+.6); o.visible_camera=False
def extrude(nom,P,y0,y1,m,idx):
    n=len(P); V=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; o=B.obj(nom,V,F,m,idx)
    for q in o.data.polygons: q.use_smooth=False
    return o
def voiture(x,y,cap,col,idx=124):
    """berline inventée, garée"""
    O=[]; C=[(-11.6,2.2),(-11.8,4.6),(-10.9,5.6),(-6.6,6.1),(-3.6,8.5),(3.9,8.6),(7.6,6.2),(11.2,5.5),(11.9,4.4),(11.7,2.2)]; O.append(extrude('auto',C,-4.6,4.6,B.mat('auto',col,rough=.35,spec=.5),idx)); vi=B.mat('vitre','#1b2947',rough=.2,spec=.7)
    for y0 in(-4.68,4.62): O+=[extrude('vitre',[(-5.7,6.15),(-3.3,8.05),(-.1,8.1),(-.1,6.2)],y0,y0+.06,vi,idx+1),extrude('vitre',[(.5,6.2),(.5,8.1),(3.6,8.15),(6.3,6.2)],y0,y0+.06,vi,idx+1)]
    O+=[extrude('vitre',[(-6.75,6.18),(-3.75,8.55),(-3.68,8.42),(-6.6,6.08)],-4.0,4.0,vi,idx+1),extrude('vitre',[(4.0,8.66),(7.7,6.28),(7.55,6.15),(3.9,8.5)],-4.0,4.0,vi,idx+1)]
    t=np.linspace(0,2*np.pi,29)[:-1]
    for X in(-7.3,7.3):
        for y0,y1 in((-4.75,-3.),(3.,4.75)): O+=[extrude('pneu',[(X+2.05*np.cos(a),2.05+2.05*np.sin(a)) for a in t],y0,y1,B.mat('pneu','#10131f',rough=.8),idx+2)]; e=-4.80 if y0<0 else 4.74; O+=[extrude('jante',[(X+1.15*np.cos(a),2.05+1.15*np.sin(a)) for a in t],e,e+.06,B.mat('jante','#9aa6bd',rough=.3),idx+3)]
    for ya in(-3.4,3.4): O+=[boxo('phare',(-11.75,ya,4.4),(.25,1.7,.75),B.mat('phare','#ffe9b0',emit=1.2),idx+3),boxo('feu',(11.8,ya,4.4),(.25,1.7,.75),B.mat('feu','#ff3b4e',emit=.9),idx+3)]
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(cap,4,'Z')
    for o in O: o.matrix_world=M
def mur_tag(P,Q,h=9.,mot='LYON'):
    """mur gris avec le tag de l'ancien décor"""
    l=np.hypot(Q[0]-P[0],Q[1]-P[1]); w=int(l*28); hh=int(h*28); im=Image.new('RGB',(w,hh),(86,92,128)); d=ImageDraw.Draw(im); r=np.random.default_rng(4)
    for z in range(0,hh,56): d.line([(0,z),(w,z)],fill=(70,75,108),width=3); [d.line([(x+(z//56%2)*56,z),(x+(z//56%2)*56,z+56)],fill=(70,75,108),width=3) for x in range(0,w,112)]
    f=ImageFont.truetype(ANT,int(hh*.62)); d.text((w*.5+7,hh*.52+8),mot,font=f,fill=(16,14,34),anchor='mm',stroke_width=12,stroke_fill=(16,14,34)); d.text((w*.5,hh*.52),mot,font=f,fill=(34,197,94),anchor='mm',stroke_width=5,stroke_fill=(240,250,244)); quad('murtag',[(*P,0),(*Q,0),(*Q,h),(*P,h)],texmat('murtag',np.array(im),rough=.9),126); n=A(-(Q[1]-P[1]),Q[0]-P[0])/l
    V=[(*P,h),(*Q,h),(*(A(*Q)+n*1.2),h),(*(A(*P)+n*1.2),h)]; quad('murtete',V,B.mat('murtete','#4a5078',rough=.9),127)
def banc(x,y,cap):
    O=[boxo('banc',(0,k*.62-.62,2.55),(8.5,.5,.22),B.mat('bois','#a5643a',rough=.8),128) for k in range(3)]+[boxo('banc',(0,.95,3.5+k*.75),(8.5,.2,.5),B.mat('bois','#a5643a',rough=.8),128) for k in range(2)]+[boxo('pied',(a,.1,1.25),(.3,1.7,2.5),B.mat('fonte','#27304a',rough=.5),129) for a in(-3.4,3.4)]+[boxo('pied',(a,1.05,3.4),(.3,.2,2.2),B.mat('fonte','#27304a',rough=.5),129) for a in(-3.4,3.4)]; M=Matrix.Translation((x,y,0))@Matrix.Rotation(cap,4,'Z')
    for o in O: o.matrix_world=M
def poubelle(x,y): t=np.linspace(0,2*np.pi,25)[:-1]; o=B.obj('poub',[(x+(.95+.12*k)*np.cos(a),y+(.95+.12*k)*np.sin(a),z) for k,z in((0,.3),(1,3.9)) for a in t],[(i,(i+1)%24,24+(i+1)%24,24+i) for i in range(24)]+[tuple(range(24,48))],B.mat('poub','#2f6b52',rough=.6),128); return o
def rue(s):
    """éléments fixes autour du city, repris des anciens décors : lampadaires, voitures, mur tagué"""
    for x,y in((-24,66),(22,66),(50,64),(-52,64)): lampadaire(x,y)
    voiture(-4,69.5,0.,'#d9dde8'); voiture(46,69.5,np.pi,'#c0262d'); mur_tag((8,64.5),(36,64.5),9.)
