"""Moteur des nouveaux persos : la base validée (../persos.py, ../post.py) est lue telle quelle, jamais modifiée.
On y branche seulement des réglages en plus (visage, coiffure, carrure, taille). Si la base change et qu'un branchement ne trouve plus sa place, erreur claire.
IMPORTANT : ne pas créer de __init__.py ici, sinon « import persos » ne trouverait plus ../persos.py."""
import os,sys,types
ICI=os.path.dirname(os.path.abspath(__file__)); D3=os.path.dirname(os.path.dirname(ICI))          # v2 : ../../ = dossier 3d, lu tel quel
for p_ in(ICI,D3):
    if p_ not in sys.path: sys.path.insert(0,p_)
def brancher(fichier,nom,R):
    t=open(os.path.join(D3,fichier),encoding='utf8').read()
    for a,b,n in R:
        if t.count(a)!=n: raise SystemExit('%s a changé : « %s » trouvé %d fois au lieu de %d'%(fichier,a[:70],t.count(a),n))
        t=t.replace(a,b)
    m=types.ModuleType(nom); m.__file__=os.path.join(D3,fichier); sys.modules[nom]=m; return m,t
# ------------------------------------------------------------------ base + réglages
B,src=brancher('persos.py','persos_base',[
    # v2, visages : mâchoire et joues en courbe (ov, ka, kf), nez en un seul morceau, cou réglable (cz_)
    ("gw-(gw-cw)*np.clip((gz-z)/(gz-cz),0,1)**1.02)","gw-(gw-cw)*np.clip((gz-z)/(gz-cz),0,1)**1.02 if 'ov' not in M else gw*np.maximum(1-np.clip((gz-z)/(gz-cz),0,1)**M['ov'][0],1e-4)**(1/M['ov'][1]))",1),    # ov : bas du visage en ovale au lieu de deux droites
    ("m=smax(smax(flanc,devant,.16),smax(arriere,dessous,.26),M['k'])","m=smax(smax(flanc,devant,M.get('kf',.16)),smax(arriere,dessous,M.get('ka',.26)),M['k'])",1),
    ("Tr((0,-.075,.62))","Tr((0,-.075,.62+s.c.get('cou_z',0.)))",1),
    # visage féminin à part (femme.py)
    ('def head_sdf(p,M=MACH):\n',"def head_sdf(p,M=MACH):\n    if 'femme' in M: return FEMME.tete(p,M)\n",1),
    ("hs=lambda p:head_sdf(p,HM)","hs=lambda p:head_sdf(p,HM); fem='femme' in HM",1),
    ('d=su(d,e,.08)',"d=su(d,e,.08) if not fem else FEMME.OREILLE(p,sd,oq,d)",1),
    ("o_=ss1(-1.62,-1.24,z)","bord=1-(1-masque)*(1-ss1(.08,.48,np.abs(x))*ss1(-1.85,-1.40,z)) if fem else masque; o_=ss1(-1.62,-1.24,z)",1),            # femme : pas de trait le long de la mâchoire, une ombre à la place
    ("        s.v0=v.astype(float);","        if fem: ml=.86*ss1(1.12,.78,(x/.182)**2+((z+.768+.12*np.abs(x)*(z>-.76))/.090)**2)*(y<-.6); col[:]=col*(1-ml[:,None])+lin(c['lip'])*ml[:,None]\n        if fem: col*=(1-.30*ss1(-1.02,-1.16,z+.42*np.clip(y+.55,0,1))*ss1(-1.75,-1.20,z)*ss1(.42,.10,y)*(1-masque))[:,None]*np.array([1,.97,1.])\n        s.v0=v.astype(float);",1),
    # v2, yeux : l'ancien oeil devient le blanc (même forme, même taille, même contour), l'iris glisse dessus, même reflet
    ("s.eye[sd]=obj(n+'eye',ev,ef,ch.mink,I+3);","s.eye[sd]=obj(n+'eye',ev,ef,mbl,I+3); s.iris[sd]=obj(n+'iris',np.zeros((IR*IS+1,3)),IRIS_F,miris,I+3,IRIS_C); P.append(s.iris[sd]);",1),
    ("s.eye={};s.gl={}","s.eye={};s.iris={};miris=mat(n+'iris',vcol=True,rough=.12); s.gl={}",1),
    ("mbl=mat(n+'blanc','#e9e2d2',emit=.35)","mbl=mat(n+'blanc',c.get('blanc','#e4d8c8'),emit=.30)",1),
    ("setv(s.eye[sd],s.ev*A(es*(1-.16*bl),1+.10*bl,es*(1-.04*bl))+c+g2);","setv(s.eye[sd],s.ev*A(es,1,es)+c); setv(s.iris[sd],IRIS(s,e,es)+c);",1),
    ("s.blanc[sd].hide_render=not s.montre_blanc;","s.montre_blanc=False; s.blanc[sd].hide_render=True;",1),
    ("setv(s.gl[sd],s.gv*es*(1-.15*bl)+c+A(.045-.030*bl,-.066-.004*bl,(.065-.05*bl)*es)+g*(1-bl)+g2*bl)","setv(s.gl[sd],s.gv*es+c+A(.040+.045*np.clip(e['gx'],-1.1,1.1)*s.ox,-.068,.060*es))",1),
    # tête : proportions, nez, yeux, oreilles, joues
    ('for s in(-1,1): d=su(d,ell(p,(s*.44,-.50,-.30),(.32,.30,.24)),.22)',"jo=M.get('joue',(1,1,0))\n    for s in(-1,1): d=su(d,ell(p,(s*.44*jo[0],-.50,-.30+jo[2]),(.32*jo[1],.30*jo[1],.24*jo[1])),.22)",1),
    ('d=ss(d,ell(p,(s*.37,-1.075,-.03),(.36,.215,.29)),.13); d=ss(d,ell(p,(s*.36,-.975,-.02),(.2,.13,.17)),.12)',"ec=M.get('ecart',.36); d=ss(d,ell(p,(s*(ec+.01),-1.075,-.03),(.36,.215,.29)),.13); d=ss(d,ell(p,(s*ec,-.975,-.02),(.2,.13,.17)),.12)",1),
    ('no=su(cone(p,(.006,-.835,.20)',"no=NEZ(p,HM) if 'nez' in HM or 'nezf' in HM else su(cone(p,(.006,-.835,.20)",1),
    ('no=su(no,ell(p,(.112,-.965,-.41),(.105,.10,.076)),.014); no=su(no,ell(p,(-.127,-.965,-.41),(.095,.10,.072)),.014);',"no=no if 'nez' in HM or 'nezf' in HM else su(su(no,ell(p,(.112,-.965,-.41),(.105,.10,.076)),.014),ell(p,(-.127,-.965,-.41),(.095,.10,.072)),.014);",1),
    ('.055-.035*ss1(-.27,-.38,p[...,2]))\n',".055-.035*ss1(-.27,-.38,p[...,2]))\n        if 'barbe' in c: d=d-c['barbe'].get('vol',.05)*BARBE(p[...,0],p[...,1],p[...,2],c,HM)\n        if 'crane' in c: d=smax(d,(p[...,2]+c['crane'][2]*p[...,0]**2-c['crane'][0])*.95,c['crane'][1])\n",1),
    ('e=ell(p,(sd*.99,.08,-.05),(.13,.24,.32))',"oq=c.get('oreille',1.); e=ell(p,(sd*(.96+.03*oq),.08,-.05),(.13*oq,.24*oq,.32*oq))",1),
    ("HM=dict(MACH,**c.get('machoire',{}))","HM=dict(MACH,**c.get('machoire',{})); s.OT=OT+A(0,0,c.get('cou_z',0.)); s.HM=HM; s.TT=np.array(c.get('tete',(1,1,1)),float); s.ec=HM.get('ecart',.36); s.ox,s.oz,s.inc=c.get('oeil',(1,1,0)); s.sb,s.sz=c.get('sourcil',(1,0)); s.lev=c.get('levres',1.)",1),
    ('dessous=(cz+.01+(','dessous=(cz+M.get("rc",0.)*ax**2+.01+(',1),
    ('(a*.85,.135,.125)),.06),.12)','(a*.85,.135,.125)),.06),M.get("km",.12))',1),
    ('+.016*nt),(zu+zl)/2]','+.016*nt+TR_(s,op)*(1-np.abs(t)**16)),(zu+zl)/2]',1),
    ('pr=.24+.30*op','pr=(.24 if not fem_(s) or op else .50)+(.30 if not fem_(s) else 0.)*op',1),
    ('ch.mskin,I+1,np.c_[col,masque])','ch.mskin,I+1,np.c_[col,bord])',1),
    ('en=.35 if op else .9-.45*nt','en=.35 if op else .9-.45*nt-(.42 if s.lev>1.3 else 0)',1),
    ('dn=cou_sdf(p*HS+OT.astype(np.float32)','dn=cou_sdf(p*np.float32(HS*s.TT)+s.OT.astype(np.float32)',1),
    ('s.rest=v*HS+OT','s.rest=v*HS*s.TT+s.OT',1),
    ('mix(np.maximum(line*(z>(.45 if not tr else .60))',"mix(DENSITE(x,y,z,c,G) if 'fondu' in c else np.maximum(line*(z>(.45 if not tr else .60))",1),
    ("if c.get('beard'):\n            bq=","if 'barbe' in c:\n            bq=BARBE(x,y,z,c,HM)\n            for _ in range(2): bq=.5*bq+.5*(G@bq)\n            mix(np.clip(bq*c['barbe'].get('d',.93)*GRAIN(len(v),bq),0,1),hc*.75)\n        if c.get('beard')=='bouc':\n            bq=",1),
    ("ev,ef=mesh(ell(q,(0,0,0),(.135,.07,.17)),ql,qh)","ev,ef=mesh(ell(q,(0,0,0),(.135,.07,.17)),ql,qh); ev=ev*np.float32([s.ox,1,s.oz])",1),
    ("if c['hair']=='boucles':\n","if c['hair'] in COIFFES: P+=COIFFES[c['hair']](s,ch,n,I,rng,c)\n        elif c['hair']=='boucles':\n",1),
    ("s.parts=P\n","\n        if c.get('cils'): s.cils={sd:obj(n+'cils',np.zeros((12*6,3)),tube_faces(12,6),ch.mink,I+3) for sd in(-1,1)}; P+=list(s.cils.values())\n        if fem: P+=FEMME.prepare(s,ch,n,I)\n        s.parts=P\n",1),
    # expressions : petit réglage personnel ajouté à toutes les expressions
    ("e=dict(s.ZERO,**E); w,mo=","e=dict(s.ZERO,**E); [e.__setitem__(k,e[k]+v_*(.5 if k in('lu','ll') and E.get('es',1)>1.05 else 1)) for k,v_ in s.ch.c.get('repos',{}).items()]; w,mo=",1),
    ('ex=sd*.36; ey=','ex=sd*s.ec; ey=',1),
    ('rx,rz=.166*max(es,1),.204*max(es,1)','rx,rz=.166*max(es,1)*s.ox,.204*max(es,1)*s.oz',1),
    ("+(e['ls']*xx*sd*(1 if sg>0 else -.35))","+((e['ls']+(-s.inc if sg>0 else s.inc*2.2))*xx*sd*(1 if sg>0 else -.35))",1),
    ("R.append(R[-1]+A(0,.05,.0)); setv(D[sd],np.vstack(R))","R.append(R[-1]+A(0,.05,.0)); setv(D[sd],np.vstack(R)); s.poser_cils(sd,R[-2],rx) if sg>0 and hasattr(s,'cils') else None",1),
    ("ru=.030*prof","ru=s.lev*.030*prof",1),("rl=.040*prof","rl=s.lev*.040*prof",1),
    ("xb=sd*(.145-.035*max(0,-e['bi'])*6*.5+.49*t_); zb=.245+","xb=sd*(.145+.6*(s.ec-.36)-.035*max(0,-e['bi'])*6*.5+.49*t_*s.ch.c.get('sourcil_l',1.)); zb=.245+s.sz+",1),
    ("setv(s.brow[sd],sweep(np.c_[xb,s.S(xb,zb,(.004+.02*max(0,-e['bi'])*4*(1-t_))*(1-nt)-.012*nt),zb],rs*(.62-.12*nt),rs))","rs=rs*s.sb; setv(s.brow[sd],sweep(np.c_[xb,s.S(xb,zb,(.004+.02*max(0,-e['bi'])*4*(1-t_))*(1-nt)-.012*nt),zb],rs*(.62-.12*nt),rs))",1),
    ("    def pose(s,E):\n","    def poser_cils(s,sd,L,rx):\n        L=L if sd>0 else L[::-1]; k=np.linspace(4,14,10); P=np.array([L[int(q)]*(1-q%1)+L[min(14,int(q)+1)]*(q%1) for q in k]); b=P[-1]; P=np.vstack([P,b+A(sd*.030,-.004,.016),b+A(sd*.062,.004,.044)])+A(0,-.012,.006); r=np.interp(np.arange(12),[0,7,10,11],[.006,.020,.018,.004]); setv(s.cils[sd],sweep(P,r,None,6))\n    def pose(s,E):\n",1),
    ("@Matrix.Scale(HS,4); s.HD=HD","@Matrix.Scale(HS,4)@Matrix.Diagonal((*s.face.TT,1)); s.HD=HD",1),
    # tenue
    ("d=ss(d,np.maximum((np.hypot(x/.415,(y-.07)/.39)-1)*.40,7.95-z),.03)\n","d=ss(d,np.maximum((np.hypot(x/.415,(y-.07)/.39)-1)*.40,7.95-z),.03)\n            if c.get('colv'): d=ss(d,np.maximum(np.maximum((np.abs(x)-(z-7.74)*.62)*.85,y+.02),7.6-z),.02); s.colv(col_)\n",1),
    ("s.lie(tubes([(R,.066)],mrib,n+'col',I+5),'chest')","R=s.vcol if c.get('colv') else R; s.lie(tubes([(R,c.get('ep_col',.066))],mat(n+'colm',c.get('col',c['topd']),rough=.9),n+'col',I+5),'chest')",1),
    ("if sweat: pk=np.maximum","if sweat and c.get('zip'): d=ss(d,ell(p,(0,.05,8.78),(.42,.40,.42)),.05)\n        elif sweat: pk=np.maximum",1),
    ("mat(n+'chauss','#f4f6f8'","mat(n+'chauss',c.get('chaussettes','#f4f6f8')",1),
    ("        s.pieds(); s.mains()\n","        s.pieds(); s.mains(); getattr(s,'apres',lambda:0)()\n",1),
    # chaussures : simple couture au ras de la semelle à la place de la virgule latérale (aucun signe qui rappelle une marque)
    ("yy=np.linspace(.36,-.62,12); zz=-.20+.20*np.sin(np.linspace(0,1,12)*np.pi*.95)*(1-np.linspace(0,1,12)*.5)","yy,zz=(np.linspace(.30,-.78,12),np.full(12,-.255)) if 'cle' in c else (np.linspace(.36,-.62,12),-.20+.20*np.sin(np.linspace(0,1,12)*np.pi*.95)*(1-np.linspace(0,1,12)*.5))",1),
])
import numpy as np
IR,IS=9,36
def _iris():
    F=[]; C=[]; lin=lambda h:np.where((c:=np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]))<=.04045,c/12.92,((c+.055)/1.055)**2.4); br,fo,pu=lin('#48250f'),lin('#1d0d07'),lin('#0a0504')
    for i in range(IR):
        u=(i+1)/IR; k=np.clip((u-.42)/.10,0,1); b=np.clip((u-.78)/.18,0,1); C+=[(pu*(1-k)+br*k)*(1-b)+fo*b]*IS
        if i: F+=[((i-1)*IS+j,(i-1)*IS+(j+1)%IS,i*IS+(j+1)%IS,i*IS+j) for j in range(IS)]
    n=IR*IS; F+=[(n,(j+1)%IS,j) for j in range(IS)]; return F,np.array(C+[pu])
