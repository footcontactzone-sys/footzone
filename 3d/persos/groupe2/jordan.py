"""Jordan, le vanneur : locks mi-longues bien séparées, côtés dégradés, short large, n° 7."""
from commun import *
PERSO=dict(cle='jordan',longueurs=('locks',),nom='Jordan, le vanneur',age=22,taille=1.82,yeux='jordan',
    skin='#77482c',lip='#96503f',hc='#1a100b',blush=.16,hair='locks_milongues',levres=1.20,
    machoire=dict(gw=.770,gz=-.44,cz=-1.205,ov=(2.0,1.65),k=.10,ka=.30,ment=.185,ang=-.93,ecart=.360,joue=(1.02,1.12,.09),nez=dict(l=-.012,w=1.12,p=.004,pt=.98,b=.0,r=1.06,ar=.040,az=.045)),tete=(.975,1.0,1.015),
    sourcil=(.96,.012),sourcil_l=1.05,repos=dict(br=.028,cr=.030,cl=.012),oreille=1.02,
    fondu=dict(ligne=([-1.2,-.55,-.30,.05,.30,.60,.90,1.2],[.62,.58,.52,.50,.46,.34,.22,.16]),lf=.62,w=.62,yt=-.50,dt=.12,net=.045),
    type='maillot',top='#ec3f8f',topd='#5b1a73',pants='#2a1140',shoe='#a3e635',sole='#2a1140',sw='#2a1140',lacets='#ffffff',chaussettes='#ffffff',col='#ffb02e',ep_col=.062,cou=.300,coup=.345,
    carrure=dict(ep=1.0,tx=.98,ta=.94,ha=.98,ty=.97,br=.98,cu=1.0),accessoires=[('sous_manche',),('sous_short',),('doublure',),('numero',7),('short_large',),('chaine',),('boucle_oreille','#facc15',1),('boucle_oreille','#facc15',-1)],decals=[],expression='mdr',
    expressions=dict(content=dict(mw=.27,cl=.080,cr=.096,grin=.6)))
SITU=dict(yaw=.30,hip=(0,.12,-.10),hipr=(.10,.0,.02),chest=(.34,.05,-.04),head=(-.30,.08,.10),handl=(.98,-1.42,-1.72),elbl=(-1,.35,-.1),mainl='relax',handdl=(1,.25,-.1),handxl=(0,1,0),handr=(1.05,-1.55,-.62),elbr=(1,.3,-.9),mainr='ouverte',handdr=(.65,-.65,.30),handxr=(-.5,-.3,.6),footl=(-.55,.10,0,0,-.22),footr=(.66,-.45,0,0,.26))
@K.coiffe
def locks_milongues(s,ch,n,I,rng,c):
    """locks rondes et torsadées, chacune séparée, pointes caramel ; raie irrégulière, côtés dégradés dessous"""
    L=[]; br,ca=lin('#3a2417'),lin('#b06a2c'); F=([-1.2,-.80,-.55,-.2,.2,.6,1.2],[.70,.70,.68,.64,.62,.58,.52]); R_=[]
    for ray,nb,z in((.0,1,1.),(.34,7,1.),(.62,13,1.),(.84,19,1.)):                 # racines en quinconce
        for g in range(nb): a=2*math.pi*(g+.5*(nb%4==3)+rng.uniform(-.16,.16))/nb; R_.append((ray*math.sin(a),-ray*math.cos(a)))
    ANG=[]
    for i,(x,y) in enumerate(R_):
        ro=math.hypot(x,y); p=sur(A(x*.95,.06+y*1.02,.12+1.03*math.sqrt(max(.05,1-ro*ro)))); az=math.atan2(p[0],-(p[1]-.06)) if ro>.05 else rng.uniform(-3,3)
        cible=az
        if abs(az)<1.02: cible=np.sign(az if abs(az)>.02 else 1)*(1.02+.34*(1-abs(az)/1.02)+rng.uniform(-.05,.08))            # devant : les locks s'écartent, le visage reste dégagé
        court=abs(az)<.85 and ro>.55 and i%3==0                                   # quelques-unes tombent sur le front
        if court: cible=az*1.15
        cou_=1-ro; ry=1.09+.13*cou_+.05*(i%3); arr=float(B.ss1(1.6,2.8,abs(cible))); bas=(-.50-.30*arr+rng.uniform(-.20,.16)) if not court else rng.uniform(.33,.46); N=46; t=np.linspace(0,1,N)
        D=C=None; b0=A(math.sin(cible)*1.0*ry,.06-math.cos(cible)*1.05*ry,.42)
        if court: b0=A(math.sin(cible)*.99,.06-math.cos(cible)*1.09,.62)
        haut=p+nor(p)*(.13+.05*rng.uniform()); P0=np.array([p-nor(p)*.03,p+nor(p)*.07,haut+unit(b0-p)*A(1,1,0)*.12,(haut+b0)/2+unit(A(b0[0],b0[1],1.2))*(.17-.10*court),b0,b0+A(.02*np.sign(b0[0]),.02,(bas-b0[2])*.55),A(b0[0]*(1.0+.02*(i%2)),b0[1]+.05*arr,bas)])
        from scipy.interpolate import PchipInterpolator,CubicSpline
        l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P0,axis=0),axis=1))]; X=CubicSpline(l/l[-1],P0)(t); W=np.array([rayon_(q) for q in X]); m=(W<1.055)&(t>.10); X[m]=np.array([sur(q,.06) for q in X[m]]) if m.any() else X[m]
        for _ in range(3): X[1:-1]=(X[:-2]+2*X[1:-1]+X[2:])/4
        X=X+np.stack([np.sin(t*9+i)*.014,np.cos(t*8+i*2)*.014,0*t],1)*t[:,None]; w=.062*rng.uniform(.88,1.14)*(1+.10*np.sin(t*N*.62+i)+.05*np.sin(t*N*1.4+i*3))*np.clip(t*10+.55,0,1)*np.clip((1-t)*9+.42,0,1)
        co=degrade(N,br*rng.uniform(.8,1.5),(ca if i%5 else ca*1.25)*rng.uniform(.8,1.15),.66,.86) if i%4!=2 else np.tile(br*1.2,(N,1)); an=1-.35*(np.sin(t*N*.62+i)<-.55); L.append((X,w,w*.96,(.2,.3,.9),co*an[:,None]))
    s.nb_locks=len(L); return [dessous(s,n,I,(F[0],[q+.16 for q in F[1]]),'#0c0705',.012,.16,.0),teintees(L,n+'locks',I+2,rough=.65,spec=.25,M=10)]
