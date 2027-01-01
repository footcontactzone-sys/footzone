"""GROS PLAN (31/12, demandes de Kilyan) : ce qu'on ajoute à un perso quand son visage remplit l'image.
    import gros_plan; p=P_('yanis',**gros_plan.reglages('yanis'))        # nez dessiné, intérieur des oreilles, cheveux mats à mèches fines
    gros_plan.visage(p)          # une seule ombre douce, sourcils souples, mâchoire sans creux, poils de barbe (encrage.py)
Rien ne change pour les autres scènes tant qu'on ne l'appelle pas."""
import importlib,math
import numpy as np
A=lambda *v:np.array(v,float)
NEZ=dict(yanis=(-.395,.92,.33,.95,1.1,1.,1.),sofiane=(-.395,1.0,.33,.95,1.1,1.,1.))          # hauteur du bout, largeur, longueur de l'ombre, force, reflet, côté, narines
CHEVEUX=dict(yanis='espagnol_fin')
def prepare():
    """enregistre les coiffures fines (une fois les persos chargés)"""
    import commun3 as C3; from coiffures import dirs,ligne,flux,effile,nor
    K,B,teintees,lin=C3.K,C3.B,C3.teintees,C3.lin
    if 'espagnol_fin' in K.COIFFES: return
    def espagnol_fin(s,ch,n,I,rng,c):
        """même coupe que « espagnol », en mèches trois fois plus fines, mates, de plusieurs bruns"""
        L=[]; F=([-1.2,-.7,-.5,.1,.45,.8,1.2],[.66,.62,.56,.48,.22,-.22,-.40]); b=lin(c['hc']); T=[b*np.array(k) for k in((.75,.75,.78),(1.,1.,1.),(1.5,1.42,1.32),(2.1,1.92,1.7),(1.2,1.15,1.1))]; g=np.random.default_rng(11); G={}
        for i,p in dirs(3600,-.55):
            e=p[2]-ligne(p,F)-.55*abs(p[0])*float(B.ss1(.35,.80,p[1])); y=p[1]; av=float(B.ss1(.72,.20,y))
            if e<0: continue
            k=float(B.ss1(-.02,.30+.38*(1-av),e)); q=tuple(np.round(p/.17).astype(int)); G.setdefault(q,(g.normal(0,.19,3),g.uniform(.82,1.18),g.uniform(.80,1.2),int(g.integers(5)))); j0,l0,h0,t0=G[q]; j=j0+rng.normal(0,.075,3)          # les mèches voisines partent ensemble : ça fait des touffes, pas un balai
            if av>.5 and e<.07 and rng.uniform()<.45: continue
            if av<.6 and rng.uniform()>.35+.70*k: continue
            LL=((.28+.36*k)*av+(.16+.34*k)*(1-av))*l0*rng.uniform(.82,1.15); LL*=1-.58*float(B.ss1(.42,.02,e)*B.ss1(-.45,-.75,y)); fl=lambda q,t,j=j,av=av:np.array([.10*np.sign(q[0])*av-.35*q[0]*(1-av)+j[0],-1.*av+.25*(1-av)+j[1]*.3,-.15*av-1.*(1-av)]); h=(.022+.112*k*av+.045*k*(1-av))*h0*rng.uniform(.80,1.12); P=flux(p,fl,LL,lambda t,h=h:.008+h*math.sin(min(1,t*1.2+.14)*math.pi*.82),13,.30 if av>.5 else -9,(.030,5,rng.uniform(0,6)))
            lim=.545+.28*(l0-1)+.10*(h0-1)-.03*abs(p[0])+rng.normal(0,.022)          # frange courte et irrégulière : les sourcils levés restent toujours visibles
            if P[-1][2]<lim and P[-1][1]<-.35 and abs(P[-1][0])<.80:
                b_=next((v for v in range(1,13) if P[v][2]<lim and P[v][1]<-.35),12)
                if b_<4: continue
                u=np.linspace(0,b_,13); P=np.stack([np.interp(u,np.arange(13),P[:,a_]) for a_ in range(3)],1)
            w=(.0105+.0150*k)*rng.uniform(.75,1.25); L.append((P,effile(13,w*.75,.5,.10),effile(13,w,.5,.10),nor(P[6]),T[t0 if rng.uniform()<.6 else rng.integers(5)]*rng.uniform(.85,1.18)))
        return [C3.dessous(s,n,I,F,c['hc'],.035,.30),teintees(L,n+'meches',I+2,rough=.92,spec=.06,M=5,fin=True)]
    K.COIFFES['espagnol_fin']=espagnol_fin