def IRIS(s,e,es):
    """iris : 67 % de la largeur de l'oeil, posé sur le blanc ; le haut passe sous la paupière (pas d'air surpris)"""
    a,b,d=.135*s.ox*es,.170*s.oz*es,.070; rx,rz=.67*.135*s.ox,.144*s.oz; t=np.arange(IS)/IS*2*np.pi; u=np.repeat((np.arange(IR)+1)/IR,IS); x=np.r_[u*np.tile(np.cos(t),IR),0]*rx+np.clip(e['gx'],-1.1,1.1)*.045*s.ox; z=np.r_[u*np.tile(np.sin(t),IR),0]*rz+.014+np.clip(e['gz'],-1,1)*.035
    r=np.sqrt((x/a)**2+(z/b)**2); k=np.minimum(1,.965/np.maximum(r,1e-6)); x,z,r=x*k,z*k,r*k; return np.c_[x,-d*np.sqrt(np.clip(1-r*r,0,1))-.0045,z]
def NEZ(p,M):
    if 'nezf' in M: return femme.nez(p,M['nezf'])
    """nez en un seul volume : arête continue depuis l'entre-deux-yeux, pointe et ailes à la même hauteur. l longueur, w largeur, p avancée, pt dos, b bosse, r pointe, u pointe relevée, ar relief de l'arête, az hauteur des ailes"""
    ell,cone,su=B.ell,B.cone,B.su; q=dict(dict(l=0,w=1,p=0,pt=1,b=0,r=1,u=0,ar=.035,az=.030),**M['nez']); zt=-.355-q['l']; yt=-1.0-q['p']
    a,b_,c_=(0,-.835-q['ar']*.6,.22),(0,-.935-q['p']*.45-q['b']-q['ar'],-.10),(0,yt+.012,zt+q['u']); rp=q['pt']
    no=su(cone(p,a,b_,.080*rp,.078*rp),cone(p,b_,c_,.078*rp,.104*q['r']),.10)
    for sd in(-1,1): no=su(no,ell(p,(sd*.104*q['w'],yt+.050,zt-.052+q['az']+q['u']*.4),(.092*(.55+.45*q['w']),.098,.072*(.6+.4*q['w']))),.050)
    if q.get('fond'): no=su(no,ell(p,(0,yt+.140,zt-.010),(.150*q['w'],.115,.090)),.045)          # relie les ailes du nez à la joue (aucun jour de profil)
    if q.get('pont'): no=su(no,ell(p,(0,-.86,-.10),(.070,.21,.28)),.04)          # remplit l'arrière de l'arête : aucun trou entre le nez et la joue de profil
    return no
