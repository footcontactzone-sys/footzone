"""Visage féminin FootZone, refait de zéro le 22/12 (le précédent, v2/femme.py, est refusé). Corps, cheveux, tissus et style viennent de ../v2.
Repère de tête : -y devant, z haut. Yeux à mi-hauteur (z=0), une largeur d'oeil entre les deux, dans de vraies orbites ; paupières et globe sont des surfaces presque plates, jamais bombées."""
import os,sys
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(os.path.dirname(ICI),'v2'))
import moteur,coiffures; from moteur import *
import cheveux; cheveux.B=B; B.COIFFES['queue_ines']=cheveux.queue_ines
from scipy.interpolate import PchipInterpolator
from scipy.sparse import coo_matrix,diags
from scipy.ndimage import map_coordinates
ell,cone,su,ss,ss1,lin=B.ell,B.cone,B.su,B.ss,B.ss1,B.lin
DEF=dict(
    # profil du milieu (z -> y), sans nez ni lèvres ; demi-largeur ; arrière de la mâchoire
    pz=(-1.15,-1.10,-.97,-.83,-.70,-.55,-.42,-.20,.03,.22,.45),py=(-.60,-.752,-.868,-.858,-.905,-.912,-.905,-.890,-.900,-.950,-.940),
    wz=(-1.15,-1.10,-1.0,-.85,-.66,-.42,-.20,.0,.30),wx=(.10,.305,.465,.606,.724,.814,.854,.885,.900),
    bz=(-1.15,-1.0,-.85,-.66,-.42,0.,.3),by=(-.56,-.36,-.16,.06,.24,.45,.5),
    joue=(.465,-.60,-.38,.285,.250,.235),menton=(0.,-.765,-1.020,.215,.108,.108),
    ex=.390,el=.390,ez=0.,hu=.100,hb=.080,tilt=.045,er=.290,ey=-.800,rx=.060,ir=.106,irz=.012,fron=0.,
    nez=dict(p=0.,l=0.,w=1.,r=1.,c=.014,dos=1.05),
    lz=-.655,lw=.185,lh=.054,lb=.064,lp=1.,sourire=.014,teinte=.64,
    bz0=.235,barc=.062,bfin=.245,bep=.025,bx=(.185,.66),oreille=.80,taches=0,grain_b=0,
    ouv=0.,dents=0.,plis=0.,ride=0.)          # expression : ouverture de la bouche, dents, plis du sourire, ride entre les sourcils
def bouche_(q,x):
    """bords haut et bas de l'ouverture de la bouche"""
    t=np.clip(np.abs(x)/q['lw'],0,1); z=q['lz']+q['sourire']*t**2; k=np.clip(1-t**2.6,0,1)**.75*q['ouv']; return z+.30*k,z-.70*k
def pch(z,a,b): return PchipInterpolator(np.array(a),np.array(b))(np.clip(z,a[0],a[-1])).astype(np.float32)
class Oeil:
    """ouverture en amande : u de -1 (coin du nez) à 1 (coin de la tempe)"""
    def __init__(s,q,sd): s.q,s.sd=q,sd; s.c=np.array([sd*(q['ex']-q['rx']),q['ey']+q['er'],q['ez']])
    def u(s,x): return (np.abs(x)-s.q['ex'])/(s.q['el']/2)
    def base(s,u): return s.q['ez']-.012+s.q['tilt']*.5*u
    def haut(s,u): v=np.clip(np.abs(u+.10)/np.where(u<-.10,.90,1.10),0,1); return s.base(u)+s.q['hu']*(1-v**2.3)**.80*(1-s.q['fron']*(.5-.5*u))
    def bas(s,u): v=np.clip(np.abs(u-.12)/np.where(u<.12,1.12,.88),0,1); return s.base(u)-s.q['hb']*(1-v**2.1)**.85
    def y(s,x,z,o=0.): r=s.q['er']+o; return s.c[1]-np.sqrt(np.maximum(r*r-(x-s.c[0])**2-((z-s.c[2])*.80)**2,1e-4))
    def ligne(s,u,f,o): x=s.sd*(s.q['ex']+u*s.q['el']/2); z=f(u); return np.stack([x,s.y(x,z,o),z],-1)
