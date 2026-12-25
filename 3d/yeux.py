"""Paupières mobiles et regard : un seul système pour tous les persos (garçons, filles, groupes suivants).
Principe : la peau de la tête est percée une fois en forme d'amande. Quand l'oeil se ferme, la peau du haut et du bas GLISSE le long du globe (mêmes sommets, pas de pièce rapportée) : pas de trou, pas de saut.
Chaque perso ne fournit que la forme de ses yeux (REGARDS). Mode d'emploi : BASE-OFFICIELLE.md, « Paupières et regard »."""
import bpy,numpy as np,math
from scipy.ndimage import map_coordinates,gaussian_filter,minimum_filter
from sdf import *
ss1=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def lin(h): c=np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
TOUS=[]                                                                       # persos présents dans la scène (vidé par Scene)
# forme au repos : ex centre, el largeur, hu/hb hauteur au-dessus et au-dessous, tilt coin de la tempe, ir iris, irz hauteur de l'iris ; er, ey, rx : globe
DEF=dict(ex=.372,el=.372,ez=0.,hu=.092,hb=.074,tilt=.030,er=.330,ey=-.815,rx=.100,ir=.104,irz=.012,pointe=0.,encre='#05030a',trait=1.75,monte=.010,blanc='#efe6da',orbite=True,profil=dict(er=.305,rx=.104,ix=.022,tempe=.075))
REGARDS=dict(
    mehdi=dict(ex=.372,el=.374,hu=.094,hb=.072,tilt=.034),                    # amande ouverte, regard franc
    rayan=dict(ex=.372,el=.366,hu=.076,hb=.068,tilt=.018,irz=.004),           # paupière lourde, regard dur
    ancien=dict(ex=.374,el=.388,hu=.082,hb=.058,tilt=-.022,ir=.100),          # allongé, coin qui descend : calme, un peu fatigué
    yanis=dict(ex=.368,el=.372,hu=.088,hb=.056,tilt=.082,ir=.098),            # étiré vers le haut : malin
    karim=dict(ex=.352,el=.350,hu=.098,hb=.084,tilt=.004,ir=.108),            # plus rond et rapproché
    theo=dict(ex=.358,el=.352,hu=.110,hb=.080,tilt=-.012,ir=.102),            # grand ouvert, un peu inquiet
    # groupe 2
    enzo=dict(ex=.366,el=.368,hu=.104,hb=.066,tilt=-.040,ir=.100,irz=.010),   # grands yeux de chien battu : coin qui tombe
    kevin=dict(ex=.350,el=.338,hu=.070,hb=.060,tilt=-.006,ir=.098,irz=.000),  # petits yeux ronds sous une paupière tombante, blasé
    lucas=dict(ex=.376,el=.350,hu=.106,hb=.086,tilt=.016,ir=.110,irz=.006),   # ronds et écartés : curieux, un peu perdu
    moussa=dict(ex=.384,el=.372,hu=.066,hb=.056,tilt=.030,ir=.096,irz=.002),  # étroits, droits : calme qui impose
    jordan=dict(ex=.364,el=.384,hu=.090,hb=.054,tilt=.052,ir=.102,irz=.008),  # longs, rieurs, coin qui remonte
    # groupe 3 (Samira et Aminata : dans leur fiche, clé « visage »)
    sofiane=dict(ex=.362,el=.380,hu=.084,hb=.064,tilt=.010,ir=.104,irz=.006), # allongés, droits : concentré sur le ballon
    ibrahim=dict(ex=.372,el=.374,hu=.080,hb=.066,tilt=-.030,ir=.100,irz=.004),# coin qui descend, doux et fatigué
    nassim=dict(ex=.368,el=.364,hu=.106,hb=.078,tilt=.018,ir=.112,irz=.008),  # grands, ronds, vifs
    # groupe 4 (Fatou, Linh, Chloé : dans leur fiche, clé « visage »)
    wei=dict(ex=.370,el=.376,hu=.074,hb=.060,tilt=.034,ir=.100,irz=.000,trait=1.55),   # amande fine et droite, calme
    mathis=dict(ex=.362,el=.362,hu=.082,hb=.070,tilt=-.004,ir=.104,irz=.002,irc=('#3f6f86','#17303c')),
    figurant=dict(ex=.370,el=.380,hu=.086,hb=.064,tilt=.0,ir=.106,irz=.004,irc=('#4a2c16','#1b0d05')),
    hugo=dict(ex=.364,el=.384,hu=.078,hb=.062,tilt=-.016,ir=.104,irz=.004,irc=('#5f6f3c','#232b14')),    # longs, un peu tombants, vert noisette
    bilal=dict(ex=.374,el=.372,hu=.092,hb=.058,tilt=.066,ir=.106,irz=.008,irc=('#6e4420','#2a1608')),    # en amande, coin qui remonte : vif
    ravi=dict(ex=.378,el=.392,hu=.098,hb=.072,tilt=.006,ir=.110,irz=.004,irc=('#3d2010','#150a05')),     # grands et doux, iris très foncé   # enfoncés, gris bleu
    ines=dict(ex=.390,el=.390,hu=.100,hb=.080,tilt=.045,er=.290,ey=-.800,rx=.060,ir=.106,irz=.012,pointe=1.,encre='#07040c',trait=1.32,monte=.004,orbite=False,profil=None))
