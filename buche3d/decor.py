# objets de la bûche (ajoutés au salon) : 3 bûches, dinde entière puis os, canapé
def buche(i,x,y,rz=0.,e_=1.):
    q=B.grid((-1.35,-.75,-.1),(1.35,.75,1.05),.034); p=q[0]; X,Y,Z=p[...,0],p[...,1],p[...,2]; a=np.arctan2(Z-.42,Y); r=np.hypot(Y,Z-.42); d=np.maximum(r-.42-.022*np.sin(a*9+X*1.3)-.012*np.sin(X*17+a*4),np.abs(X)-1.08); br=np.maximum(np.hypot(X-.35-(Z-.8)*.5,Y+.12)-.15,np.abs(Z-.86)-.17); d=B.su(d,br,.05); v,f=B.mesh(d,q[1],.034)
    a=np.arctan2(v[:,2]-.42,v[:,1]); r=np.hypot(v[:,1],v[:,2]-.42); bout=np.abs(v[:,0])>1.045; sp=.5+.5*np.sin(a+r*34); C=lin('#5b2f17')*(1-(.5+.5*np.sin(a*9+v[:,0]*1.3)))[:,None]+lin('#8a4b25')*(.5+.5*np.sin(a*9+v[:,0]*1.3))[:,None]; C[bout]=(lin('#f3d9a4')*sp[:,None]+lin('#7a3f1f')*(1-sp)[:,None])[bout]; ne=B.ss1(.74,.84,v[:,2]+.03*np.sin(v[:,0]*13)); C=C*(1-ne)[:,None]+lin('#fbf6ec')*ne[:,None]
    O=[B.obj('buche%d'%i,v,f,B.mat('d_buche',vcol=True,rough=.6),180+i,C)]
    for k in range(3): o=tour('baie',[(.085*np.sin(q_),-.085*np.cos(q_)) for q_ in np.linspace(0,np.pi,8)],mt('baie','#d81e3a',rough=.25,spec=.8),184,12); o.matrix_world=Matrix.Translation((-.45+.12*(k%2),-.05+.10*k-.1,.92)); O.append(o)
    for s_ in(-1,1): V=[(-.40,0,.90),(-.40+s_*.22,-.10,.98),(-.40+s_*.44,0,.93),(-.40+s_*.22,.10,.98)]; O.append(B.obj('houx',V,[(0,1,2,3)],mt('houx','#1f8f4e',rough=.6),185))
    pl=pose_(tour('ass',[(0,.05),(1.0,.05),(1.25,.10),(1.45,.20),(1.49,.17),(1.15,0),(0,0)],mt('ass2','#f7f3ea',rough=.25,spec=.6),162),x,y,ZT,e_)
    for o in O: o.matrix_world=Matrix.Translation((x,y,ZT+.06*e_))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(e_,4)@o.matrix_world
    return O
BU=[buche(0,-2.15,-5.35,.12,.74),buche(1,.05,-5.6,-.06,.74),buche(2,2.2,-5.35,.10,.74)]
def dinde(x,y):
    q=B.grid((-1.9,-1.4,-.1),(1.9,1.4,1.9),.05); p=q[0]; d=B.ell(p,(0,0,.78),(1.25,.95,.80)); d=B.su(d,B.ell(p,(.1,-.1,1.15),(.80,.62,.45)),.2)
    for s_ in(-1,1): d=B.su(d,B.ell(p,(s_*.95,-.72,.62),(.42,.36,.40)),.12); d=B.su(d,B.cone(p,(s_*1.05,-.86,.62),(s_*1.45,-1.05,.98),.20,.10),.08); d=B.su(d,B.ell(p,(s_*1.12,.25,.80),(.24,.50,.24)),.1)
    v,f=B.mesh(d,q[1],.05); n=.5+.5*np.sin(v[:,0]*6)*np.sin(v[:,1]*7+1); C=lin('#c9762b')*(1-n)[:,None]+lin('#e39a43')*n[:,None]; t_=B.ss1(1.2,1.6,v[:,2])*.6; C=C*(1-t_)[:,None]+lin('#8f4315')*t_[:,None]; o=pose_(B.obj('dinde',v,f,B.mat('d_dinde',vcol=True,rough=.35,spec=.7),186,C),x,y,ZT+.14,.80)
    m=mt('os','#f6ecd6',rough=.6); L=[]; 
    for i in range(5): t=np.linspace(-1.75,1.75,18); L.append((np.c_[(.95-.07*i)*np.sin(t),np.full(18,-.62+i*.30),.34+(.72-.05*i)*np.cos(t)],.075))
    L.append((np.array([(0,-.80,1.08),(0,.70,.88)]),.11)); os_=pose_(tube(L,1,m,'os',187,2),x,y,ZT+.1,.95); j=[pose_(tube([(np.array([(-.6,0,0),(.6,0,0)]),.09),(np.array([(-.68,-.09,0),(-.68,.09,0)]),.13),(np.array([(.68,-.09,0),(.68,.09,0)]),.13)],1,m,'os2',187,2),x+dx,y+dy,ZT+.22,1,rz) for dx,dy,rz in((1.15,-.75,.6),(-1.15,-.85,-.5))]
    pose_(tour('plat',[(0,.06),(1.2,.06),(1.5,.12),(1.72,.25),(1.76,.21),(1.4,0),(0,0)],mt('plat','#cfd6e3',rough=.2,spec=.9),188),x,y,ZT); return [o],[os_]+j
