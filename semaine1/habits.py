"""Habits propres en gros plan (1/01/2027, demande de Kilyan : « regarde les mains, les bras et les habits ») :
plus de taches ni de bords déchirés aux manches, plus de languette de tissu sous le bras.
habits.propre(perso) : à appeler une fois après la création du perso (anim.py le fait quand le travail contient "propres")."""
import numpy as np, bpy, bmesh
import bras, commun
import persos as B
from scipy.spatial import cKDTree
SOURCILS=dict(moussa=dict(larg=.044),karim=dict(larg=.040),enzo=dict(larg=.034))
# nez dessiné sur la vraie forme de chaque perso (2/01, 12 h 02 : « une ombre un peu plus foncée que la peau de chacun », « chaque perso garde sa propre forme de nez », Moussa plus large)
# f : force des ombres ; haut : jusqu'où monte l'ombre de l'arête ; pont : largeur de l'arête ; nar : taille des narines (largeur, hauteur, écart) ; rond : taille de la lumière sur le bout
NEZ=dict(arbitre=dict(f=1.10,haut=.44,pont=.030,nar=(.030,.0150,.076),rond=.030,bosse=1),
         enzo=dict(f=1.,haut=.25,pont=.024,nar=(.024,.0165,.064),rond=.034),
         karim=dict(f=1.08,haut=.40,pont=.042,nar=(.034,.0175,.084),rond=.040),
         moussa=dict(f=1.12,haut=.27,pont=.052,nar=(.048,.0210,.110),rond=.056))
def sans_rouge(s):
    """enlève la rougeur peinte sur le bout du nez (persos.py, blush) : la peau y reprend la couleur du reste du visage"""
    d=s.face.head.data; n=len(d.vertices); R=np.zeros(n*3,np.float32); d.attributes['rest'].data.foreach_get('vector',R); x,y,z=R.reshape(-1,3).T; r=np.array(B.lin('#a8452f'))[:3]; m=np.clip(1.3*s.c.get('blush',.3)*np.exp(-((x/.15)**2+((z+.42)/.12)**2))*(y<-1.0)*np.clip((z+.58)/.10,0,1),0,.95)          # jamais dans la moustache
    if m.max()<.12: return
    for a in d.color_attributes:
        if a.domain!='POINT': continue
        C=np.zeros(n*4,np.float32); a.data.foreach_get('color',C); C=C.reshape(-1,4); C[:,:3]=np.clip((C[:,:3]-r*m[:,None])/(1-m[:,None]),0,1); a.data.foreach_set('color',C.ravel()); print('rouge du nez enlevé',s.c['cle'],a.name,float(m.max()),flush=True)
def nez_forme(s,f=1.,haut=.35,pont=.035,nar=(.025,.011,.07),rond=.04,bosse=0,cote=1):
    """ombres du nez posées sur la forme 3D du perso (machoire['nez']). Chaque ombre multiplie les trois couleurs de la même façon : elle reste de la couleur de la peau, sans rouge."""
    q=dict(dict(l=0,w=1,p=0,pt=1,b=0,r=1,u=0),**s.c['machoire']['nez']); w=q['w']; zt=-.355-q['l']; zc=zt-.052+q['u']*.4; xc=.114*w; rx=.100*(.55+.45*w); rz=.074*(.6+.4*w); K=lambda a:(max(.06,1-a*f),)*3
    def fn(nt,x,y,z,v):
        ax=x.abs(); av=(y*-1).sup(.76,.07); X=x*cote; h=z-zt
        t=((h*-1+haut)/haut).max(0.).min(1.); larg=t*.060*q['r']+pont*1.15
        if bosse: larg=larg+(h-haut*.66).abs().inf(.02,.09)*.018          # petite bosse de l'arête
        om=(X-larg*.55).sup(0.,.020)*(X-larg-.030).inf(0.,.040)*(h-haut).inf(-.06,.10)*h.sup(-.030,.03)*(t*.45+.55)
        e=(((ax-xc)*(ax-xc)*(1/rx**2)+(z-zc)*(z-zc)*(1/rz**2)).max(0.)).op('POWER',.5)
        aile=(e-1.03).abs().inf(.05,.13)*(ax-xc-rx*.35).sup(0.,.03)*(z-zc).sup(-rz*.95,.03)*(z-zc).inf(rz*.75,.04)          # creux autour de l'aile
        cot=(ax-xc-rx*.20).sup(0.,.06)*(e-1.).inf(0.,.05)*X.sup(0.,.05)          # le côté à l'ombre
        bas=(z-zc+rz*1.10+ax*ax*(-.9/w)).abs().inf(.020,.026)*ax.inf(xc+rx*.35,.06)          # ombre sous le nez
        lig=(z-zc+rz*.80-ax*ax*(.9/w)+(ax-nar[2]).abs()*.10).abs().inf(.0055,.010)*ax.inf(xc+rx*.25,.04)          # dessous du nez
        n_=((ax-nar[2])*(ax-nar[2])*(1/nar[0]**2)+(z-zc+rz*.46-(ax-nar[2])*.22)*(z-zc+rz*.46-(ax-nar[2])*.22)*(1/nar[1]**2)).inf(.75,.55)
        lum=((x+cote*.016)*(x+cote*.016)+(h-.012)*(h-.012)).inf(rond**2*.55,rond**2); dos=(x+cote*.012).abs().inf(.014,.022)*(h-haut*.85).inf(0.,.07)*h.sup(.05,.04)
        return [(om*av,K(.60)),(cot*av,K(.40)),(bas*av,K(.50)),(aile*av,K(.64)),(lig*av,K(.56)),(n_*av,K(.84)),(dos*av,(1+.10*f,)*3),(lum*av,(1+.17*f,)*3)]
    sans_rouge(s)
    from commun import peau_visage
    peau_visage(s,fn)