def reglages(y): return dict(DEF,**(REGARDS[y] if isinstance(y,str) else y))
def centre(q,sd): return np.array([sd*(q['ex']-q['rx']),q['ey']+q['er'],q['ez']])
def globe(q,sd,x,z,o=0.): c=centre(q,sd); r=q['er']+o; return c[1]-np.sqrt(np.maximum(r*r-(x-c[0])**2-((z-c[2])*.80)**2,1e-4))
def Pu(u): v=np.clip(np.abs(u+.10)/np.where(u<-.10,.90,1.10),0,1); return (1-v**2.3)**.80
def Pl(u): v=np.clip(np.abs(u-.12)/np.where(u<.12,1.12,.88),0,1); return (1-v**2.1)**.85
def bords(q,u,e=None):
    """hauteur du bord de la paupière du haut et du bas. e = dict(A ouverture haut, B ouverture bas, fr froncement, ti inclinaison, gz) ; sans e : repos"""
    e=e or dict(A=1.,B=1.,fr=0.,ti=0.,gz=0.); A=e['A']; b=q['ez']-.012+(q['tilt']+e['ti'])*.5*u; hp,lp=Pu(u),Pl(u); f=1-abs(e['fr'])*((.5-.5*u) if e['fr']>=0 else (.5+.5*u))
    c=b-.55*q['hb']*lp*min(1.,e['B']); H=b+q['hu']*hp*f*max(A,1.); a=min(A,1.); L=b-q['hb']*lp; k=float(ss1(0,.55,A))
    return c+(H-c)*a+e['gz']*.016*hp*a,c+(L-c)*e['B']*k+e['gz']*.010*lp*k
def sculpter(p,d,q,ouvre=True,profil=False):
    """creuse les orbites, pose la peau des paupières sur le globe et perce l'amande"""
    t=0.
    if profil: r=dict(q['profil']); t=r.get('tempe',0.); q=dict(q,**r)
    x,y,z=p[...,0],p[...,1],p[...,2]
    for sd in(-1,1):
        if q['orbite']: d=ss(d,ell(p,(sd*(q['ex']+.015),q['ey']-.165,q['ez']+.005),(.285,.185,.155)),.17); d=ss(d,ell(p,(sd*(q['ex']+.345-.03*(t>0)),q['ey']-.045+t,q['ez']+.01),(.20+t*.4,.165+t*.6,.135+t*.3)),.11)
        c=centre(q,sd); b=np.sqrt((x-c[0])**2+(y-c[1])**2+((z-c[2])*.80)**2)-(q['er']+.020); u=(np.abs(x)-q['ex'])/(q['el']/2); zone=np.maximum(np.maximum(b,(np.abs(u)-1.16)*.2),np.abs(z-q['ez'])*.95-.165); d=su(d,np.maximum(zone,y+.40),.060)
        if ouvre: h,l=bords(q,np.clip(u,-1,1)); g=np.minimum(np.minimum(h-z,z-l),(1-np.abs(u))*.2); g=np.where((x*sd>0)&(y<-.35),g,-1.); d=np.maximum(d,np.minimum(g,.05))
    return d