def GRAIN(n,q,s=3):
    """poils courts : léger grain, seulement là où c'est à moitié rasé"""
    g=np.random.default_rng(s).normal(0,1,n); return 1+.16*np.clip(g,-1.5,1.5)*np.clip(1-np.abs(2*np.asarray(q)-1),0,1)
def ONDE(y,z,s=0.): return .5*np.sin(9.1*y+4.3*z+s)+.3*np.sin(17.3*z-11.2*y+1.7+s)+.2*np.sin(31.*y+23.*z+s)
def BARBE(x,y,z,c,M):
    """barbe : bord haut en courbe, large fondu irrégulier sur la joue, aucun bord droit"""
    ss1=B.ss1; b=c['barbe']; ax=np.abs(x); o=ONDE(y,z)*.035; haut=np.interp(y,[-1.,-.85,-.70,-.55,-.40,-.25,-.10,.05],[-.66,-.66,-.665,-.64,-.56,-.42,-.22,-.05]).astype(np.float32)+b.get('h',0.)+o; f=b.get('fondu',.24)
    P=np.stack([x,y,z],-1).astype(np.float32); mach=np.maximum(ss1(.16*b.get('loin',1.),.05*b.get('loin',1.),np.abs(B.mach_sdf(P,M))),ss1(-.45,-.62,y))
    d=ss1(haut+f*.75,haut-f,z)**1.15*ss1(.24,-.14,y)*mach*ss1(-1.50,-1.26,z)
    patte=ss1(.34,-.35,z)**1.2*ss1(-.60+.12*(z+.3),-.26+.12*(z+.3),y+o)*ss1(.04,-.12,y)*ss1(.5,.7,ax)*b.get('patte',1.)*ss1(-.85,-.45,z); d=np.maximum(d,patte)
    m_=ss1(.46,.20,ax)*ss1(-.455-.55*ax**1.6,-.565-.55*ax**1.6,z)*(z>-.84)*ss1(-.55,-.70,y)*b.get('mou',1.); d=np.maximum(d,m_)
    lev=ss1(1.0,1.55,(x/(.205))**2+((z+.765)/.070)**2); d=d*np.where(y<-.55,lev,1)
    return d*ss1(.45,.05,z)