def rayon_(q): return K.rayon(q)
@AC.acc
def short_large(s,larg=.20,long=.62):
    """short large type streetball : plus ample et plus long, jusqu'au genou"""
    q=objet(s,'bas'); v=q['v']; z0=v[:,2].copy(); t=B.ss1(4.95,3.48,z0)
    for sd in(-1,1): m=v[:,0]*sd>0; H,G=s.J['h',sd],s.J['k',sd]; c=np.stack([np.interp(z0[m],[G[2],H[2]],[G[i]+sd*(.10 if i==0 else 0),H[i]]) for i in range(2)],1); d=v[m,:2]-c; d[:,0]=np.where(d[:,0]*sd<0,d[:,0]*(1+.05*t[m]),d[:,0]*(1+(larg+.10)*t[m])); d[:,1]*=1+larg*t[m]; v[m,:2]=c+d
    # ourlet creux : l'intérieur du short remonte et reste sombre, on ne voit plus de disque autour du genou
    at=q['o'].data.attributes['rest'].data; R=np.empty(len(v)*3,np.float32); at.foreach_get('vector',R); R=R.reshape(-1,3); creux=np.zeros(len(v))
    for sd in(-1,1):
        m=np.where((v[:,0]*sd>0)&(z0<3.72))[0]; c=v[m][z0[m]<3.62,:2].mean(0); a=np.arctan2(v[m,1]-c[1],v[m,0]-c[0]); r=np.hypot(v[m,0]-c[0],v[m,1]-c[1]); b=((a+np.pi)/(2*np.pi)*24).astype(int)%24; mx=np.array([r[b==i].max() if (b==i).any() else r.max() for i in range(24)]); mx=(np.roll(mx,1)+mx+np.roll(mx,-1))/3; ro=r/mx[b]; creux[m]=B.ss1(.90,.70,ro)*(z0[m]<3.68)
    v[:,2]+=.75*creux; R[:,2]+=.9*B.ss1(.05,.35,creux); at.foreach_set('vector',R.ravel())
    v[:,2]-=long*B.ss1(5.0,3.48,z0)**1.15
@AC.acc
def chaine(s):
    """petite chaîne dorée sur le maillot"""
    P=[]; u=np.linspace(-1,1,46); X=.37*np.sin(u*1.35)/np.sin(1.35); Z=8.25-.62*(1-u**2)**.9; Q=np.array([AC.touche(s,s.dtop,A(a,.0,b),A(0,-1,0))+A(0,-.040,0) for a,b in zip(X,Z)]); s.lie(B.tubes([(Q,.044*(1+.30*np.sin(np.arange(46)*1.6)))],B.mat(s.n+'chaine','#facc15',rough=.25,spec=.9),s.n+'chaine',s.I+7),'chest')
def haut(x,y,z):
    """vagues souples irrégulières rose, orange et violet"""
    m=TE.manche(x,y,z); w=(x*3.1+z*1.3).op('SINE')*.16+(x*6.3-z*2.1+1.).op('SINE')*.07+(y*4.+z*2.).op('SINE')*.05; q=z+w; O=[]
    for a,b,c in((6.62,.075,'#ffb02e'),(6.38,.050,'#5b1a73'),(6.05,.110,'#ffb02e'),(5.72,.070,'#5b1a73'),(5.40,.120,'#ffb02e')): O.append(((q-a).abs().inf(b,.012),c))
    e=TE.bout(x,y,z)+w*.5; O=[(k*(1-m),c) for k,c in O]; return O+[(m*(e-.52).abs().inf(.07),'#ffb02e'),(m*(e-.74).abs().inf(.045),'#5b1a73'),(m*TE.bout(x,y,z).sup(1.0),'#5b1a73')]
def short(x,y,z):
    p=x.abs()+z*.15; w=(z*5.+y*2.).op('SINE')*.05; return [((p+w).sup(1.40),'#ec3f8f'),((p+w-1.40).abs().inf(.030),'#ffb02e'),(z.inf(3.60),'#ffb02e')]
TE.T['jordan']=dict(haut=haut,short=short,ch=TE.chausse('#ec3f8f','#2a1140'))