def tete(p,q,yeux=True):
    x,y,z=p[...,0],p[...,1],p[...,2]; ax=np.sqrt(x*x+1e-4)
    d=ell(p,(0,.06,.12),(.95,1.02,1.03)); w=pch(z,q['wz'],q['wx']); yf=pch(z,q['pz'],q['py']); yb=pch(z,q['bz'],q['by']); yc,ry=(yf+yb)/2,(yb-yf)/2; n=2.35; y=y-np.minimum(1.25*ax**2,.045)*np.exp(-((z+.70)/.36)**2)      # la bouche suit l'arrondi des dents
    f=(((ax/w)**n+(np.abs(y-yc)/ry)**n)**(1/n)-1)*np.minimum(w,ry)*.92; f=B.smax(f,(-1.165-z)*.9,.20); f=B.smax(f,z-.42,.22); d=su(d,f,.12)
    d=su(d,ell(p,(0,-.435,.36),(.52,.525,.30)),.22)                                  # front arrondi
    a=q['joue']; m=q['menton']; d=su(d,su(ell(p,(a[0],a[1],a[2]),a[3:]),ell(p,(-a[0],a[1],a[2]),a[3:]),.01),.24); d=su(d,ell(p,m[:3],m[3:]),.10)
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
    z0=q['lz']; h=.030*q['lp']-(.030 if q['ouv']>.01 else 0); yl=float(pch(np.array([z0]),q['pz'],q['py'])[0])
    for sd in(-1,1): d=su(d,ell(p,(sd*.055,yl+.045-h,z0+.036),(.105,.052,q['lh']*.80)),.045); d=su(d,ell(p,(sd*.045,yl+.047-h,z0-.045),(.100,.052,q['lb']*.80)),.045)
    return d