GX=np.linspace(-1,1,201); GZ=np.linspace(-.48,.60,109)
def carte(f):
    """profondeur de la peau (y) vue de face, au passage exact par zéro"""
    y=np.linspace(-1.3,.0,176,dtype=np.float32); G=np.stack(np.meshgrid(GX.astype(np.float32),y,GZ.astype(np.float32),indexing='ij'),-1); d=f(G); i=np.clip(np.argmax(d<0,1),1,None); I,K=np.meshgrid(range(len(GX)),range(len(GZ)),indexing='ij'); a,b=d[I,i-1,K],d[I,i,K]; Y=y[i-1]+(y[1]-y[0])*np.clip(a/np.maximum(a-b,1e-6),0,1); Y[~(d<0).any(1)]=0.; return Y
def lire(M,x,z): return map_coordinates(M,[(np.asarray(x)+1)/.01,(np.asarray(z)+.48)/.01],order=1,mode='nearest')
# ------------------------------------------------------------------ expression -> paupières (mêmes réglages qu'avant : lu ll ls es, lul lur lll llr, gx gz)
def etat(E,sd,q):
    g=lambda k,v:float(E.get(k,v)); lu=g('lu',.10)+(g('lul',0) if sd<0 else g('lur',0)); ll=g('ll',.02)+(g('lll',0) if sd<0 else g('llr',0)); es=g('es',1.); ls=g('ls',0); w=1+(es-1)*1.2
    A=(1+(.10-lu)*1.2 if lu<=.10 else 1-(lu-.10)*.9 if lu<=.35 else .775*max(0.,1-(lu-.35)/.49))*w; B=(1-(ll-.02)*.8)*w; p=np.clip(g('plisse',0),0,1); A*=1-.50*p; B*=1-.45*p
    A*=1-np.clip(g('clin',0)+(g('clinl',0) if sd<0 else g('clinr',0)),0,1)
    return dict(A=float(np.clip(A,0,1.42)),B=float(np.clip(B,.15,1.30)),fr=float(np.clip(ls*1.3,-.7,.7)),ti=ls*.045,gx=float(np.clip(g('gx',0),-1.15,1.15)),gz=float(np.clip(g('gz',0),-1.15,1.15)))