def DENSITE(x,y,z,c,G):
    """cheveux rasés peints sur le crâne. f : lf ligne du front, ls/lb hauteur où commence le dégradé (côtés/arrière), w longueur du dégradé, yt tempe, net : contour net"""
    ss1=B.ss1; f=dict(dict(lf=.60,ls=.55,lb=.45,w=.60,yt=-.50,net=.05,g=1.,co=.10,irr=0.),**c['fondu']); ax=np.abs(x)
    if 'ligne' in f: L=np.interp(y,f['ligne'][0],f['ligne'][1])+f.get('v',0)*ax*ss1(.35,.80,y); cote=ss1(L-f['w'],L,z)*ss1(f['yt']-f.get('dt',.10),f['yt']+f.get('dt',.10)*.6,y+.25*(z-.35)**2+.02*ONDE(y,z,2.))
    else: L=f['ls']+(f['lb']-f['ls'])*ss1(.05,.80,y); cote=ss1(L-f['w'],L,z)**f['g']*ss1(f['yt']-f.get('dt',.05),f['yt']+f.get('dt',.05),y+.30*(z-.45)**2)
    front=ss1(f['lf']-f['net'],f['lf']+f['net'],z+f['irr']*(np.sin(x*19+1)*.5+np.sin(x*37+.4)*.3+np.sin(x*61)*.2)+f['co']*ss1(.45,.70,ax)-f.get('pic',0)*np.exp(-(x/.16)**2)*-1)*(y<f['yt']+.10)
    q=np.maximum(cote,front)
    for _ in range(f.get('flou',3)): q=.5*q+.5*(G@q)
    return np.clip(q*f.get('d',1.)*GRAIN(len(x),q),0,1)
