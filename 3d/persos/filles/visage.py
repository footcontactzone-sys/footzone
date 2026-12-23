"""Visage féminin FootZone, refait de zéro le 22/12 (le précédent, v2/femme.py, est refusé). Corps, cheveux, tissus et style viennent de ../v2.
Repère de tête : -y devant, z haut. Yeux à mi-hauteur (z=0), une largeur d'oeil entre les deux, dans de vraies orbites ; paupières et globe sont des surfaces presque plates, jamais bombées."""
import os,sys
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(os.path.dirname(ICI),'v2'))
import moteur,coiffures; from moteur import *
import cheveux; cheveux.B=B; B.COIFFES['queue_ines']=cheveux.queue_ines
from scipy.interpolate import PchipInterpolator
from scipy.sparse import coo_matrix,diags
from scipy.ndimage import map_coordinates
import yeux as YX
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
    ouv=0.,dents=0.,plis=0.,ride=0.,ov=0.,jo=0.,brl=0.,brr=0.)          # expression : ouverture de la bouche, dents, plis du sourire, ride entre les sourcils
def bouche_(q,x):
    """bords haut et bas de l'ouverture de la bouche (ov : ovale, pour la surprise)"""
    t=np.clip(np.abs(x)/q['lw'],0,1); o=q.get('ov',0.); z=q['lz']+q['sourire']*t**2*(1-o); k=(np.clip(1-t**2.6,0,1)**.75*(1-o)+np.sqrt(np.clip(1-t*t,0,1))*o)*q['ouv']; return z+(.30+.12*o)*k,z-(.70-.12*o)*k
def pch(z,a,b): return PchipInterpolator(np.array(a),np.array(b))(np.clip(z,a[0],a[-1])).astype(np.float32)
def tete(p,q,yeux=True):
    x,y,z=p[...,0],p[...,1],p[...,2]; ax=np.sqrt(x*x+1e-4)
    d=ell(p,(0,.06,.12),(.95,1.02,1.03)); w=pch(z,q['wz'],q['wx']); yf=pch(z,q['pz'],q['py']); yb=pch(z,q['bz'],q['by']); yc,ry=(yf+yb)/2,(yb-yf)/2; n=2.35; y=y-np.minimum(1.25*ax**2,.045)*np.exp(-((z+.70)/.36)**2)      # la bouche suit l'arrondi des dents
    f=(((ax/w)**n+(np.abs(y-yc)/ry)**n)**(1/n)-1)*np.minimum(w,ry)*.92; f=B.smax(f,(-1.165-z)*.9,.20); f=B.smax(f,z-.42,.22); d=su(d,f,.12)
    d=su(d,ell(p,(0,-.435,.36),(.52,.525,.30)),.22)                                  # front arrondi
    a=q['joue']; m=q['menton']; d=su(d,su(ell(p,(a[0],a[1],a[2]),a[3:]),ell(p,(-a[0],a[1],a[2]),a[3:]),.01),.24); d=su(d,ell(p,m[:3],m[3:]),.10)
    for sd in(-1,1): d=ss(d,ell(p,(sd*(q['ex']+.015),q['ey']-.165,q['ez']+.005),(.285,.185,.155)),.17); d=ss(d,ell(p,(sd*(q['ex']+.345),q['ey']-.045,q['ez']+.01),(.20,.165,.135)),.11)       # orbite, puis rebord de la tempe en retrait
    return d
