"""Visage féminin FootZone, refait de zéro le 22/12 (le précédent, v2/femme.py, est refusé). Corps, cheveux, tissus et style viennent de ../v2.
Repère de tête : -y devant, z haut. Yeux à mi-hauteur (z=0), une largeur d'oeil entre les deux, dans de vraies orbites ; paupières et globe sont des surfaces presque plates, jamais bombées."""
import os,sys
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(os.path.dirname(ICI),'v2'))
import moteur; from moteur import *
from scipy.interpolate import PchipInterpolator
from scipy.sparse import coo_matrix,diags
from scipy.ndimage import map_coordinates
ell,cone,su,ss,ss1,lin=B.ell,B.cone,B.su,B.ss,B.ss1,B.lin
DEF=dict(
    # profil du milieu (z -> y), sans nez ni lèvres ; demi-largeur ; arrière de la mâchoire
    pz=(-1.15,-1.10,-.97,-.83,-.70,-.55,-.42,-.20,.03,.22,.45),py=(-.62,-.770,-.884,-.862,-.905,-.912,-.905,-.890,-.900,-.950,-.940),
    wz=(-1.15,-1.10,-1.0,-.85,-.66,-.42,-.20,.0,.30),wx=(.05,.200,.365,.535,.680,.800,.850,.885,.900),
    bz=(-1.15,-1.0,-.85,-.66,-.42,0.,.3),by=(-.56,-.36,-.16,.06,.24,.45,.5),
    joue=(.46,-.60,-.36,.27,.24,.22),menton=(0.,-.784,-1.035,.140,.105,.105),
    ex=.390,el=.390,ez=0.,hu=.100,hb=.080,tilt=.045,er=.290,ey=-.800,rx=.060,ir=.106,irz=.012,
    nez=dict(p=0.,l=0.,w=1.,r=1.,c=.014,dos=1.05),
    lz=-.655,lw=.185,lh=.054,lb=.064,lp=1.,sourire=.014,teinte=.64,
    bz0=.235,barc=.055,bfin=.215,bep=.027,bx=(.185,.66),oreille=.80,taches=0,grain_b=0)
def pch(z,a,b): return PchipInterpolator(np.array(a),np.array(b))(np.clip(z,a[0],a[-1])).astype(np.float32)
class Oeil:
    """ouverture en amande : u de -1 (coin du nez) à 1 (coin de la tempe)"""
    def __init__(s,q,sd): s.q,s.sd=q,sd; s.c=np.array([sd*(q['ex']-q['rx']),q['ey']+q['er'],q['ez']])
    def u(s,x): return (np.abs(x)-s.q['ex'])/(s.q['el']/2)
    def base(s,u): return s.q['ez']-.012+s.q['tilt']*.5*u
    def haut(s,u): v=np.clip(np.abs(u+.10)/np.where(u<-.10,.90,1.10),0,1); return s.base(u)+s.q['hu']*(1-v**2.3)**.80
    def bas(s,u): v=np.clip(np.abs(u-.12)/np.where(u<.12,1.12,.88),0,1); return s.base(u)-s.q['hb']*(1-v**2.1)**.85
    def y(s,x,z,o=0.): r=s.q['er']+o; return s.c[1]-np.sqrt(np.maximum(r*r-(x-s.c[0])**2-((z-s.c[2])*.80)**2,1e-4))
    def ligne(s,u,f,o): x=s.sd*(s.q['ex']+u*s.q['el']/2); z=f(u); return np.stack([x,s.y(x,z,o),z],-1)