import coiffures,femme
B.FEMME=femme
IRIS_F,IRIS_C=_iris(); B.IRIS,B.IRIS_F,B.IRIS_C,B.IR,B.IS=IRIS,IRIS_F,IRIS_C,IR,IS
B.TR_=lambda s,op:0. if op or s.lev<=1.3 else (.036+.9*max(0,s.HM['femme'].get('lev',0))+.05*max(0,s.lev-2.05) if 'femme' in s.HM else .020)          # trait de bouche toujours devant les lèvres
B.fem_=lambda s:'femme' in s.HM
B.NEZ,B.BARBE,B.DENSITE,B.GRAIN,B.COIFFES=NEZ,BARBE,DENSITE,GRAIN,coiffures.COIFFES
exec(compile(src,os.path.join(D3,'persos.py'),'exec'),B.__dict__)
coiffures.init(B); femme.init(B)
import accessoires; accessoires.init(B)
from mathutils import Matrix,Vector
A=B.A
class Perso(B.Char):
    """perso complet = config (fiche .py). k = taille / 1,80 m ; carrure = dict(ep épaules, tx torse, ta taille, ha hanches, ty profondeur, br bras, cu jambes, ventre, buste)"""
    sans_cordon=False          # True : cordon laissé tel quel (gain de temps quand il est hors champ)
    def __init__(s,cfg,id=1):
        s.nom=cfg['nom']; s.k=cfg['taille']/1.80*10.2/(10.2+cfg.get('cou_z',0.)); super().__init__(dict(cfg,id=id,name=cfg['cle']+'_'))
    def colv(s,C):
        """col en V : l'encolure ronde descend en pointe devant ; le tracé est posé sur le tissu plus tard"""
        s.vcol=C.copy(); f=np.clip(1-np.abs(C[:,0])/.40,0,1)*(C[:,1]<.05); s.vcol[:,2]+=.012-.50*f; s.vcol[:,1]-=.13*f**.8+.0
    def apres(s):
        c=s.c
        for a in c.get('accessoires',()): accessoires.TOUS[a[0]](s,*a[1:])
        q=dict(dict(ep=1,tx=1,ta=1,ha=1,ty=1,br=1,cu=1,ventre=0,buste=0),**c.get('carrure',{})); J=s.J; J0={k:np.array(v) for k,v in J.items()}; ss1=B.ss1
        zk=[4.4,5.5,6.25,7.2,7.95,8.30]; kx=[q['ha'],q['ha'],q['ta'],q['tx'],q['ep'],1]; ky=[1,(1+q['ty'])/2,q['ty'],q['ty'],q['ty'],1]
        def F(v):
            v=np.asarray(v,float); x,y,z=v.T; sx=np.interp(z,zk,kx); sy=np.interp(z,zk,ky); T=np.stack([x*(sx-1),(y-.03)*(sy-1),0*z],1)
            T[:,1]-=q['ventre']*np.exp(-(x/.62)**2-((z-6.05)/.62)**2)*ss1(.1,-.25,y); T[:,0]+=np.sign(x)*q['ventre']*.35*np.exp(-((z-6.0)/.6)**2)*ss1(.2,.7,np.abs(x))
            T[:,1]-=q['buste']*np.exp(-((np.abs(x)-.40)/.32)**2-((z-7.38)/.36)**2)*ss1(0,-.3,y)
            m=ss1(5.7,4.7,z); L=np.zeros_like(v)
            for sd in(-1,1):
                H,K,An=J0['h',sd],J0['k',sd],J0['a',sd]; ax=np.stack([np.interp(z,[An[2],K[2],H[2]],[An[i],K[i],H[i]]) for i in range(2)],1); w=(x*sd>0)*np.interp(z,[.9,1.5],[0,1]); rad=(v[:,:2]-ax)*(q['cu']-1); rad[:,0]*=ss1(.0,.25,np.abs(x)); L[:,:2]+=w[:,None]*rad
            D=T*(1-m)[:,None]+L*m[:,None]
            for sd in(-1,1):
                S,E,W=J0['s',sd],J0['e',sd],J0['w',sd]; u=B.unit(E-S); t=(v-S)@u; r=v-S-np.outer(t,u); da=np.linalg.norm(v-S-np.outer(np.clip(t,0,9),u),axis=1); a=ss1(-.15,.55,t)*ss1(.95,.62,da)*(x*sd>.6); M_=np.zeros_like(v); M_[:,0]=S[0]*(q['ep']-1); M_+=r*(q['br']-1)*np.interp(t,[0,.3,3.0,3.3],[.6,1,1,.0])[:,None]; D=D*(1-a)[:,None]+M_*a[:,None]
            return v+D
        for w in s.skinned: w['v']=F(w['v'])
        import tenues; tenues.habiller(s)
        for sd in(-1,1):
            for j in 'sew': J[j,sd]=J[j,sd]+A(J0['s',sd][0]*(q['ep']-1),0,0)
        if 'main' in c:
            for sd in(-1,1):
                for _,o in s.hand[sd]: B.setv(o,B.getv(o)*c['main'])
        if 'pied' in c:
            for sd in(-1,1): s.foot[sd]=[(o,v*np.array([1,c['pied'],1])) for o,v in s.foot[sd]]; [B.setv(o,v) for o,v in s.foot[sd]]
    def pose(s,P,peau=True):
        super().pose(P,peau); [c.poser() for c in getattr(s,'cordons',()) if peau and not s.sans_cordon]; s.S_=None; l=Vector(P.get('loc',(0,0,0))); g_=s.c.get('gabarit',(1,1)); S=Matrix.Translation(l)@Matrix.Diagonal((s.k*g_[0],s.k*g_[0],s.k*g_[1],1))@Matrix.Translation(-l); vu=set()
        for q in s.skinned: q['o'].matrix_world=S; vu.add(q['o'].name)
        for o in s.tout():
            if o.name not in vu: vu.add(o.name); o.matrix_world=S@o.matrix_world
        s.HD=S@s.HD; s.world={k:np.array(S@Vector(v)) if len(v)==3 else np.array(S)@v for k,v in s.world.items()}
