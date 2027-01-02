"""Habits propres en gros plan (1/01/2027, demande de Kilyan : « regarde les mains, les bras et les habits ») :
plus de taches ni de bords déchirés aux manches, plus de languette de tissu sous le bras.
habits.propre(perso) : à appeler une fois après la création du perso (anim.py le fait quand le travail contient "propres")."""
import numpy as np, bpy, bmesh
import bras, commun
import persos as B
from scipy.spatial import cKDTree
SOURCILS=dict(moussa=dict(larg=.044),karim=dict(larg=.040),enzo=dict(larg=.034))
NEZ=dict(arbitre=(-.385,1.10,.33,1.15,1.2,1.,1.2),enzo=(-.385,1.02,.33,1.1,1.2,1.,1.2),karim=(-.385,1.10,.33,1.1,1.2,1.,1.2),moussa=(-.385,1.25,.33,1.15,1.3,1.,1.2))          # nez visible (1/01, 17 h 49) : hauteur du bout, largeur, longueur de l'ombre, force, reflet, côté, narines
def propre(s):
    if getattr(s,'habit_propre',0): return
    s.habit_propre=1
    if s.c.get('cle') in SOURCILS:          # sourcils fins, à vrais poils, bout arrondi ; levés, ils font un seul arc (demandé le 1/01 à 10 h 37, validé sur Yanis à 17 h 48)
        import sourcils; s.face.sourcil_doux=1; b0=s.pose
        def poils(P_,peau=True): b0(P_,peau); sourcils.poser(s,B,**SOURCILS[s.c['cle']])
        s.pose=poils
    if s.c.get('cle') in NEZ and not any(x[0]=='nez_relief' for x in s.c.get('accessoires',())):
        import accessoires; accessoires.TOUS['nez_relief'](s,*NEZ[s.c['cle']]); s.c['accessoires']=list(s.c.get('accessoires',()))+[('nez_relief',)]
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