def tete(p,q,yeux=True):
    x,y,z=p[...,0],p[...,1],p[...,2]; ax=np.sqrt(x*x+1e-4)
    d=ell(p,(0,.06,.12),(.95,1.02,1.03)); w=pch(z,q['wz'],q['wx']); yf=pch(z,q['pz'],q['py']); yb=pch(z,q['bz'],q['by']); yc,ry=(yf+yb)/2,(yb-yf)/2; n=2.35; y=y-np.minimum(1.25*ax**2,.045)*np.exp(-((z+.70)/.36)**2)      # la bouche suit l'arrondi des dents
    f=(((ax/w)**n+(np.abs(y-yc)/ry)**n)**(1/n)-1)*np.minimum(w,ry)*.92; f=B.smax(f,(-1.16-z)*.9,.15); f=B.smax(f,z-.42,.22); d=su(d,f,.12)
    a=q['joue']; m=q['menton']; d=su(d,su(ell(p,(a[0],a[1],a[2]),a[3:]),ell(p,(-a[0],a[1],a[2]),a[3:]),.01),.16); d=su(d,ell(p,m[:3],m[3:]),.10)
    for sd in(-1,1): d=ss(d,ell(p,(sd*(q['ex']+.015),q['ey']-.165,q['ez']+.005),(.285,.185,.155)),.17); d=ss(d,ell(p,(sd*(q['ex']+.345),q['ey']-.045,q['ez']+.01),(.20,.165,.135)),.11)       # orbite, puis rebord de la tempe en retrait
    return d
def paupieres(p,d,q,ouvre=True):
    for sd in(-1,1):
        o=Oeil(q,sd); r=np.stack([(p[...,0]-o.c[0]),(p[...,1]-o.c[1]),(p[...,2]-o.c[2])*.80],-1); b=np.linalg.norm(r,axis=-1)-(q['er']+.020); x,z=p[...,0],p[...,2]; u=o.u(x)
        zone=np.maximum(np.maximum(b,(np.abs(u)-1.16)*.2),np.abs(z-q['ez'])*.95-.165); d=su(d,np.maximum(zone,p[...,1]+.40),.060)
        if ouvre: uu=np.clip(u,-1,1); g=np.minimum(o.haut(uu)-z,z-o.bas(uu)); g=np.minimum(g,(1-np.abs(u))*.2); g=np.where((x*sd>0)&(p[...,1]<-.35),g,-1.); d=np.maximum(d,np.minimum(g,.05))
    return d
def nez(p,q):
    k=q['nez']; P=[(-.865,.115,.052),(-.893+k['c'],-.03,.047),(-.952+k['c']-k['p']*.5,-.155-k['l']*.5,.050)]; tip=(-1.030-k['p'],-.268-k['l']); no=None
    for a,b in zip(P[:-1],P[1:]): t=cone(p,(0,a[0],a[1]),(0,b[0],b[1]),a[2]*k['dos'],b[2]*k['dos']); no=t if no is None else su(no,t,.05)
    no=su(no,cone(p,(0,*P[-1][:2]),(0,*tip),P[-1][2]*k['dos'],.068*k['r']),.05); no=su(no,cone(p,(0,tip[0]+.03,tip[1]-.050),(0,-.915,tip[1]-.115),.034,.040),.03)
    for sd in(-1,1): no=su(no,ell(p,(sd*.045*k['w'],tip[0]+.075,tip[1]+.010),(.055,.085,.070)),.05)
    for sd in(-1,1): no=su(no,ell(p,(sd*.082*k['w'],tip[0]+.085,tip[1]-.052),(.052*(.4+.6*k['w']),.082,.052)),.050)
    return no
def levres(p,d,q):
    """volume très discret : quelques centièmes devant la peau"""
    z0=q['lz']; h=.030*q['lp']; yl=float(pch(np.array([z0]),q['pz'],q['py'])[0])
    for sd in(-1,1): d=su(d,ell(p,(sd*.055,yl+.045-h,z0+.036),(.105,.052,q['lh']*.80)),.045); d=su(d,ell(p,(sd*.045,yl+.047-h,z0-.045),(.100,.052,q['lb']*.80)),.045)
    return d
