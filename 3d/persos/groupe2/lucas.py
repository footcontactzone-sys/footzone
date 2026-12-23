"""Lucas, le Nouveau : roux, maigre, taches de rousseur, frange texturée et taper bas."""
from commun import *
PERSO=dict(cle='lucas',nom='Lucas, le Nouveau',age=18,taille=1.78,yeux='lucas',
    skin='#f0c3a4',lip='#cf8076',hc='#a8481a',blush=.62,hair='frange_texturee',levres=.90,
    machoire=dict(gw=.735,gz=-.40,cz=-1.185,ov=(2.05,1.68),k=.08,ka=.28,ment=.190,ang=-.90,ecart=.372,joue=(.94,.86,.05),nez=dict(l=-.030,w=.92,p=.012,pt=.86,b=-.012,r=.94,u=.045)),tete=(.945,.99,1.0),cou_z=-.13,
    sourcil=(.74,.018),repos=dict(bi=.022,ba=.25),oreille=1.17,
    fondu=dict(ligne=([-1.2,-.52,-.30,.05,.30,.60,.90,1.2],[.50,.36,.26,.24,.16,-.12,-.28,-.34]),lf=.64,w=.44,yt=-.50,dt=.13,net=.07),
    type='maillot',top='#8fd0f2',topd='#17315c',pants='#17315c',shoe='#f4f7fb',sole='#17315c',sw='#8fd0f2',lacets='#ef4444',chaussettes='#f1f6fb',col='#17315c',ep_col=.055,cou=.252,coup=.300,
    carrure=dict(ep=.885,tx=.83,ta=.80,ha=.87,ty=.84,br=.76,cu=.80),accessoires=[('sous_manche',),('sous_short',),('doublure',),('rousseur',),('numero',22,'#17315c'),('bracelets',)],decals=[],expression='timide')
SITU=dict(yaw=.24,hipr=(0,.05,.03),chest=(.12,-.03,-.03),head=(.16,.08,-.18),handl=(-.18,-.22,-3.12),handr=(-2.12,-1.12,-1.62),elbr=(1,.25,-.8),handdr=(-1,.30,-.12),handxr=(0,1,0),mainr='relax',footl=(-.42,.05,0,0,.12),footr=(.42,-.02,0,0,-.10))
@K.coiffe
def frange_texturee(s,ch,n,I,rng,c):
    """frange en mèches piquées, longueurs inégales, volume sur le dessus ; côtés courts qui fondent très bas"""
    sourcils(s,'#a04a1e',n); L=[]; F=([-1.2,-.85,-.55,-.30,.05,.30,.60,.90,1.2],[.70,.66,.58,.50,.46,.36,.10,-.08,-.14]); a_,b_=lin('#7d3212'),lin('#dd6f2a')
    for i,p in dirs(980,-.35):
        e=p[2]-ligne(p,F)
        if e<0: continue
        k=float(B.ss1(-.03,.40,e)); haut=float(B.ss1(.45,1.0,p[2])); av=float(B.ss1(.25,-.30,p[1])); cote=float(B.ss1(.55,.85,abs(p[0]))); ar=float(B.ss1(.30,.75,p[1])); j=rng.normal(0,.20,3); sg=1. if p[0]>-.25 else -1.
        if (1-haut)*(1-av)>.5 and rng.uniform()<.25: continue
        fl=lambda q,t,j=j,av=av,cote=cote,ar=ar,sg=sg:np.array([.34*sg*av*(1-cote)-.06*np.sign(q[0])*ar,(-1.*av)*(1-.75*cote)+.35*(1-av)*(1-.6*ar),-.12*av-.60*t*av-.85*(1-av)-.5*cote])+j*(1-.4*t)
        LL=((.24+.42*haut)*av+(.18+.20*k+.14*haut)*(1-av))*rng.uniform(.75,1.2); h=(.012+(.022+.20*haut**1.3)*k)*rng.uniform(.65,1.25); P=flux(p,fl,LL,lambda t,h=h:.010+h*math.sin(min(1,t*1.08+.13)*math.pi*.74),16,-9,((.020+.035*k)*rng.uniform(.5,1.1),rng.uniform(4,7),rng.uniform(0,6))); P[:,2]=np.maximum(P[:,2],np.where(P[:,1]<-.50,rng.uniform(.38,.54),-9)); w=(.020+.040*k*(.55+.45*haut))*rng.uniform(.8,1.2)
        L.append((P,effile(16,w*.55,.5,.07,.4),effile(16,w,.5,.08,.4),nor(P[7]),degrade(16,a_*rng.uniform(.9,1.3),b_*rng.uniform(.75,1.15),.05,.60)))
    for g in range(11):                                                            # frange : paquets de mèches qui se rejoignent en pointe, balayés sur un côté
        x0=-.56+1.12*g/10+rng.uniform(-.03,.03); bas=(.36,.50,.40,.54,.38,.47,.34,.52,.41,.49,.44)[g]; y0=-math.sqrt(max(.05,1-(x0/.98)**2))
        for m in range(4):
            d=(m-1.5)*.045; p=np.array([x0+d-.16,y0*.72,.98]); q=sur([x0+d*.15+.04,y0*.98,bas],.035); t=np.linspace(0,1,16); X=np.array([sur(p*(1-u)+q*u+A(0,0,0),.045+.13*math.sin(min(1,u*1.05+.12)*math.pi*.86)) for u in t]); w=.052*rng.uniform(.8,1.1); L.append((X,effile(16,w*.5,.45,.06,.45),effile(16,w,.45,.06,.45),nor(X[8]),degrade(16,a_*rng.uniform(1.,1.3),b_*rng.uniform(.85,1.12),.05,.55)))
    return [dessous(s,n,I,F,'#8a3a16',.040,.34,.0),teintees(L,n+'meches',I+2)]
