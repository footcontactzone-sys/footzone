"""Chemin le long du grillage, portail ouvert : python3 chemin.py vide|arrivee SORTIE.jpg [div]"""
from outils import *
XG=-42.; Y0,Y1=-9.,2.                                                             # portail dans le grillage gauche, ouvert sur le chemin
def grillage(a,b,h=15.,barre=True):
    """panneau de grillage entre deux points du sol, avec ses poteaux"""
    m=bpy.data.materials.get('grillage'); l=np.hypot(b[0]-a[0],b[1]-a[1])/4; quad('grille',[(*a,0),(*b,0),(*b,h),(*a,h)],m,94,((0,0),(l,0),(l,h/3.75),(0,h/3.75))); fm=B.mat('fer','#1b3b52',rough=.4); n=max(1,round(np.hypot(b[0]-a[0],b[1]-a[1])/9)); P=[A(*a)+(A(*b)-A(*a))*k/n for k in range(n+1)]
    tube([([(*p,0),(*p,h+.35)],.17) for p in P]+[([(*a,h),(*b,h)],.13),([(*a,.25),(*b,.25)],.09)],1,fm,'pot',95,2)
def portail(ouvert=1.25):
    """cadre + porte en tubes, poignée ; tourne autour du poteau du fond (Y1), vers le chemin : l'ouverture reste visible"""
    h=11.6; fm=B.mat('ferp','#22c55e',rough=.45); tube([([(XG,Y0,0),(XG,Y0,h),(XG,Y1,h),(XG,Y1,0)],.27)],1,fm,'cadre',92,2); m=bpy.data.materials.get('grillage'); l=Y1-Y0; quad('grille',[(XG,Y0,h),(XG,Y1,h),(XG,Y1,15),(XG,Y0,15)],m,94,((0,0),(l/4,0),(l/4,.9),(0,.9))); tube([([(XG,Y0,15),(XG,Y1,15)],.13)],1,bpy.data.materials['fer'],'pot',95,2)
    d=A(-np.sin(ouvert),-np.cos(ouvert)); p=lambda k,z:(XG+d[0]*k*(l-.5)-.1,Y1+d[1]*k*(l-.5)-.1,z); zh=h-.5
    tube([([p(0,.5),p(0,zh),p(1,zh),p(1,.5),p(0,.5)],.20),([p(0,5.6),p(1,5.6)],.13)],1,fm,'porte',92,2); quad('grille',[p(0,.5),p(1,.5),p(1,zh),p(0,zh)],m,94,((0,0),(l/4,0),(l/4,2.7),(0,2.7))); boxo('serrure',p(.955,5.6),(.7,.7,1.5),B.mat('serr','#10203a',rough=.4),93)