def reglages(c,sans=(),avant=(),**k):
    prepare(); import garcons; q=garcons.config(c)
    a=list(avant)+[x for x in q.get('accessoires',[]) if x[0] not in tuple(sans)+('nez_relief','dessin_oreille','oreille_douce','oreille_propre')]+[('nez_relief',*NEZ.get(c,(-.38,1.,.32,.9,1.,1.,1.))),('oreille_propre',),('oreille_douce',1.),('dessin_oreille',.0075)]
    r=dict(accessoires=a,**k)
    if c in CHEVEUX: r['hair']=CHEVEUX[c]
    if 'barbe' in q: r['barbe']=dict(q['barbe'],d=q['barbe'].get('d',.93)*.45,fondu=q['barbe'].get('fondu',.24)*1.6)          # fond léger et bord fondu : ce sont les poils qui font la barbe
    return r
def visage(p,poils=5200):
    """à appeler une fois, juste après P_ : tous les réglages validés pour un visage en gros plan"""
    if getattr(p,'gp_fait',0): return p
    p.gp_fait=1; p.gros_plan=1; p.face.sourcil_doux=1; p.c['sourcil_l']=p.c.get('sourcil_l',1.)*.94; mat_(p); machoire(p); barbe(p,poils); return p
def machoire(p,force=.70):
    """comble en douceur le creux entre le bas de l'oreille et l'angle de la mâchoire"""
    from scipy.ndimage import gaussian_filter,map_coordinates,maximum_filter1d
    f=p.face; v=f.v0; x,y,z=v.T; r=np.hypot(x,y); az=np.degrees(np.arctan2(np.abs(x),-y)); ZB=np.arange(-1.20,.301,.03); AB=np.arange(40,131,5.); R=np.zeros((len(AB),len(ZB)))
    for i,a in enumerate(AB):
        m=np.abs(az-a)<3.5
        for j,zz in enumerate(ZB):
            q=m&(np.abs(z-zz)<.022); R[i,j]=r[q].max() if q.any() else np.nan
        ok=~np.isnan(R[i]); R[i]=np.interp(ZB,ZB[ok],R[i][ok])
    R0=R.copy(); oreille=ZB>-.30
    for i in range(len(AB)):          # enveloppe convexe du profil : du lobe jusqu'au bas de la mâchoire
        h=[]
        for q in zip(ZB,R[i]):
            while len(h)>1 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(q[0]-h[-2][0])>=0: h.pop()
            h.append(q)
        R[i]=np.interp(ZB,*np.array(h).T)
    D=gaussian_filter(np.clip(R-R0,0,.16),(1.,1.3)); w=B1(-1.12,-.86,z)*B1(-.20,-.36,z)*B1(48,66,az)*B1(128,108,az); d=map_coordinates(D,[(az-AB[0])/5,(z-ZB[0])/.03],order=1,mode='nearest')*w*force; d*=(r>.45); v[:,0]+=x/r*d; v[:,1]+=y/r*d; p.gp_machoire=float(d.max()); print('MACHOIRE',p.c['name'],round(p.gp_machoire,3),flush=True)