@AC.acc
def rousseur(s):
    """taches de rousseur calculées au pixel : joues, nez, un peu de front et de bras ; tailles et teintes irrégulières"""
    def vor(nt,v,ech):
        N,L=nt.nodes.new,nt.links.new; n=N('ShaderNodeTexVoronoi'); n.inputs['Scale'].default_value=ech; L(v,n.inputs['Vector']); sp=N('ShaderNodeSeparateColor'); L(n.outputs['Color'],sp.inputs[0]); return TE.V(nt,n.outputs['Distance']),TE.V(nt,sp.outputs[0]),TE.V(nt,sp.outputs[1])
    def fn(nt,x,y,z,v):
        O=[]; dev=(y*-1).sup(.42,.10)
        for ech,r,part,c in((10.5,.30,.62,(.42,.17,.08)),(16.,.33,.62,(.50,.24,.13))):
            d,a,b=vor(nt,v,ech); ax=x.abs(); q=((ax-.36)/.40); p_=((z+.24)/.23); joue=1-(q*q+p_*p_).sup(1.,.35); n1=x/.17; n2=(z+.20)/.24; nez=1-(n1*n1+n2*n2).sup(1.,.3); f1=x/.6; f2=(z-.42)/.16; fr=(1-(f1*f1+f2*f2).sup(1.,.4))*.35; zone=joue.max(nez).max(fr); rr=(b*.55+.55)*r; O.append(((d*-1+rr).sup(0.,.035)*(a.inf(0.,.02)*0+(zone*part*1.25-a).sup(0.,.03))*dev,c))
        return O
    peau_visage(s,fn)
@AC.acc
def bracelets(s):
    """deux bracelets de tissu au poignet"""
    E,W=s.J['e',-1],s.J['w',-1]; u=B.unit(W-E)
    for j,(q,col) in enumerate(((.10,'#ef4444'),(.22,'#17315c'))): s.bague(W-u*(q+.045),W-u*(q-.045),(.166,.166),B.mat(s.n+'brac%d'%j,col,rough=.8),'brac%d'%j,s.I+(7 if j else 5),('fore',-1),.040)
def haut(x,y,z):
    m=TE.manche(x,y,z); t=1-m; q=((z-5.02)/.36).frac(); ep=((6.55-z)/1.5).max(0.).min(1.)*.24+.05                                              # cerceaux de plus en plus épais vers le bas, haut uni pour lire le numéro
    d=((q-.5).abs()-ep).max((z-6.50)*4); return [(t*d.inf(0.,.02),'#17315c'),(t*(d-.09).abs().inf(.03,.02),'#f4f9fd'),(m*TE.bout(x,y,z).sup(.93),'#17315c'),(m*(TE.bout(x,y,z)-.87).abs().inf(.022),'#f4f9fd')]
TE.T['lucas']=dict(haut=haut,short=TE.short('#8fd0f2','#8fd0f2','#f4f9fd'),ch=TE.chausse('#17315c','#ef4444'))