class Yeux:
    def __init__(s,g,face,ch,n,I,sk,q,surface):
        """g = globals() de persos.py ; surface(p) = tête nue (sans nez) avant les paupières"""
        s.g,s.face,s.q,s.sk=g,face,q,sk; s.k=0.; s.M0=carte(lambda p:sculpter(p,surface(p),q,False)); s.dM=None
        if q['profil']: s.dM=gaussian_filter(np.clip(carte(lambda p:sculpter(p,surface(p),q,False,True))-s.M0,-.02,.16),.8)*ss1(.93,.80,np.abs(GX))[:,None]
        v=face.v0; x,y,z=v.T; s.i=np.where((y<-.30)&(np.abs(x)<.95)&(z>-.46)&(z<.56))[0]; s.x,s.z=x[s.i],z[s.i]; s.sd=np.sign(s.x); s.u=(np.abs(s.x)-q['ex'])/(q['el']/2); s.S0=lire(s.M0,s.x,s.z); h,l=bords(q,np.clip(s.u,-1,1)); s.h0,s.l0=h,l; s.haut=s.z>=(h+l)/2
        s.lat=ss1(1.45,1.0,np.abs(s.u)); s.fh=1-ss1(0,.25,s.z-h); s.fl=1-ss1(0,.21,l-s.z); obj,plat=g['obj'],s.plat; s.o={}; N3=lambda k:np.zeros((k,3))
        s.nu,s.nz=61,37; s.nr,s.na=14,44; na,nr=s.na,s.nr; Fi=[((i-1)*na+j,(i-1)*na+(j+1)%na,i*na+(j+1)%na,i*na+j) for i in range(1,nr) for j in range(na)]+[(nr*na,(j+1)%na,j) for j in range(na)]; Fr=[(na,(j+1)%na,j) for j in range(na)]; P=[]
        ink=lin(q['encre']); s.nl=[32,20,22]+([6,6] if q['pointe']>.6 else []); s.M=6; Ft=[];k=0;Ct=[]
        for m,c in zip(s.nl,[ink,sk*np.array([.30,.20,.20]),sk*np.array([.42,.30,.30]),ink,ink]): Ft+=[tuple(i+k for i in f) for f in g['tube_faces'](m,s.M)]; k+=m*s.M; Ct.append(np.tile(c,(m*s.M,1)))
        for sd in(-1,1): s.o[sd]=dict(oeil=plat(n+'oeil',N3(s.nu*s.nz),g['grid_faces'](s.nu,s.nz),np.ones((s.nu*s.nz,3)),I),iris=plat(n+'irisf',N3(nr*na+1),Fi,np.ones((nr*na+1,3)),I),r1=plat(n+'reflet',N3(na+1),Fr,np.full((na+1,3),1.6),I),r2=plat(n+'reflet',N3(na+1),Fr,np.full((na+1,3),.7),I),cils=plat(n+'paup',N3(k),Ft,np.vstack(Ct),I)); P+=list(s.o[sd].values())
        s.parts=P; TOUS.append(ch)
    def plat(s,n,V,F,C,I):
        """couleur pure (émission) : reste nette sous les trames"""
        m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=0; b.inputs['Roughness'].default_value=1; a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; nt.links.new(a.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.; ao=nt.nodes.new('ShaderNodeOutputAOV'); ao.aov_name='cou'; ao.inputs['Value'].default_value=1; return s.g['obj'](n,V,F,m,I,np.asarray(C))
    def peau(s,x,z): return lire(s.M0,x,z)+(s.k*lire(s.dM,x,z) if s.k>0 and s.dM is not None else 0.)
    def qk(s):
        if s.k<=0 or not s.q['profil']: return dict(s.q,ix=0.)
        p=s.q['profil']; return dict(s.q,er=s.q['er']*(1-s.k)+p['er']*s.k,rx=s.q['rx']*(1-s.k)+p['rx']*s.k,ix=p['ix']*s.k)
    def deplace(s,E):
        """glissement de la peau des paupières ; renvoie le déplacement de tous les sommets de la tête"""
        D=np.zeros_like(s.face.v0); dz=np.zeros(len(s.i))
        for sd in(-1,1):
            m=s.sd==sd; e=etat(E,sd,s.q); u=np.clip(s.u[m],-1,1); h,l=bords(s.q,u,e); r=1-min(1.,e['A']); h=h-.012*r*Pu(u); l=l+.008*r*Pl(u); dz[m]=np.where(s.haut[m],(h-s.h0[m])*s.fh[m],(l-s.l0[m])*s.fl[m])*s.lat[m]
        D[s.i,2]=dz; D[s.i,1]=s.peau(s.x,s.z+dz)-s.S0; return D
    def pose(s,E):
        q=s.qk(); setv=s.g['setv']; sweep=s.g['sweep']; nu,nz,nr,na=s.nu,s.nz,s.nr,s.na
        for sd in(-1,1):
            e=etat(E,sd,s.q); O=s.o[sd]; bh=lambda u:bords(q,u,e); r_=1-min(1.,e['A'])
            U,Z=np.meshgrid(np.linspace(-1.05,1.05,nu),np.linspace(q['ez']-.140,q['ez']+.165,nz),indexing='ij'); U,Z=U.ravel(),Z.ravel(); X=sd*(q['ex']+U*q['el']/2); setv(O['oeil'],np.stack([X,globe(q,sd,X,Z),Z],-1)); h,_=bh(np.clip(U,-1,1)); s.teinte(O['oeil'],np.tile(lin(q['blanc'])*.62,(len(U),1))*(1-.42*ss1(.055,-.005,h-Z)-.18*ss1(.72,1.,np.abs(U)))[:,None])
            r=(np.arange(nr)+1)/nr; a=np.arange(na)/na*2*np.pi; R,T=[w.ravel() for w in np.meshgrid(r,a,indexing='ij')]; x0=sd*(q['ex']-.012+q['ix'])+e['gx']*.066; z0=q['ez']+q['irz']+e['gz']*.052; X=np.r_[x0+R*np.cos(T)*q['ir']*.97,x0]; Z=np.r_[z0+R*np.sin(T)*q['ir'],z0]; X=np.clip(X,sd*q['ex']-q['el']*.50,sd*q['ex']+q['el']*.50); Z=np.clip(Z,q['ez']-.135,q['ez']+.160); u=np.clip((np.abs(X)-q['ex'])/(q['el']/2),-1,1); h,_=bh(u); setv(O['iris'],np.stack([X,globe(q,sd,X,Z,.004),Z],-1))
            R=np.r_[R,0]; k=ss1(.42,.52,R)[:,None]; b=ss1(.78,.96,R)[:,None]; C=lin('#080405')*(1-k)+lin(q.get('irc',('#52290f',))[0])*k; C=C*(1-b)+lin(q.get('irc',('','#1e0d06'))[1])*b; C*=(1-.45*ss1(.05,-.01,h-Z))[:,None]; C*=(1+.55*np.clip(-np.r_[(np.sin(T)*R[:-1]),0],0,1)*k[:,0])[:,None]; s.teinte(O['iris'],C)
            for nm,dx,dy,rr in(('r1',.036,.040,.027),('r2',-.040,-.045,.012)): X=x0-e['gx']*.008+dx+rr*np.r_[np.cos(a),0]; Z=z0-e['gz']*.006+dy+rr*1.1*np.r_[np.sin(a),0]; setv(O[nm],np.stack([X,globe(q,sd,X,Z,.008),Z],-1))
            # traits : bord du haut, bord du bas, pli de la paupière, petites pointes (filles)
            L=lambda u,z,o:(lambda x:np.stack([x,globe(q,sd,x,z,o),z],-1))(sd*(q['ex']+u*q['el']/2)); V=[]; f_=q['pointe']; ref=(0,-1,0)
            t=np.linspace(-1,1,30); w=L(t,bh(t)[0]+.004+q['monte']*(1-.6*r_),.024); w=np.vstack([w,w[-1]+np.array([sd*.022,.012,.016-.020*r_])*f_,w[-1]+np.array([sd*.046,.030,.036-.050*r_])*f_]); w[:-2,1]=np.minimum(w[:-2,1],s.peau(w[:-2,0],w[:-2,2]+.012)-.004); w[-2:,1]=np.minimum(w[-2:,1],s.peau(w[-2:,0],w[-2:,2])-.003); r=np.interp(np.arange(32),[0,8,20,28,31],[.005,.0135,.0200,.0190,.003])*q['trait']; V.append(sweep(w,r*.55,r,s.M,ref))
            t=np.linspace(-.55,.97,20); w=L(t,bh(t)[1]-.004-.004*r_,0.); w[:,1]=np.minimum(w[:,1],s.peau(w[:,0],w[:,2]-.010)-.003); r=np.interp(t,[-.55,.3,.97],[.0015,.0045,.0065]); V.append(sweep(w,r*.55,r,s.M,ref))
            t=np.linspace(-.80,.98,22); w=L(t,bh(t)[0]*.42+bords(q,t)[0]*.58+.030+.016*(1-t*t),0.); w[:,1]=np.minimum(w[:,1],s.peau(w[:,0],w[:,2]))-.006; r=.0052*np.sin(np.linspace(.12,1,22)*np.pi*.93)**.6+.001; V.append(sweep(w,r*.55,r,s.M,ref))
            if f_>.6:
                for j,u_ in enumerate((.66,.84)): t=np.array([u_]); b=L(t,bh(t)[0]+.008,.026)[0]; f=np.linspace(0,1,6); w=b+np.outer(f,[sd*(.018+.014*j),-.012,.026-.040*r_])+np.outer(f**2,[sd*.010,0,.012-.016*r_]); r=.0075*(1-.85*f); V.append(sweep(w,r*.55,r,s.M,ref))
            setv(O['cils'],np.vstack(V))
    def teinte(s,o,C): c=np.ones((len(C),4),np.float32); c[:,:3]=C; o.data.color_attributes['Col'].data.foreach_set('color',c.ravel())
# ------------------------------------------------------------------ sourcils levés : toujours devant les cheveux
class Meches:
    """profondeur des cheveux devant le front, pour passer les sourcils levés devant"""
    def __init__(s,objs):
        from mathutils.bvhtree import BVHTree
        s.x=np.linspace(-.85,.85,86); s.z=np.linspace(.10,.80,36); Y=np.full((86,36),9.)
        for o in objs:
            v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); T=BVHTree.FromPolygons(v.reshape(-1,3).tolist(),[tuple(p.vertices) for p in o.data.polygons])
            for i,a in enumerate(s.x):
                for j,b in enumerate(s.z):
                    c=T.ray_cast((a,-3.,b),(0,1,0),2.95)[0]
                    if c is not None: Y[i,j]=min(Y[i,j],c.y)
        s.Y=Y
    def devant(s,o,E,n=8):
        w=float(ss1(.025,.075,max(E.get('bi',0),E.get('bo',0))))
        if w<=0: return
        v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); c=v.reshape(-1,n,3).mean(1); i=(c[:,0]+.85)/.02; j=(c[:,2]-.10)/.02; m=minimum_filter(s.Y,(5,5)); d=np.minimum(0,map_coordinates(np.minimum(m,0),[i,j],order=1,mode='nearest')-.055-c[:,1]); d=np.convolve(np.pad(d,2,'edge'),np.ones(5)/5,'valid'); v[:,1]+=np.repeat(d*w,n); o.data.vertices.foreach_set('co',v.ravel()); o.data.update()