def B1(a,b,t): t=np.clip((np.asarray(t,float)-a)/(b-a),0,1); return t*t*(3-2*t)
def barbe(p,n=5200):
    """petits poils semés sur la peau ; ils suivent la bouche et la mâchoire (encrage.py les dessine)"""
    if 'barbe' not in p.c: return
    gl=type(p.face).__init__.__globals__          # le moteur du perso (persos.py adapté par son groupe)
    f=p.face; v=f.v0; x,y,z=v.T; HM=dict(gl['MACH'],**p.c.get('machoire',{})); c=dict(p.c,barbe=dict(p.c['barbe'],fondu=p.c['barbe'].get('fondu',.24)*1.25)); m=np.clip(gl['BARBE'](x,y,z,c,HM),0,1)*B1(-1.36,-1.20,z); m*=1-B1(.84,.92,np.abs(x))*B1(-.60,-.50,z)*B1(-.30,-.18,y); lg=HM['cz']+(HM['ang']-HM['cz'])*np.clip((y+.66)/.72,0,1.25)**1.25; m*=B1(.0,.12,z-lg)          # rien sur les oreilles ni sous la mâchoire
    g=np.random.default_rng(21); F=np.array([q.vertices[:] for q in p.face.head.data.polygons]); A3=v[F]; ar=np.linalg.norm(np.cross(A3[:,2]-A3[:,0],A3[:,3]-A3[:,1]),axis=1); mf=m[F].mean(1); po=ar*mf**1.15; k=g.choice(len(F),n,p=po/po.sum()); u=g.dirichlet((1,1,1,1),n); L=g.uniform(.022,.050,n)*(.55+.45*mf[k]); nz=np.cross(A3[:,2]-A3[:,0],A3[:,3]-A3[:,1]); nz=nz/(np.linalg.norm(nz,axis=1)[:,None]+1e-9); nz=nz*np.sign((nz*(A3.mean(1)-np.array([0,0,-.6]))).sum(1))[:,None]; fo=g.uniform(.45,1.,n)*(.50+.50*mf[k])*B1(-.80,-.50,nz[k,2])          # rien sous le menton : pas de poils qui débordent sur le cou
    jx=g.normal(0,.28,n); jy=g.normal(0,.12,n)
    def monde():
        W=f.local[F[k]]; a=(W*u[...,None]).sum(1); nn=np.cross(W[:,2]-W[:,0],W[:,3]-W[:,1]); nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9; nn*=np.sign((nn*(a-np.array([0,0,a[:,2].mean()]))).sum(1))[:,None]; d=np.c_[.55*a[:,0]+jx,jy,-np.ones(n)]; d-=nn*(d*nn).sum(1)[:,None]; d/=np.linalg.norm(d,axis=1)[:,None]; b=a+d*L[:,None]+nn*.006; H=np.array(p.HD,float); T=lambda q:q@H[:3,:3].T+H[:3,3]; return T(a).astype(np.float32),T(b).astype(np.float32),(nn@H[:3,:3].T).astype(np.float32),fo.astype(np.float32)
    p.poils_visage=monde
def mache(t,mo,cote=-1,rythme=1.6):
    """la bouche pleine : la joue gonfle quand la mâchoire se ferme et dégonfle quand elle s'ouvre ; un peu moins quand il parle. Renvoie (joue, mâchoire en plus, bouche en plus)"""
    a=2*math.pi*rythme*t; calme=1.-float(B1(.0,.05,mo)); m=math.sin(a); return cote*(.80-.20*m*(.40+.60*calme)),calme*.20*(.5+.5*m),calme*.016*math.cos(a)
def mat_(p):
    """cheveux, barbe et sourcils mats"""
    import bpy; pre=p.n
    for o in list(p.face.brow.values())+[o for o in bpy.data.objects if o.type in('MESH','CURVE') and o.pass_index==p.I+2 and o.name.startswith(pre)]:
        for m in o.data.materials:
            n=next((q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'),None)
            if n:
                n.inputs['Roughness'].default_value=.95
                for k in('Specular IOR Level','Specular'):
                    if k in n.inputs: n.inputs[k].default_value=.03