DI,OS=dinde(.1,-3.15)
TABLE=[o for o in bpy.data.objects if o.name.split('.')[0] in('nappe','pan','ass','verre','jus','boug','flam','bol','clem','plat','bg')]
def arr(nom,c,s_,r,col,idx): q=B.grid(tuple(A(*c)-A(*s_)-.4),tuple(A(*c)+A(*s_)+.4),.12); v,f=B.mesh(B.box(q[0],c,s_,r),q[1],.12); return B.obj(nom,v,f,mt(nom,col,rough=.9),idx)
CAN=[arr('cdos',(0,3.2,4.0),(4.6,.55,2.3),.5,'#a4622b',189),arr('cass',(0,.9,1.7),(4.0,2.2,.75),.4,'#b8733a',190),arr('cbg',(-4.6,.8,2.4),(.6,2.3,1.6),.45,'#a4622b',191),arr('cbd',(4.6,.8,2.4),(.6,2.3,1.6),.45,'#a4622b',191)]
# le buffet posé sur le ventre (plans B et Z) : objets construits à l'origine, posés ensuite sur le tissu
def seul(o,k=1.,dz=0.,dx=0.,dy=0.): return (o,Matrix.Translation((dx,dy,dz))@Matrix.Scale(k,4))
def nappe_ventre():
    n=33; V=[];F=[]; 
    for i in range(n):
        for j in range(n): V.append(((i/(n-1)-.5)*2.9,(j/(n-1)-.5)*2.3,0.))
    for i in range(n-1):
        for j in range(n-1): F.append((i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1))
    U=np.array(V); bo=(np.abs(U[:,0])>1.30)|(np.abs(U[:,1])>1.0); C=np.tile(lin('#ba1c2c'),(len(V),1)); C[bo]=lin('#faf0e2'); return B.obj('nventre',V,F,B.mat('d_nventre',vcol=True,rough=.95),192,C)
NV=nappe_ventre()
def petite_buche():
    O=buche(3,0,0); D_=[]
    for o in O: D_.append((o,Matrix.Scale(.62,4)@Matrix.Translation((0,0,-ZT))@o.matrix_world.copy()))
    for o in list(bpy.data.objects):
        if o.name.split('.')[0]=='ass' and abs(o.matrix_world.translation.x)<1e-4 and abs(o.matrix_world.translation.y)<1e-4: D_.append((o,Matrix.Scale(.62,4)))
    return D_
BUF=[('buche',petite_buche(),-.02,-1.42),
 ('bougie',[seul(tour('boug',[(0,0),(.40,0),(.44,.09),(.22,.15),(.18,.2),(.18,1.05),(0,1.05)],bpy.data.materials['d_boug'],165)),seul(tour('flam',[(0,0),(.10,.13),(.08,.28),(0,.50)],bpy.data.materials['d_flam'],166,14),1.,1.08)],-1.0,-1.05),
 ('verre',[seul(tour('verre',[(.24,0),(.28,.04),(.32,.95),(.29,.95),(.25,.1),(0,.1)],mt('verreb','#f59e0b',rough=.1,spec=.9),163))],.98,-1.12),
 ('clem',[seul(tour('clem',[(.30*np.sin(q),-.27*np.cos(q)) for q in np.linspace(0,np.pi,12)],bpy.data.materials['d_clem'],168,18),.86,a_[2],a_[0],a_[1]) for a_ in((-.22,0,.22),(.22,.04,.22),(.01,.02,.57))],.02,-.72)]
BUF_=[o for _,L,_,_ in BUF for o,_ in L]