def fiche(cle):
    import importlib.util as u; q=u.spec_from_file_location('fiche_'+cle,os.path.join(ICI,cle,'fiche.py')); m=u.module_from_spec(q); q.loader.exec_module(m); return m.PERSO
GROUPES=(('ancien','yanis','ines','karim','theo'),('enzo','kevin','lucas','moussa','jordan'),('sofiane','aminata','nassim','ibrahim','linh'),('chloe','fatou','samira','wei','mathis'))
def scene(ech=14):
    """la scène validée (city de nuit, lumières, caméra), sans Mehdi ni Rayan"""
    import scene as Sc; g=Sc.Char; Sc.Char=lambda c:None; s=Sc.Scene(ech); Sc.Char=g; s.ball((0,-900,0)); return s
# ------------------------------------------------------------------ style encre + trames : même code, jusqu'à 8 persos sur une image
def style(L=1080,Ht=1920,seuils={},fin=5,doux=()):
    m,t=brancher('post.py','post_%dx%d'%(L,Ht),[('W,H=1080,1920','W,H=%d,%d'%(L,Ht),1),("(idx<30)","(idx<90)",3),("<30)","<90)",2),("plats(p); p['Object Index']=cv2.medianBlur(np.round(p['Object Index'])","plats(p); q_=np.round(p['Object Index']); p['Fin']=((q_%10==0)&(q_>=10)&(q_<90)).astype(np.float32); p['Object Index']=cv2.medianBlur(np.round(p['Object Index'])",1),("return e*(.12+.88*far),en*sst(34,9,zm),tete","fin=1-cv2.dilate(p['Fin']*(1-(z>cv2.erode(np.where(idx%10==1,z,1e6).astype(np.float32),np.ones((7,7),np.uint8))*1.012).astype(np.float32)),np.ones((FINK,FINK),np.uint8)) if 'Fin' in p else 1.; return e*(.12+.88*far)*fin,en*sst(34,9,zm)*fin*(1-((idx%10==1)&np.isin(idx//10,DOUX)))*(1-.42*((idx%10==2)&np.isin(idx//10,DOUX))),tete",1),('hd=sst(-.05,.05,hl*.62-HC)*','hd=sst(-.05,.05,hl*(.62-.20*np.isin(idx//10,DOUX))-HC)*(1-.45*np.isin(idx//10,DOUX))*',1),('ds=dots*(','ds=dots*(1-((k10==1)&np.isin(idx//10,DOUX)))*(',1),('SE=np.where(idx<20,.085,.026)','SE=SEUILS[np.clip(idx//10,0,9).astype(int)]',1)]); T=np.full(10,.026,np.float32)
    for k,v in seuils.items(): T[k]=v
    m.SEUILS=T; m.FINK=fin; m.DOUX=list(doux); exec(compile(t,m.__file__,'exec'),m.__dict__); return m
def seuil(c):
    if 'seuil' in c: return c['seuil']
    h=B.lin(c['hc'])*.8; return float(max(.03,min(h@[.2126,.7152,.0722]*1.9+.012,.55*(B.lin(c['skin'])@[.2126,.7152,.0722]))))