class FaceF(B.Face):
    def __init__(s,ch,n,I,sk,hc,rng):
        s.ch=ch; c=ch.c; s.sk=sk; q=s.q=dict(DEF,**c['visage']); s.TT=np.array(c.get('tete',(1,1,1)),float); s.OT=B.OT+B.A(0,0,c.get('cou_z',0.)); P=[]
        gx=np.arange(-1,1.0001,.02); gz=np.arange(-1.4,1.0001,.02); y=np.linspace(-1.5,.2,300,dtype=np.float32); G=np.stack(np.meshgrid(gx,y,gz,indexing='ij'),-1).astype(np.float32); d=levres(G,paupieres(G,tete(G,q),q,False),q); i=np.argmax(d<0,1); s.Y=y[i]; s.Y[~(d<0).any(1)]=0
        p,lo,h=B.grid((-1.25,-1.30,-2.52),(1.25,1.30,1.32),.018); d=tete(p,q); x_=p[...,0]; oq=q['oreille']
        for sd in(-1,1):
            e=ell(p,(sd*(.945+.02*oq),.10,-.06),(.115*oq,.215*oq,.270*oq)); e=su(e,ell(p,(sd*.955,.055,-.06-.235*oq),(.075*oq,.095*oq,.085*oq)),.06); e=ss(e,ell(p,(sd*(.955+.125*oq),.095,-.04),(.075*oq,.140*oq,.185*oq)),.045); d=su(d,e,.055)
        dore=d; d=levres(p,d,q); d=su(d,nez(p,q),.050-.025*ss1(-.24,-.36,p[...,2])); d=paupieres(p,d,q)
        dn=B.cou_sdf(p*np.float32(B.HS*s.TT)+s.OT.astype(np.float32),c.get('cou',.235),c.get('coup',.27))/B.HS; k=.05+.33*ss1(-.05,.45,p[...,1]); dh=d; d=su(dh,dn,k)
        v,f=B.mesh(d,lo,h); x,y,z=v.T; ix=((v-lo)/h).T; a=map_coordinates(dn,ix,order=1)-map_coordinates(dh,ix,order=1); s.wt=ss1(-.10,.12,a); masque=ss1(-.02,.02,a)
        ed=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,3]],f[:,[3,0]]]); G=coo_matrix((np.ones(2*len(ed)),(np.r_[ed[:,0],ed[:,1]],np.r_[ed[:,1],ed[:,0]])),(len(v),)*2).tocsr(); G.data[:]=1; G=diags(1/np.maximum(np.asarray(G.sum(1)).ravel(),1))@G
        for _ in range(60): s.wt=.4*s.wt+.6*(G@s.wt)
        bas=B.smax((y-.20)*.95,(-1.14+(.36)*np.clip((y+.66)/.72,0,1.25)**1.25-z)*.95,.30); net=ss1(.055,.015,bas); m2=masque.copy()
        for _ in range(50): m2=.4*m2+.6*(G@m2)
        t=np.maximum(ss1(-.80,-.60,z),ss1(.24,.42,y)); masque=net*(1-t)+m2*t; s.wt[(z>-.55)|((y<-.42)&(z>-1.25))]=1; s.rest=v*B.HS*s.TT+s.OT; s.wc=ss1(8.62,8.22,s.rest[:,2])*(1-s.wt)
        for _ in range(10): v=v+.5*((G@v)-v)*(~((np.abs(np.abs(x)-q['ex'])<.26)&(np.abs(z)<.2)&(y<-.4)))[:,None]
        w4=v[f]; fn=np.cross(w4[:,2]-w4[:,0],w4[:,3]-w4[:,1]); nz0=np.zeros((len(v),3)); [np.add.at(nz0,f[:,k_],fn) for k_ in range(4)]; nz0=nz0[:,2]/(np.linalg.norm(nz0,axis=1)+1e-9)
        # ---- couleurs
        col=np.tile(sk,(len(v),1)); ax=np.abs(x)
        def mix(m,cc): m=np.clip(m,0,1)[:,None]; col[:]=col*(1-m)+np.asarray(cc)*m
        mix(c.get('blush',.3)*.75*np.exp(-((ax-.50)**2/.035+(z+.34)**2/.022))*(y<-.3),lin('#c2452d')); mix(.22*np.exp(-((x/.10)**2+((z+.30)/.09)**2))*(y<-.98),lin('#b4492f'))
        o=Oeil(q,1); u=(ax-q['ex'])/(q['el']/2); mix(.05*np.exp(-((u/1.05)**4+((z-q['ez']-.10)/.085)**2))*(y<-.5),sk*np.array([.50,.40,.42]))            # creux de l'orbite, doux
        yl=z-q['lz']-q['sourire']*(ax/q['lw'])**2; t=np.clip(ax/q['lw'],0,1.2); hau=q['lh']*np.clip(1-t**1.9,0,1)**.8*(1-.20*np.exp(-(x/.030)**2)); ba=q['lb']*np.clip(1-t**2.2,0,1)**.8; lip=ss1(-.006,.012,np.minimum(hau-yl,yl+ba))*(ax<q['lw'])*(y<-.72); LP=sk*(1-q['teinte'])+lin(c['lip'])*q['teinte']; mix(lip*(yl>0),LP*.88); mix(lip*(yl<=0),LP)
        for sd in(-1,1): mix(.80*(nz0<-.35)*ss1(1.25,.7,((x-sd*.042*q['nez']['w'])/.026)**2+((z+.366+q['nez']['l'])/.016)**2+((y+1.0+q['nez']['p'])/.055)**2),sk*.22)      # narines
        if q['taches']:
            r=np.random.default_rng(4)
            for _ in range(q['taches']): a_,b_=r.uniform(-.56,.56),r.normal(-.225,.055); mix(.60*ss1(1.3,.5,((x-a_)**2+(z-b_)**2)/r.uniform(.010,.017)**2)*(y<-.55),sk*np.array([.50,.36,.28]))
        if q['grain_b']: mix(.9*ss1(1.3,.6,((x-.235)**2+(z+.545)**2)/.015**2)*(y<-.6),sk*.20)
        dens=moteur.DENSITE(x,y,z,c,G); mix(dens,hc*.8); o_=ss1(-1.62,-1.24,z)*ss1(.12,-.30,y)*(1-masque); nz=np.zeros((len(v),3)); w4=v[f]; fn=np.cross(w4[:,2]-w4[:,0],w4[:,3]-w4[:,1]); [np.add.at(nz,f[:,k_],fn) for k_ in range(4)]; nz/=np.linalg.norm(nz,axis=1)[:,None]+1e-9
        col*=1-np.maximum(.45*o_,.40*ss1(-.55,-.92,nz[:,2])*ss1(.05,-.35,y)*(z<-.9)*masque)[:,None]; bord=1-(1-masque)*(1-ss1(.10,.48,ax)*ss1(-1.85,-1.40,z))
        s.v0=v.astype(float); s.local=s.v0; s.head=B.obj(n+'head',v,f,ch.mskin,I+1,np.c_[col,bord]); P.append(s.head)
        s.yeux(P,n,I,sk,hc,c); s.bouche(P,n,I,sk); s.oreilles(P,n,I,sk,p,dore,lo,h,oq)
        s.blanc={}; s.montre_blanc=False; s.HM={}; P+=B.COIFFES[c['hair']](s,ch,n,I,rng,c); s.parts=P
    # couleur pure (émission) : le blanc, l'iris et les traits fins restent propres sous les trames
    def plat(s,n,V,F,C,I,k=1.):
        m=B.bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=0; b.inputs['Roughness'].default_value=1; a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; nt.links.new(a.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=k; ao=nt.nodes.new('ShaderNodeOutputAOV'); ao.aov_name='cou'; ao.inputs['Value'].default_value=1
        return B.obj(n,V,F,m,I,np.asarray(C))
    def trait(s,n,L,I,ref=(0,-1,0),M=6):
        """L=[(points, rayon, couleur)]"""
        V=[];F=[];C=[];k=0
        for P,r,c in L: v=B.sweep(P,r*.55,r,M,ref); V.append(v); F+=[tuple(i+k for i in g) for g in B.tube_faces(len(P),M)]; k+=len(v); C.append(np.tile(c,(len(v),1)))
        return s.plat(n,np.vstack(V),F,np.vstack(C),I)
    def yeux(s,P,n,I,sk,hc,c):
        q=s.q; E=1.0; ink=lin('#2a1618')
        for sd in(-1,1):
            o=Oeil(q,sd); nu,nz=61,31; U,T=np.meshgrid(np.linspace(-1.08,1.08,nu),np.linspace(0,1,nz),indexing='ij'); uu=np.clip(U,-1,1); zh,zb=o.haut(uu)+.018,o.bas(uu)-.018; Z=zb+(zh-zb)*T; X=sd*(q['ex']+U*q['el']/2); V=np.stack([X,o.y(X,Z,0.),Z],-1).reshape(-1,3)
            bl=np.tile(lin(c.get('blanc','#efe6da'))*.62,(len(V),1)); omb=ss1(.055,-.005,(o.haut(uu)-Z).ravel()); coin=ss1(.72,1.0,np.abs(U).ravel()); bl*=(1-.42*omb-.18*coin)[:,None]; P.append(s.plat(n+'oeil',V,B.grid_faces(nu,nz),bl,I))
            nr,na=14,44; r=(np.arange(nr)+1)/nr; a=np.arange(na)/na*2*np.pi; R_,A_=np.meshgrid(r,a,indexing='ij'); x0=sd*(q['ex']-.012); z0=q['ez']+q['irz']; X=np.r_[(x0+R_*np.cos(A_)*q['ir']*.97).ravel(),x0]; Z=np.r_[(z0+R_*np.sin(A_)*q['ir']).ravel(),z0]; ui=np.clip(o.u(X),-1,1); Z=np.clip(Z,o.bas(ui)-.012,o.haut(ui)+.012); V=np.stack([X,o.y(X,Z,.004),Z],-1); R=np.r_[R_.ravel(),0]
            br,fo=lin('#52290f'),lin('#1e0d06'); k=ss1(.42,.52,R)[:,None]; b=ss1(.78,.96,R)[:,None]; C=lin('#080405')*(1-k)+br*k; C=C*(1-b)+fo*b; C*=(1-.45*ss1(.05,-.01,(o.haut(ui)-Z)))[:,None]; C*=(1+.55*np.clip(-(np.r_[(R_*np.sin(A_)).ravel(),0]),0,1)*k[:,0])[:,None]; F=[((i-1)*na+j,(i-1)*na+(j+1)%na,i*na+(j+1)%na,i*na+j) for i in range(1,nr) for j in range(na)]+[(nr*na,(j+1)%na,j) for j in range(na)]; P.append(s.plat(n+'iris',V,F,C,I))
            for (dx,dz,rr,kk) in((.036,.040,.027,1.6),(-.040,-.045,.012,.7)): X=x0+dx+rr*np.r_[np.cos(a),0]; Z=z0+dz+rr*1.1*np.r_[np.sin(a),0]; P.append(s.plat(n+'reflet',np.stack([X,o.y(X,Z,.008),Z],-1),[(na,(j+1)%na,j) for j in range(na)],np.tile([kk]*3,(na+1,1)),I))
            # trait de cils du haut : fin au coin du nez, plus épais vers la tempe, petite pointe ; trait du bas à peine marqué ; pli de paupière
            t=np.linspace(-1.0,1.0,30); L=o.ligne(t,lambda u:o.haut(u)+.004,.024); e=L[-1]; L=np.vstack([L,e+[sd*.022,.012,.016],e+[sd*.046,.030,.036]]); L[:-2,1]=np.minimum(L[:-2,1],s.S(L[:-2,0],L[:-2,2]+.012)-.004); L[-2:,1]=np.minimum(L[-2:,1],s.S(L[-2:,0],L[-2:,2])-.003); r=np.interp(np.arange(32),[0,8,20,28,31],[.005,.0135,.0200,.0190,.003])*c.get('cil',1.); K=[(L,r,ink)]
            t=np.linspace(-.55,.97,20); w=o.ligne(t,lambda u:o.bas(u)-.004,.0); w[:,1]=np.minimum(w[:,1],s.S(w[:,0],w[:,2]-.010)-.003); K.append((w,np.interp(t,[-.55,.3,.97],[.0015,.0045,.0065]),sk*np.array([.30,.20,.20])))
            t=np.linspace(-.80,.98,22); w=o.ligne(t,lambda u:o.haut(u)+.030+.016*(1-u*u),.0); w[:,1]=np.minimum(w[:,1],s.S(w[:,0],w[:,2]))-.006; K.append((w,.0052*np.sin(np.linspace(.12,1,22)*np.pi*.93)**.6+.001,sk*np.array([.42,.30,.30])))
            for j,uu_ in enumerate((.66,.84)): b=o.ligne(np.array([uu_]),lambda u:o.haut(u)+.008,.026)[0]; f=np.linspace(0,1,6); K.append((b+np.outer(f,[sd*(.018+.014*j),-.012,.026])+np.outer(f**2,[sd*.010,0,.012]),.0075*(1-.85*f),ink))
            P.append(s.trait(n+'cils',K,I))
            u=np.linspace(0,1,24); xb=q['bx'][0]+(q['bx'][1]-q['bx'][0])*u; zb=q['ez']+q['bz0']+(q['bfin']-q['bz0'])*u+q['barc']*np.sin(np.clip(u*1.0,0,1)**1.25*np.pi); r=q['bep']*np.interp(u,[0,.12,.45,.75,1],[.50,.92,1,.72,.12]); X=sd*xb; b=np.stack([X,s.S(X,zb)-.006,zb],-1); P.append(s.trait(n+'sourcil',[(b,r,hc*1.15+.004)],I,M=10))
    def bouche(s,P,n,I,sk):
        q=s.q; t=np.linspace(-1,1,41); x=t*q['lw']*1.0; z=q['lz']+q['sourire']*np.abs(t)**2-.006*np.exp(-(t/.18)**2)+.004*np.exp(-((np.abs(t)-.35)/.2)**2); r=.0068*(1-np.abs(t)**2.6)**.7+.0012; P.append(s.trait(n+'trait',[(np.stack([x,s.S(x,z)-.004,z],-1),r,sk*np.array([.24,.13,.13]))],I))
    def oreilles(s,P,n,I,sk,p,d,lo,h,oq):
        X=1.22-np.arange(0,.55,.004); sx=lambda sd,a,b:np.array([sd*X[int(np.argmax(map_coordinates(d,[(sd*X-lo[0])/h,np.full(len(X),(y-lo[1])/h),np.full(len(X),(z-lo[2])/h)],order=1)<0))] for y,z in zip(a,b)]); K=[]
        for sd in(-1,1):
            t=np.linspace(-.5,3.8,24); A_=[(.10+.148*oq*np.cos(t),-.055+.205*oq*np.sin(t),.0085)]; t=np.linspace(0,1,12); A_.append((.10+oq*(.055+.05*np.sin(t*3)),-.09+oq*(.13-.27*t),.0065))
            for a,b,r in A_: K.append((np.stack([sx(sd,a,b)+sd*.003,a,b],-1),r*np.clip(np.sin(np.linspace(0,1,len(a))*np.pi)*2.2,.15,1),sk*np.array([.34,.22,.22])))
        P.append(s.trait(n+'relief',K,I,ref=(1,.1,.1)))
    def pose(s,E): pass
_F0=B.Face
B.Face=lambda ch,*a:(FaceF if 'visage' in ch.c else _F0)(ch,*a)