def propre(s):
    if getattr(s,'habit_propre',0): return
    s.habit_propre=1
    if s.c.get('cle') in SOURCILS:          # sourcils fins, à vrais poils, bout arrondi ; levés, ils font un seul arc (demandé le 1/01 à 10 h 37, validé sur Yanis à 17 h 48)
        import sourcils; s.face.sourcil_doux=1; b0=s.pose
        def poils(P_,peau=True): b0(P_,peau); sourcils.poser(s,B,**SOURCILS[s.c['cle']])
        s.pose=poils
    if s.c.get('cle') in NEZ and not any(x[0]=='nez_relief' for x in s.c.get('accessoires',())):
        nez_forme(s,**NEZ[s.c['cle']]); s.c['accessoires']=list(s.c.get('accessoires',()))+[('nez_relief','forme')]
    try: q=commun.objet(s,'top')
    except StopIteration: return
    if s.c.get('type')!='maillot': return
    o,n=q['o'],np.asarray(q['n'],float); R=np.asarray(q.get('repos_',q['v']),float).copy(); D=np.zeros(len(R),bool); H=np.zeros(len(R),bool); X=np.zeros((len(R),3)); K=np.zeros(len(R))
    for sd in(-1,1):
        S,E=s.J['s',sd],s.J['e',sd]; u=B.unit(E-S); t=(R-S)@u; r=R-S-np.outer(t,u); L=np.linalg.norm(r,axis=1); dd=(n*r).sum(1)/(L+1e-6); c=(R[:,0]*sd>0)&(t>.45); lim=1.22*float(np.median(L[c&(t>.8)&(dd>.3)&(L<.62)])); h=c&(L<lim); H|=h&(t>.72); D|=h&((dd<-.15)|((t>.84)&(t<1.05)&(n@u>.5)&(L<.9*lim/1.22)))
        p=np.cross(u,A_(0,1,0)*1.); p=p*(1 if p[0]*sd>0 else -1); rho=r@p; x0=1.14+.545*t+.839*rho; z0=7.86-.839*t+.545*rho; rho=rho+np.maximum(0,1.66-(x0+.07*z0))/.877; X[h]=np.stack([sd*(1.14+.545*t+.839*rho),R[:,1],7.86-.839*t+.545*rho],1)[h];  K=np.where(h,B.ss1(.70,.80,t),K)          # dessin de la manche : mesuré le long du bras, le même tout autour
    d=R-np.array([0,.03,0]); d[:,2]=0; l=np.linalg.norm(d,axis=1); dd=(n*d).sum(1)/(l+1e-6); D|=(R[:,2]<5.75)&(np.abs(R[:,0])<1.3)&((dd<-.2)|((np.abs(n[:,2])>.6)&(l<.45)))          # même chose en bas du maillot
    bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); F=[f for f in bm.faces if all(D[k.index] for k in f.verts)]; bmesh.ops.delete(bm,geom=F,context='FACES_ONLY'); bm.to_mesh(o.data); bm.free(); o.data.update()          # la doublure des manches perçait le tissu
    # sous le bras, le bas de la manche collait au corps et laissait une languette et une marche : lissées à chaque pose
    g=~H&(np.abs(R[:,0])>.55)&(np.abs(R[:,0])<1.40)&(R[:,2]>6.0)&(R[:,2]<6.95)&(np.abs(n[:,2])>.55)&(np.abs(R[:,1]-.03)<.42); P=R[g]; base=s.pose; M={}
    if len(P): w=B.ss1(.36,.14,cKDTree(P).query(R)[0])*(1-H); i=np.where(w>.01)[0]; G=bras.voisins(o,len(R),np.arange(len(R))).tocsr()[i]; ok=np.asarray(G.sum(1)).ravel()>.5; i=i[ok]; G=G[ok]; w=w[i][:,None]
    print('HABIT',s.n,'doublure',len(F),'manche',int(H.sum()),'sous le bras',len(P),'limite',round(lim,2),flush=True)
    def poser(P_,peau=True):
        base(P_,peau)
        if 'r' not in M:
            M['r']=1; at=o.data.attributes['rest'].data; a=np.empty(3*len(R),np.float32); at.foreach_get('vector',a); a=a.reshape(-1,3).astype(float); b_=(R[:,2]<5.45)&(np.abs(R[:,0])<1.3)&~D; a[b_,2]=R[b_,2]
            bt=(np.abs(a[:,0])-1.14)*.545-(a[:,2]-7.86)*.839; dt=np.minimum(0,.80-bt)*(~H)*(np.abs(a[:,0])+.07*a[:,2]>1.55)*(a[:,2]>6.3); a[:,0]+=np.sign(a[:,0])*.545*dt; a[:,2]-=.839*dt          # entre la manche et le corps, le tissu est très étiré : la bande de couleur s'y étalait en triangle
            a=a*(1-K[:,None])+X*K[:,None]; at.foreach_set('vector',a.astype(np.float32).ravel())
        if len(P):
            x=B.getv(o).astype(float)
            for _ in range(45): x[i]=x[i]+.8*w*(G@x-x[i])
            B.setv(o,x)
        o.data.update()
    s.pose=poser
def A_(*a): return np.array(a,float)