def reglages_yeux(q): return YX.reglages(dict({k:q[k] for k in('ex','el','ez','hu','hb','tilt','er','ey','rx','ir','irz')},pointe=q.get('pointe',1.),encre=q.get('encre','#07040c'),trait=q.get('trait',1.32),monte=q.get('monte',.004),orbite=False,profil=None,**({'irc':q['irc']} if 'irc' in q else {})))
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
        gx=np.arange(-1,1.0001,.02); gz=np.arange(-1.4,1.0001,.02); y=np.linspace(-1.5,.2,300,dtype=np.float32); G=np.stack(np.meshgrid(gx,y,gz,indexing='ij'),-1).astype(np.float32); yq=s.yq=reglages_yeux(q); NZ=lambda d:(lambda i,Y:np.where((d<0).any(1),Y[i],0))(np.argmax(d<0,1),y); s.Yn=NZ(levres(G,YX.sculpter(G,tete(G,q),yq,False),q)); s.Yo=NZ(levres(G,YX.sculpter(G,tete(G,q),yq,False),dict(q,ouv=.1)))-s.Yn; s.Yj=NZ(levres(G,YX.sculpter(G,tete(G,dict(q,joue=JOUE_C)),yq,False),q))-s.Yn; s.Yo,s.Yj=[YX.gaussian_filter(w,1.) for w in(s.Yo,s.Yj)]; s.Y=s.Yn
        p,lo,h=B.grid((-1.25,-1.30,-2.52),(1.25,1.30,1.32),.018); d=tete(p,q); x_=p[...,0]; oq=q['oreille']
        for sd in(-1,1):
            e=ell(p,(sd*(.945+.02*oq),.10,-.06),(.115*oq,.215*oq,.270*oq)); e=su(e,ell(p,(sd*.955,.055,-.06-.235*oq),(.075*oq,.095*oq,.085*oq)),.06); e=ss(e,ell(p,(sd*(.955+.125*oq),.095,-.04),(.075*oq,.140*oq,.185*oq)),.045); d=su(d,e,.055)
        dore=d; d=levres(p,d,q); d=su(d,nez(p,q),.050-.025*ss1(-.24,-.36,p[...,2])); d=YX.sculpter(p,d,yq); d0_=d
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
        u=(ax-q['ex'])/(q['el']/2); mix(.05*np.exp(-((u/1.05)**4+((z-q['ez']-.10)/.085)**2))*(y<-.5),sk*np.array([.50,.40,.42]))            # creux de l'orbite, doux
        for sd in(-1,1): mix(0.*(nz0<-.35)*ss1(1.25,.7,((x-sd*.042*q['nez']['w'])/.026)**2+((z+.366+q['nez']['l'])/.016)**2+((y+1.0+q['nez']['p'])/.055)**2),sk*.22)      # narines
        if q['taches']:
            r=np.random.default_rng(4)
            for _ in range(q['taches']): a_,b_=r.uniform(-.56,.56),r.normal(-.225,.055); mix(.60*ss1(1.3,.5,((x-a_)**2+(z-b_)**2)/r.uniform(.010,.017)**2)*(y<-.55),sk*np.array([.50,.36,.28]))
        if q['grain_b']: mix(.9*ss1(1.3,.6,((x-.235)**2+(z+.545)**2)/.015**2)*(y<-.6),sk*.20)
        mix((c.get('racines') or cheveux.densite)(x,y,z),hc*.8); o_=ss1(-1.62,-1.24,z)*ss1(.12,-.30,y)*(1-masque); nz=np.zeros((len(v),3)); w4=v[f]; fn=np.cross(w4[:,2]-w4[:,0],w4[:,3]-w4[:,1]); [np.add.at(nz,f[:,k_],fn) for k_ in range(4)]; nz/=np.linalg.norm(nz,axis=1)[:,None]+1e-9
        col*=1-np.maximum(.45*o_,.40*ss1(-.55,-.92,nz[:,2])*ss1(.05,-.35,y)*(z<-.9)*masque)[:,None]; bord=1-(1-masque)*(1-ss1(.10,.48,ax)*ss1(-1.85,-1.40,z))
        s.v0=v.astype(float); s.local=s.v0; s.col0=np.c_[col,bord].astype(np.float32); s.LP=sk*(1-q['teinte'])+lin(c['lip'])*q['teinte']; s.hc=hc; s.c=c; s.omb_l=np.clip(1-np.maximum(.45*o_,.40*ss1(-.55,-.92,nz[:,2])*ss1(.05,-.35,y)*(z<-.9)*masque),0,1); s.il=np.where((ax<.36)&(z<-.42)&(z>-1.02)&(y<-.66))[0]; s.iv=np.where((y<-.35)&(z<.05)&(z>-1.1))[0]; s.head=B.obj(n+'head',v,f,ch.mskin,I+1,np.c_[col,bord]); P.append(s.head)
        s.traits_(P,n,I,sk); s.oreilles(P,n,I,sk,p,dore,lo,h,oq)
        s.nez_(P,n,I,sk,p,d0_,lo,h); s.blanc={}; s.montre_blanc=False; s.HM={}; P+=(s.__dict__.update(cote=s.cote_(dore,lo,h)) or B.COIFFES[c['hair']])(s,ch,n,I,rng,c); s.paup=YX.Yeux(B.__dict__,s,ch,n+'f',I,sk,yq,lambda p:tete(p,q)); P+=s.paup.parts; s.parts=P
    # couleur pure (émission) : le blanc, l'iris et les traits fins restent propres sous les trames
    def plat(s,n,V,F,C,I,k=1.):
        m=B.bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=0; b.inputs['Roughness'].default_value=1; a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; nt.links.new(a.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=k; ao=nt.nodes.new('ShaderNodeOutputAOV'); ao.aov_name='cou'; ao.inputs['Value'].default_value=1
        return B.obj(n,V,F,m,I,np.asarray(C))
    def tracer(s,n,L,I,ref=(0,-1,0),M=6):
        """L=[(points, rayon, couleur)]"""
        V=[];F=[];C=[];k=0
        for P,r,c in L: v=B.sweep(P,r*.55,r,M,ref); V.append(v); F+=[tuple(i+k for i in g) for g in B.tube_faces(len(P),M)]; k+=len(v); C.append(np.tile(c,(len(v),1)))
        return s.plat(n,np.vstack(V),F,np.vstack(C),I)
    def cote_(s,d,lo,h):
        X=1.22-np.arange(0,.9,.006); return lambda sd,a,b:np.array([sd*X[int(np.argmax(map_coordinates(d,[(sd*X-lo[0])/h,np.full(len(X),(y-lo[1])/h),np.full(len(X),(z-lo[2])/h)],order=1)<0))] for y,z in zip(a,b)])
    def nez_(s,P,n,I,sk,p,d,lo,h):
        """petit bout de nez dessiné : trait doux dessous, deux narines en virgule"""
        X=np.linspace(-.13,.13,53); Z=np.arange(-.52,-.20,.004); Y=np.arange(-1.2,-.7,.004); g=np.stack(np.meshgrid(X,Y,Z,indexing='ij'),0); V=map_coordinates(d,[(g[i]-lo[i])/h for i in range(3)],order=1); D=Y[np.argmax(V<0,1)]; j=np.argmax(D[:,:-4]-D[:,4:],1)+4; zb=Z[j]; ct=np.abs(X)<.075; zb=np.polyval(np.polyfit(X[ct]**2,zb[ct],1),X**2); D=np.minimum.reduce([np.roll(D,k_,1) for k_ in range(-2,3)]); K=[]
        pt=lambda x,dz:np.stack([x,map_coordinates(D,[(x+.13)/.005,(np.interp(x,X,zb)+dz-Z[0])/.004],order=1)-.010,np.interp(x,X,zb)+dz],-1); w=s.q['nez']['w']; C=sk*np.array([.46,.15,.16])
        x=np.linspace(-.040,.040,15)*w; K.append((pt(x,-.004+.012*(x/.04/w)**2),.0066*np.sin(np.linspace(.08,.92,15)*np.pi)**.7,sk*np.array([.62,.28,.27])))
        for sd in(-1,1): u=np.linspace(0,1,12); x=sd*(.050+.038*u)*w; K.append((pt(x,.004+.020*np.sin(u*np.pi*.75)),.0112*np.sin(np.linspace(.10,.95,12)*np.pi)**.7,C))
        P.append(s.tracer(n+'nez',K,I))
    # ------------------------------------------------ traits mobiles : sourcils, bouche, plis, ride
    def traits_(s,P,n,I,sk):
        z=lambda k:np.zeros((k,3)); T=lambda nm,L:s.tracer(n+nm,[(np.c_[np.linspace(0,.1,k),np.zeros(k),np.zeros(k)],np.full(k,.001),c) for k,c in L],I,M=10 if nm=='sourcil' else 6)
        s.t_br={sd:T('sourcil',[(24,s.hc*1.15+.004)]) for sd in(-1,1)}; s.t_bo=T('trait',[(41,sk*np.array([.24,.13,.13]))]*2); g=sk*np.array([.50,.33,.30]); s.t_pl=T('plis',[(12,g)]*2); s.t_ri=T('ride',[(10,g)]*2); s.nd=(61,21); s.t_de=s.plat(n+'dedans',z(61*21),B.grid_faces(61,21),np.ones((61*21,3)),I); P+=[*s.t_br.values(),s.t_bo,s.t_pl,s.t_ri,s.t_de]
    def regle(s,o,L,M=6): B.setv(o,np.vstack([B.sweep(p,r*.55,r,M,(0,-1,0)) for p,r in L]))
    def pose(s,E):
        """réglages (expression) -> visage. Accepte les réglages de la base (bi, mw, mo…) ou ceux d'Inès (bz0, lw…)"""
        E=E if 'bz0' in E else traduire(E); s.E=E; q=dict(s.q,**{k:s.q[k]+E[k]-NEUTRE_F[k] for k in PROPRES}); q['lw']=max(q['lw'],.06); q['ouv']=max(0.,q['ouv']); s.qe=q; o=float(ss1(0,.045,q['ouv'])); wj=float(np.clip(q['jo'],0,1)); s.Y=s.Yn+s.Yo*o+s.Yj*wj; sk=s.sk
        # peau : pommettes, lèvres aplaties quand la bouche s'ouvre
        v=s.v0.copy(); w=v[s.iv]; v[s.iv,1]+=map_coordinates(s.Yo*o+s.Yj*wj,[(w[:,0]+1)/.02,(w[:,2]+1.4)/.02],order=1,mode='nearest'); s.local0=v; s.local=v+s.paup.deplace(E)
        # couleur des lèvres
        x,z=s.v0[s.il,0],s.v0[s.il,2]; ax=np.abs(x); zu,zl=bouche_(q,x); yl=z-(zu+zl)/2; t=np.clip(ax/q['lw'],0,1.2); hau=q['lh']*np.clip(1-t**1.9,0,1)**.8*(1-.20*np.exp(-(x/.030)**2)); ba=q['lb']*np.clip(1-t**2.2,0,1)**.8; lip=(ss1(-.006,.012,np.minimum(hau-(z-zu),ba-(zl-z)))*(ax<q['lw']))[:,None]; C=s.col0.copy(); LP=s.LP[None]*np.where(yl>0,.88,1.)[:,None]*s.omb_l[s.il][:,None]; C[s.il,:3]=C[s.il,:3]*(1-lip)+LP*lip; s.head.data.color_attributes['Col'].data.foreach_set('color',C.ravel())
        # sourcils
        u=np.linspace(0,1,24); xb=q['bx'][0]+(q['bx'][1]-q['bx'][0])*u; r=q['bep']*np.interp(u,[0,.12,.45,.75,1],[.50,.92,1,.72,.12])
        for sd in(-1,1): zb=q['ez']+q['bz0']+(q['bfin']-q['bz0'])*u+q['barc']*np.sin(u**1.25*np.pi)+(q['brl'] if sd<0 else q['brr'])*(.55+.45*np.sin(u*np.pi)); X=sd*xb; s.regle(s.t_br[sd],[(np.stack([X,s.S(X,zb)-.006,zb],-1),r)],10)
        # bouche
        t=np.linspace(-1,1,41); x=t*q['lw']; a,b=bouche_(q,x); arc=(1-o)*(-.006*np.exp(-(t/.18)**2)+.004*np.exp(-((np.abs(t)-.35)/.2)**2)); y=lambda z:s.S(x,z)-.004-.013*o; rf=.0068*(1-np.abs(t)**2.6)**.7+.0012; e=np.sin(np.linspace(.03,.97,41)*np.pi)**.35; s.regle(s.t_bo,[(np.stack([x,y(z),z],-1),rf*(1-o)+k*e*o) for z,k in((a+arc,.0066),(b+arc,.0050+.0016*q['ov']))])
        nu,nv=s.nd; U,T=np.meshgrid(np.linspace(-.985,.985,nu),np.linspace(0,1,nv),indexing='ij'); X=(U*q['lw']).ravel(); h_,b_=bouche_(q,X); Z=b_+(h_-b_)*T.ravel(); C=np.tile(lin('#3b0f14'),(len(X),1)); m=B.ss1(.0,.10,T.ravel()-(1-q['dents']))[:,None]*float(q['dents']>.02); C=C*(1-m)+lin('#f1e9de')*.60*m; la=(B.ss1(.34,.16,T.ravel())*B.ss1(.75,.45,np.abs(U.ravel())))[:,None]*(1-m); C=C*(1-la)+lin('#b2454a')*.7*la; B.setv(s.t_de,np.stack([X,s.S(X,Z)-.012+(.3 if q['ouv']<.003 else 0),Z],-1)); s.paup.teinte(s.t_de,C)
        # plis du sourire, ride entre les sourcils : l'épaisseur suit l'expression
        u=np.linspace(0,1,12); k=float(np.clip(q['plis'],0,1)); L=[]
        for sd in(-1,1): z=q['lz']+q['sourire']+.030-.062*u; x=sd*(q['lw']+.022+.018*np.sin(u*np.pi)); L.append((np.stack([x,s.S(x,z)-.004+(.05 if k<.05 else 0),z],-1),.0052*np.sin(np.linspace(.08,.92,12)*np.pi)**.7*k+1e-4))
        s.regle(s.t_pl,L); u=np.linspace(0,1,10); k=float(np.clip(q['ride'],0,1)); L=[]
        for sd in(-1,1): z=q['ez']+.115+.095*u; x=sd*(.052-.012*np.sin(u*np.pi)); L.append((np.stack([x,s.S(x,z)-.004+(.05 if k<.05 else 0),z],-1),.0055*np.sin(np.linspace(.08,.92,10)*np.pi)**.7*k+1e-4))
        s.regle(s.t_ri,L)
    def suite(s): s.paup.pose(s.E)
    def expr(s,nom):
        if isinstance(nom,str):
            import ines
            if nom in ines.EXPRESSIONS: return dict(NEUTRE_F,**ines.EXPRESSIONS[nom])
            nom=B.EXPR[nom] if nom in B.EXPR else {}
        return dict(NEUTRE_F,**(nom if 'bz0' in nom else traduire(nom)))
    def oreilles(s,P,n,I,sk,p,d,lo,h,oq):
        X=1.22-np.arange(0,.55,.004); sx=lambda sd,a,b:np.array([sd*X[int(np.argmax(map_coordinates(d,[(sd*X-lo[0])/h,np.full(len(X),(y-lo[1])/h),np.full(len(X),(z-lo[2])/h)],order=1)<0))] for y,z in zip(a,b)]); K=[]
        for sd in(-1,1):
            t=np.linspace(-.5,3.8,24); A_=[(.10+.148*oq*np.cos(t),-.055+.205*oq*np.sin(t),.0085)]; t=np.linspace(0,1,12); A_.append((.10+oq*(.055+.05*np.sin(t*3)),-.09+oq*(.13-.27*t),.0065))
            for a,b,r in A_: K.append((np.stack([sx(sd,a,b)+sd*.003,a,b],-1),r*np.clip(np.sin(np.linspace(0,1,len(a))*np.pi)*2.2,.15,1),sk*np.array([.34,.22,.22])))
        P.append(s.tracer(n+'relief',K,I,ref=(1,.1,.1)))
JOUE_C=(.475,-.615,-.345,.29,.262,.225)                                         # pommettes quand elle sourit
PROPRES=('bz0','bfin','barc','bep','sourire','lw','ouv','dents','plis','ride','lh','lb','ov','jo','brl','brr')
OEIL=('plisse','lu','ls','ll','es','gx','gz','clin','clinl','clinr','lul','lur','lll','llr')
NEUTRE_F=dict({k:DEF.get(k,0.) for k in PROPRES},**{k:B.Face.ZERO.get(k,0.) for k in OEIL})
def traduire(E):
    """réglages de la base (garçons) -> visage féminin : les expressions et mouvements déjà validés marchent aussi sur les filles"""
    g=lambda k,v=0.:float(E.get(k,v)); mo=max(0.,g('mo')); q=dict(NEUTRE_F,**{k:E[k] for k in OEIL if k in E}); q['ls']=g('ls')*.35; q.update(bz0=.235+.62*g('bi'),bfin=.245+1.1*g('bo'),barc=.062+.03*g('ba'),brl=g('bl'),brr=g('br'),sourire=.014+.60*(g('cl')+g('cr'))/2,lw=.185+.60*(g('mw',.19)-.19),ouv=.72*mo,dents=min(.52,.30*g('teeth')),plis=min(1.,g('grin')*1.2),ride=g('fur'),jo=min(1.,g('grin')),ov=g('ovale')); return q
_F0=B.Face
B.Face=lambda ch,*a:(FaceF if 'visage' in ch.c else _F0)(ch,*a)