class FaceF(B.Face):
    def __init__(s,ch,n,I,sk,hc,rng):
        s.ch=ch; c=ch.c; s.sk=sk; q=s.q=dict(DEF,**c['visage']); s.TT=np.array(c.get('tete',(1,1,1)),float); s.OT=B.OT+B.A(0,0,c.get('cou_z',0.)); P=[]
        gx=np.arange(-1,1.0001,.02); gz=np.arange(-1.4,1.0001,.02); y=np.linspace(-1.5,.2,300,dtype=np.float32); G=np.stack(np.meshgrid(gx,y,gz,indexing='ij'),-1).astype(np.float32); d=levres(G,paupieres(G,tete(G,q),q,False),q); i=np.argmax(d<0,1); s.Y=y[i]; s.Y[~(d<0).any(1)]=0
        p,lo,h=B.grid((-1.25,-1.30,-2.52),(1.25,1.30,1.32),.018); d=tete(p,q); x_=p[...,0]; oq=q['oreille']
        for sd in(-1,1):
            e=ell(p,(sd*(.945+.02*oq),.10,-.06),(.115*oq,.215*oq,.270*oq)); e=su(e,ell(p,(sd*.955,.055,-.06-.235*oq),(.075*oq,.095*oq,.085*oq)),.06); e=ss(e,ell(p,(sd*(.955+.125*oq),.095,-.04),(.075*oq,.140*oq,.185*oq)),.045); d=su(d,e,.055)
        dore=d; d=levres(p,d,q); d=su(d,nez(p,q),.050-.025*ss1(-.24,-.36,p[...,2])); d=paupieres(p,d,q); d0_=d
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
        zu_,zl_=bouche_(q,x); yl=z-(zu_+zl_)/2; t=np.clip(ax/q['lw'],0,1.2); hau=q['lh']*np.clip(1-t**1.9,0,1)**.8*(1-.20*np.exp(-(x/.030)**2)); ba=q['lb']*np.clip(1-t**2.2,0,1)**.8; lip=ss1(-.006,.012,np.minimum(hau-(z-zu_),ba-(zl_-z)))*(ax<q['lw'])*(y<-.72); LP=sk*(1-q['teinte'])+lin(c['lip'])*q['teinte']; mix(lip*(yl>0),LP*.88); mix(lip*(yl<=0),LP)
        for sd in(-1,1): mix(0.*(nz0<-.35)*ss1(1.25,.7,((x-sd*.042*q['nez']['w'])/.026)**2+((z+.366+q['nez']['l'])/.016)**2+((y+1.0+q['nez']['p'])/.055)**2),sk*.22)      # narines
        if q['taches']:
            r=np.random.default_rng(4)
            for _ in range(q['taches']): a_,b_=r.uniform(-.56,.56),r.normal(-.225,.055); mix(.60*ss1(1.3,.5,((x-a_)**2+(z-b_)**2)/r.uniform(.010,.017)**2)*(y<-.55),sk*np.array([.50,.36,.28]))
        if q['grain_b']: mix(.9*ss1(1.3,.6,((x-.235)**2+(z+.545)**2)/.015**2)*(y<-.6),sk*.20)
        mix(cheveux.densite(x,y,z),hc*.8); o_=ss1(-1.62,-1.24,z)*ss1(.12,-.30,y)*(1-masque); nz=np.zeros((len(v),3)); w4=v[f]; fn=np.cross(w4[:,2]-w4[:,0],w4[:,3]-w4[:,1]); [np.add.at(nz,f[:,k_],fn) for k_ in range(4)]; nz/=np.linalg.norm(nz,axis=1)[:,None]+1e-9
        col*=1-np.maximum(.45*o_,.40*ss1(-.55,-.92,nz[:,2])*ss1(.05,-.35,y)*(z<-.9)*masque)[:,None]; bord=1-(1-masque)*(1-ss1(.10,.48,ax)*ss1(-1.85,-1.40,z))
        s.v0=v.astype(float); s.local=s.v0; s.head=B.obj(n+'head',v,f,ch.mskin,I+1,np.c_[col,bord]); P.append(s.head)
        s.yeux(P,n,I,sk,hc,c); s.bouche(P,n,I,sk); s.oreilles(P,n,I,sk,p,dore,lo,h,oq)
        s.nez_(P,n,I,sk,p,d0_,lo,h); s.blanc={}; s.montre_blanc=False; s.HM={}; P+=(s.__dict__.update(cote=s.cote_(dore,lo,h)) or B.COIFFES[c['hair']])(s,ch,n,I,rng,c); s.parts=P
    # couleur pure (émission) : le blanc, l'iris et les traits fins restent propres sous les trames
    def plat(s,n,V,F,C,I,k=1.):
        m=B.bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=0; b.inputs['Roughness'].default_value=1; a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; nt.links.new(a.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=k; ao=nt.nodes.new('ShaderNodeOutputAOV'); ao.aov_name='cou'; ao.inputs['Value'].default_value=1
        return B.obj(n,V,F,m,I,np.asarray(C))
    def tracer(s,n,L,I,ref=(0,-1,0),M=6):
        """L=[(points, rayon, couleur)]"""
        V=[];F=[];C=[];k=0
        for P,r,c in L: v=B.sweep(P,r*.55,r,M,ref); V.append(v); F+=[tuple(i+k for i in g) for g in B.tube_faces(len(P),M)]; k+=len(v); C.append(np.tile(c,(len(v),1)))
        return s.plat(n,np.vstack(V),F,np.vstack(C),I)
    def yeux(s,P,n,I,sk,hc,c,sourcils=True):
        q=s.q; E=1.0; ink=lin(q.get('encre','#2a1618'))
        for sd in(-1,1):
            o=Oeil(q,sd); nu,nz=61,31; U,T=np.meshgrid(np.linspace(-1.08,1.08,nu),np.linspace(0,1,nz),indexing='ij'); uu=np.clip(U,-1,1); zh,zb=o.haut(uu)+.018,o.bas(uu)-.018; Z=zb+(zh-zb)*T; X=sd*(q['ex']+U*q['el']/2); V=np.stack([X,o.y(X,Z,0.),Z],-1).reshape(-1,3)
            bl=np.tile(lin(c.get('blanc','#efe6da'))*.62,(len(V),1)); omb=ss1(.055,-.005,(o.haut(uu)-Z).ravel()); coin=ss1(.72,1.0,np.abs(U).ravel()); bl*=(1-.42*omb-.18*coin)[:,None]; P.append(s.plat(n+'oeil',V,B.grid_faces(nu,nz),bl,I))
            nr,na=14,44; r=(np.arange(nr)+1)/nr; a=np.arange(na)/na*2*np.pi; R_,A_=np.meshgrid(r,a,indexing='ij'); x0=sd*(q['ex']-.012+q.get('ix',0.)); z0=q['ez']+q['irz']; X=np.r_[(x0+R_*np.cos(A_)*q['ir']*.97).ravel(),x0]; Z=np.r_[(z0+R_*np.sin(A_)*q['ir']).ravel(),z0]; ui=np.clip(o.u(X),-1,1); Z=np.clip(Z,o.bas(ui)-.012,o.haut(ui)+.012); V=np.stack([X,o.y(X,Z,.004),Z],-1); R=np.r_[R_.ravel(),0]
            br,fo=lin('#52290f'),lin('#1e0d06'); k=ss1(.42,.52,R)[:,None]; b=ss1(.78,.96,R)[:,None]; C=lin('#080405')*(1-k)+br*k; C=C*(1-b)+fo*b; C*=(1-.45*ss1(.05,-.01,(o.haut(ui)-Z)))[:,None]; C*=(1+.55*np.clip(-(np.r_[(R_*np.sin(A_)).ravel(),0]),0,1)*k[:,0])[:,None]; F=[((i-1)*na+j,(i-1)*na+(j+1)%na,i*na+(j+1)%na,i*na+j) for i in range(1,nr) for j in range(na)]+[(nr*na,(j+1)%na,j) for j in range(na)]; P.append(s.plat(n+'iris',V,F,C,I))
            for (dx,dz,rr,kk) in((.036,.040,.027,1.6),(-.040,-.045,.012,.7)): X=x0+dx+rr*np.r_[np.cos(a),0]; Z=z0+dz+rr*1.1*np.r_[np.sin(a),0]; P.append(s.plat(n+'reflet',np.stack([X,o.y(X,Z,.008),Z],-1),[(na,(j+1)%na,j) for j in range(na)],np.tile([kk]*3,(na+1,1)),I))
            # trait de cils du haut : fin au coin du nez, plus épais vers la tempe, petite pointe ; trait du bas à peine marqué ; pli de paupière
            t=np.linspace(-1.0,1.0,30); L=o.ligne(t,lambda u:o.haut(u)+.004+q.get('monte',0.),.024); e=L[-1]; f_=q.get('pointe',1.); L=np.vstack([L,e+np.array([sd*.022,.012,.016])*f_,e+np.array([sd*.046,.030,.036])*f_]); L[:-2,1]=np.minimum(L[:-2,1],s.S(L[:-2,0],L[:-2,2]+.012)-.004); L[-2:,1]=np.minimum(L[-2:,1],s.S(L[-2:,0],L[-2:,2])-.003); r=np.interp(np.arange(32),[0,8,20,28,31],[.005,.0135,.0200,.0190,.003])*q.get('trait',1.); K=[(L,r,ink)]
            t=np.linspace(-.55,.97,20); w=o.ligne(t,lambda u:o.bas(u)-.004,.0); w[:,1]=np.minimum(w[:,1],s.S(w[:,0],w[:,2]-.010)-.003); K.append((w,np.interp(t,[-.55,.3,.97],[.0015,.0045,.0065]),sk*np.array([.30,.20,.20])))
            t=np.linspace(-.80,.98,22); w=o.ligne(t,lambda u:o.haut(u)+.030+.016*(1-u*u),.0); w[:,1]=np.minimum(w[:,1],s.S(w[:,0],w[:,2]))-.006; K.append((w,.0052*np.sin(np.linspace(.12,1,22)*np.pi*.93)**.6+.001,sk*np.array([.42,.30,.30])))
            for j,uu_ in enumerate((.66,.84) if q.get('pointe',1.)>.6 else ()): b=o.ligne(np.array([uu_]),lambda u:o.haut(u)+.008,.026)[0]; f=np.linspace(0,1,6); K.append((b+np.outer(f,[sd*(.018+.014*j),-.012,.026])+np.outer(f**2,[sd*.010,0,.012]),.0075*(1-.85*f),ink))
            P.append(s.tracer(n+'cils',K,I))
            if not sourcils: continue
            u=np.linspace(0,1,24); xb=q['bx'][0]+(q['bx'][1]-q['bx'][0])*u; zb=q['ez']+q['bz0']+(q['bfin']-q['bz0'])*u+q['barc']*np.sin(np.clip(u*1.0,0,1)**1.25*np.pi); r=q['bep']*np.interp(u,[0,.12,.45,.75,1],[.50,.92,1,.72,.12]); X=sd*xb; b=np.stack([X,s.S(X,zb)-.006,zb],-1); P.append(s.tracer(n+'sourcil',[(b,r,hc*1.15+.004)],I,M=10))
    def cote_(s,d,lo,h):
        X=1.22-np.arange(0,.9,.006); return lambda sd,a,b:np.array([sd*X[int(np.argmax(map_coordinates(d,[(sd*X-lo[0])/h,np.full(len(X),(y-lo[1])/h),np.full(len(X),(z-lo[2])/h)],order=1)<0))] for y,z in zip(a,b)])
    def nez_(s,P,n,I,sk,p,d,lo,h):
        """petit bout de nez dessiné : trait doux dessous, deux narines en virgule"""
        X=np.linspace(-.13,.13,53); Z=np.arange(-.52,-.20,.004); Y=np.arange(-1.2,-.7,.004); g=np.stack(np.meshgrid(X,Y,Z,indexing='ij'),0); V=map_coordinates(d,[(g[i]-lo[i])/h for i in range(3)],order=1); D=Y[np.argmax(V<0,1)]; j=np.argmax(D[:,:-4]-D[:,4:],1)+4; zb=Z[j]; ct=np.abs(X)<.075; zb=np.polyval(np.polyfit(X[ct]**2,zb[ct],1),X**2); D=np.minimum.reduce([np.roll(D,k_,1) for k_ in range(-2,3)]); K=[]
        pt=lambda x,dz:np.stack([x,map_coordinates(D,[(x+.13)/.005,(np.interp(x,X,zb)+dz-Z[0])/.004],order=1)-.010,np.interp(x,X,zb)+dz],-1); w=s.q['nez']['w']; C=sk*np.array([.46,.15,.16])
        x=np.linspace(-.040,.040,15)*w; K.append((pt(x,-.004+.012*(x/.04/w)**2),.0066*np.sin(np.linspace(.08,.92,15)*np.pi)**.7,sk*np.array([.62,.28,.27])))
        for sd in(-1,1): u=np.linspace(0,1,12); x=sd*(.050+.038*u)*w; K.append((pt(x,.004+.020*np.sin(u*np.pi*.75)),.0112*np.sin(np.linspace(.10,.95,12)*np.pi)**.7,C))
        P.append(s.tracer(n+'nez',K,I))
    def bouche(s,P,n,I,sk):
        q=s.q; ca=lin('#5a1d1f')
        if q['plis']:
            u=np.linspace(0,1,12); K=[]
            for sd in(-1,1): z=q['lz']+q['sourire']+.030-.062*u; x=sd*(q['lw']+.022+.018*np.sin(u*np.pi)); K.append((np.stack([x,s.S(x,z)-.004,z],-1),.0052*np.sin(np.linspace(.08,.92,12)*np.pi)**.7,sk*np.array([.50,.33,.30])))
            P.append(s.tracer(n+'plis',K,I))
        if q['ride']:
            u=np.linspace(0,1,10); K=[]
            for sd in(-1,1): z=q['ez']+.115+.095*u; x=sd*(.052-.012*np.sin(u*np.pi)); K.append((np.stack([x,s.S(x,z)-.004,z],-1),.0055*np.sin(np.linspace(.08,.92,10)*np.pi)**.7,sk*np.array([.50,.33,.30])))
            P.append(s.tracer(n+'ride',K,I))
        if q['ouv']>.01:
            nu,nv=61,21; U,T=np.meshgrid(np.linspace(-.985,.985,nu),np.linspace(0,1,nv),indexing='ij'); X=(U*q['lw']).ravel(); hu_,ba_=bouche_(q,X); Z=ba_+(hu_-ba_)*T.ravel(); C=np.tile(lin('#3b0f14'),(len(X),1)); m=B.ss1(.0,.10,T.ravel()-(1-q['dents']))[:,None]; C=C*(1-m)+lin('#f1e9de')*.60*m; la=(B.ss1(.34,.16,T.ravel())*B.ss1(.75,.45,np.abs(U.ravel())))[:,None]*(1-m); C=C*(1-la)+lin('#b2454a')*.7*la; P.append(s.plat(n+'dedans',np.stack([X,s.S(X,Z)-.012,Z],-1),B.grid_faces(nu,nv),C,I)); x=np.linspace(-1,1,41)*q['lw']; a,b=bouche_(q,x); e=np.linspace(.03,.97,41); P.append(s.tracer(n+'trait',[(np.stack([x,s.S(x,z)-.017,z],-1),r*np.sin(e*np.pi)**.35,sk*np.array([.22,.11,.11])) for z,r in((a,.0066),(b,.0050))],I)); return
        t=np.linspace(-1,1,41); x=t*q['lw']*1.0; z=q['lz']+q['sourire']*np.abs(t)**2-.006*np.exp(-(t/.18)**2)+.004*np.exp(-((np.abs(t)-.35)/.2)**2); r=.0068*(1-np.abs(t)**2.6)**.7+.0012; P.append(s.tracer(n+'trait',[(np.stack([x,s.S(x,z)-.004,z],-1),r,sk*np.array([.24,.13,.13]))],I))
    def oreilles(s,P,n,I,sk,p,d,lo,h,oq):
        X=1.22-np.arange(0,.55,.004); sx=lambda sd,a,b:np.array([sd*X[int(np.argmax(map_coordinates(d,[(sd*X-lo[0])/h,np.full(len(X),(y-lo[1])/h),np.full(len(X),(z-lo[2])/h)],order=1)<0))] for y,z in zip(a,b)]); K=[]
        for sd in(-1,1):
            t=np.linspace(-.5,3.8,24); A_=[(.10+.148*oq*np.cos(t),-.055+.205*oq*np.sin(t),.0085)]; t=np.linspace(0,1,12); A_.append((.10+oq*(.055+.05*np.sin(t*3)),-.09+oq*(.13-.27*t),.0065))
            for a,b,r in A_: K.append((np.stack([sx(sd,a,b)+sd*.003,a,b],-1),r*np.clip(np.sin(np.linspace(0,1,len(a))*np.pi)*2.2,.15,1),sk*np.array([.34,.22,.22])))
        P.append(s.tracer(n+'relief',K,I,ref=(1,.1,.1)))
    def pose(s,E): pass
# ------------------------------------------------------------------ TEST : ces yeux sur Mehdi et Rayan (rien d'autre ne change ; coupé par défaut)
def yeux_garcons(c): return dict(DEF,**dict(dict(ex=.372,el=.372,hu=.092,hb=.074,tilt=.030,ir=.104,ey=-.815,er=.330,rx=.100,pointe=0.,encre='#05030a',trait=1.75,monte=.010),**c['yeux_f']))
def YEUXF(p,d,c,ouvre=True):
    q=yeux_garcons(c)
    for sd in(-1,1): d=ss(d,ell(p,(sd*(q['ex']+.015),q['ey']-.165,q['ez']+.005),(.285,.185,.155)),.17); d=ss(d,ell(p,(sd*(q['ex']+.345-.03*(q.get('tempe',0)>0)),q['ey']-.045+q.get('tempe',0.),q['ez']+.01),(.20+q.get('tempe',0.)*.4,.165+q.get('tempe',0.)*.6,.135+q.get('tempe',0.)*.3)),.11)
    return paupieres(p,d,q,ouvre)
B.YEUXF=YEUXF; _F0=B.Face
class FaceT(_F0):
    plat,tracer,yeux_=FaceF.plat,FaceF.tracer,FaceF.yeux
    def __init__(s,ch,n,I,sk,hc,rng):
        super().__init__(ch,n,I,sk,hc,rng); V=[o for D in(s.eye,s.iris,s.gl,s.lu,s.ll) for o in D.values()]; s.parts=[o for o in s.parts if o not in V]; s.q=yeux_garcons(ch.c)
        for o in V: o.hide_render=True
        Y0=s.Y; gx=np.arange(-1,1.0001,.02); gz=np.arange(-1.4,1.0001,.02); y=np.linspace(-1.6,.2,300,dtype=np.float32); G=np.stack(np.meshgrid(gx,y,gz,indexing='ij'),-1).astype(np.float32); d=YEUXF(G,B.head_sdf(G,s.HM),ch.c,False); i=np.argmax(d<0,1); s.Y=y[i]; s.Y[~(d<0).any(1)]=0          # surface avec les nouvelles orbites, pour les traits de paupière ; les sourcils gardent l'ancienne
        s.yeux_(s.parts,n+'f',I,sk,hc,ch.c,False); s.Y=Y0
B.Face=lambda ch,*a:(FaceF if 'visage' in ch.c else FaceT if 'yeux_f' in ch.c else _F0)(ch,*a)