def construire(s):
    suppr('tr','feuil')
    for o in list(bpy.data.objects):                                              # le côté gauche du grillage est refait avec l'ouverture
        n=o.name.split('.')[0]
        if n=='grille' and all(abs(v.co.x+42)<.1 for v in o.data.vertices): bpy.data.objects.remove(o)
        elif n=='pot' and o.type=='CURVE' and all(abs(q.co.x+42)<.1 for w in o.data.splines for q in w.points): bpy.data.objects.remove(o)
    grillage((XG,-60),(XG,Y0)); grillage((XG,Y1),(XG,60)); portail()
    N=1024; r=np.random.default_rng(8); t=np.zeros((N,256,3),np.float32)+(112,108,138); t*=1+.05*cv2.resize(r.normal(0,1,(256,64)).astype(np.float32),(256,N))[...,None]+.05*r.normal(0,1,(N,256,1))      # bitume, joints, bordures claires
    for y in range(0,N,128): cv2.line(t,(16,y),(240,y),(84,80,112),3)
    t[:,:12]=(196,192,206); t[:,-12:]=(196,192,206); t[:,12:15]=(70,66,96); t[:,-15:-12]=(70,66,96); r2=[(60,300),(190,760),(120,930)]
    for x,y in r2: cv2.ellipse(t,(x,y),(26,17),0,0,360,(92,88,122),-1)
    quad('chemin',[(-61,-90,.05),(-45,-90,.05),(-45,90,.05),(-61,90,.05)],texmat('chemin',np.clip(t,0,255).astype(np.uint8),rough=.85),91); quad('seuil',[(-45.2,Y0,.06),(-41.5,Y0,.06),(-41.5,Y1,.06),(-45.2,Y1,.06)],B.mat('seuil','#77739a',rough=.85),91)
    quad('parking',[(-120,-90,.04),(-68,-90,.04),(-68,90,.04),(-120,90,.04)],B.mat('parking','#33365c',rough=.8),91)
    for y in(-34,14,62): lampadaire(-63.2,y)
    voiture(-76,-4,np.pi/2,'#c0262d'); voiture(-76,27,np.pi/2,'#d9dde8'); banc(-62.2,28,-np.pi/2-np.pi); poubelle(-62.4,21); mur_tag((-84,72),(-47,72),9.); rue(s)
    tm=[B.mat('arb%d'%k,c,rough=.9) for k,c in enumerate(('#1f7a4d','#2a8f63'))]; R=np.random.default_rng(3)
    for i,(x,y,k) in enumerate(((-66,-8,.8),(-66,42,.9),(-37,78,1.))):
        tube([([(x,y,0),(x,y,9)],.6)],1,B.mat('tronc2','#5a3a2e'),'tr',130,1); p,lo,h=B.grid((-9,)*3,(9,)*3,.6); d=np.linalg.norm(p,axis=-1)-3.4
        for _ in range(7): c=R.normal(0,2.2,3); d=B.su(d,np.linalg.norm(p-np.float32(c),axis=-1)-R.uniform(2.2,3.4),.8)
        v,f=B.mesh(d,lo,h); B.obj('feuil',v*1.1*k+A(x,y,13.5),f,tm[i%2],131+i%2)
    for i in range(9): x,y=-43.6-R.uniform(0,.6),R.uniform(-55,-14)+(0 if i<5 else 60); c=R.uniform(.5,.9); q=B.grid((-1.2,)*3,(1.2,)*3,.09); v,f=B.mesh(np.minimum(B.ell(q[0],(0,0,0),(1.,.8,.7)),B.ell(q[0],(.4,.3,.2),(.6,.6,.6))),q[1],.09); B.obj('touffe',v*c+A(x,y,.2),f,tm[1],132)
def ballon_sous_le_bras(p,s,P,sd=1,centre=None):
    """ballon calé entre la hanche et l'avant-bras : à appeler après p.pose(P) (la pose BRAS_BALLON donne la place du bras)"""
    k=getattr(p,'k',1.); l=A(*P.get('loc',(0,0,0))); y=P.get('yaw',0); c=A(*(centre or CENTRE))*A(sd,1,1)*k; c=A(c[0]*np.cos(y)-c[1]*np.sin(y),c[0]*np.sin(y)+c[1]*np.cos(y),c[2])+l; s.E.ball.matrix_world=Matrix.Translation(c)@Matrix.Rotation(.5,4,'X')@Matrix.Rotation(.7,4,'Z')
CENTRE=(1.50,-.12,5.90); BRAS_BALLON=dict(handr=(.98,-.50,-2.30),elbr=(.95,.75,-.1),mainr='relax',handdr=(-.72,-.10,-.52),handxr=(-.30,.42,.80))
CENTRE2=(1.75,-.40,6.0); BRAS_BALLON2=dict(BRAS_BALLON,handr=(1.80,-.20,-2.10),elbr=(2.,.75,-.1))          # À UTILISER maintenant : ballon vraiment calé, ni dans le buste ni dans la main (contrôlé avec verif_croise.py) ; ballon_sous_le_bras(p,s,P,centre=CENTRE2)
H=[((-63.2,y,17.8),7,.75,'#ffd98a') for y in(-34,14,62)]+[((x,y,17.8),6,.5,'#ffd98a') for x,y in((-24,66),(-52,64))]
if __name__=='__main__':
    quoi,out=sys.argv[1:3]; div=int(sys.argv[3]) if len(sys.argv)>3 else 2; s=scene(20); construire(s); s.ball((-47.6,-22,.69),(.4,0,.9)); se={}
    if quoi=='arrivee':
        p=perso('karim'); se={1:encre('karim')}; P=dict(p.c.get('pose0',{}),loc=(-54.7,-20.5,0),yaw=.16,chest=(-.02,.05,.04),head=(.02,.14,.02),handl=(-.52,.25,-3.05),footl=(-.40,.85,.12,.30,-.10),footr=(.42,-.75,0,-.05,.12),face=p.expr('content'),**BRAS_BALLON); p.pose(P); ballon_sous_le_bras(p,s,P)
    s.lights((-53,-19,7),(0,1),.8); rendre(s,out,(-52.6,-44,7.0),(-49.4,10,10.6),25,seuils=se,focus=24,petit=.6,halos=H,div=div)