# ------------------------------------------------------------------ outils d'animation
def clin(k,debut,duree=4):
    """valeur de « clin » au dessin k : ferme vite, rouvre plus doucement (4 dessins = 1/3 s à 12 dessins par seconde)"""
    x=(k-debut)/duree
    return 0. if x<=0 or x>=1 else float(ss1(0,.38,x)) if x<.45 else float(1-ss1(.50,1.,x))
def camera(cam):
    """à chaque image, avant le calcul (fait par Scene.render) : de profil, l'oeil se tourne un peu pour que l'iris reste lisible"""
    P=np.array(cam.matrix_world)[:3,3]
    for ch in TOUS:
        if getattr(ch,'on',True) and hasattr(ch,'HD'): ch.yeux_camera(P); cote_cache(ch,P)
def cote_cache(ch,P):
    """mèche de tempe et branche de lunettes marquées o['cote']=-1 ou 1 : cachées quand elles sont derrière le visage, sinon des miettes d'encre dépassent au bord de la joue"""
    for o in ch.face.parts:
        c=o.get('cote')
        if not c: continue
        M=np.array(o.matrix_world); d=P-M[:3,3]; n=M[:3,0]*c-.35*M[:3,1]; k=n@d/np.linalg.norm(n)/np.linalg.norm(d); cache=k<-.08
        if cache and not o.hide_render: o.hide_render=True; o['cache_cote']=1
        elif not cache and o.get('cache_cote'): o.hide_render=False; o['cache_cote']=0
