"""GROS PLAN (31/12, demandes de Kilyan) : ce qu'on ajoute à un perso quand son visage remplit l'image.
    import gros_plan; p=P_('yanis',**gros_plan.reglages('yanis'))        # nez dessiné, intérieur des oreilles, cheveux mats à mèches fines
    p.gros_plan=1                                                        # une seule ombre douce, sur le côté du visage (encrage.py)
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
    return r
def mat_(p):
    """sourcils mats eux aussi"""
    for o in p.face.brow.values():
        for m in o.data.materials:
            n=next((q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'),None)
            if n:
                n.inputs['Roughness'].default_value=1.
                for k in('Specular IOR Level','Specular'):
                    if k in n.inputs: n.inputs[k].default_value=.02
