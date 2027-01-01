"""Copie de ../3d/persos/froid.py pour « 1 degré » seulement (1/01, 12 h 55) : manches lissées (plus de déchirure près du gant), cordons devant le tissu, gants bleus.
Tenues d'hiver (« Blindé 7 », 1/01/2027) : doudoune, capuche serrée. Les persos validés ne changent pas : on leur met un habit de plus, pour la vidéo seulement.
    import froid; P_('sofiane',**froid.SOFIANE)"""
from commun5 import *; import tenues5; import scipy.sparse as sp
PAS=.50; ORANGE,COUTURE,SOMBRE='#ff7a1f','#b8480c','#22293f'
coussin=lambda u:np.abs(np.sin(np.pi*np.asarray(u,float)))**.55
def pose_apres(s,f):
    base=s.pose
    def pose(P,peau=True): base(P,peau); f()
    s.pose=pose
@AC.acc
def doudoune(s,col=ORANGE):
    """le sweat devient une doudoune : boudins horizontaux, manches comprises, col montant. Les boudins suivent le tissu déjà posé : ils marchent dans toutes les positions"""
    tenues5.retire(s,'capuche','cord'); q=objet(s,'top'); R=q['v'].copy(); x,y,z=R.T; W=np.zeros(len(R)); U=np.zeros(len(R))
    for sd in(-1,1):
        S,E=s.J['s',sd],s.J['e',sd]; u=B.unit(E-S); t=(R-S)@u; da=np.linalg.norm(R-S-np.outer(np.clip(t,0,9),u),axis=1); w=B.ss1(.05,.45,t)*B.ss1(1.0,.72,da)*(x*sd>.9); W=np.maximum(W,w); U=np.where(x*sd>.9,(t-.10)/(PAS*.92),U)
    bas=B.ss1(5.30,5.55,z); amp=(1-W)*(.03+.20*coussin((z-5.30)/PAS))*bas*B.ss1(8.75,8.35,z)+W*(.03+.17*coussin(U)); F=[None,None]
    def gonfler():
        me=q['o'].data; V=np.empty(3*len(R),np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float)
        if F[0] is None: ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); F[0]=ix.reshape(-1,4)
        f=F[0]; fn=np.cross(V[f[:,2]]-V[f[:,0]],V[f[:,3]]-V[f[:,1]]); N=np.stack([np.bincount(f.ravel(),np.repeat(fn[:,k],4),len(V)) for k in range(3)],1); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
        if F[1] is None: e=np.vstack([f[:,[i,(i+1)%4]] for i in range(4)]); e=np.vstack([e,e[:,::-1]]); M=sp.csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(V),len(V))); M.data[:]=1; F[1]=sp.diags(1/np.maximum(np.asarray(M.sum(1)).ravel(),1))@M
        for _ in range(10): N=F[1]@N          # directions lissées : les boudins ne se croisent plus dans les plis du tissu
        N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; X=V+N*amp[:,None]; w_=(.5*W)[:,None]
        for _ in range(14): X=X+w_*(F[1]@X-X)
        V,N=X-N*amp[:,None],N; me.vertices.foreach_set('co',np.float32(V+N*amp[:,None]).ravel()); me.update()
    mt=q['o'].data.materials[0]
    for nd in mt.node_tree.nodes:          # nylon lisse, un peu brillant : plus de maille de sweat
        if nd.type=='BUMP': nd.inputs['Strength'].default_value=.02
        if nd.type=='MIX' and nd.data_type=='RGBA' and not nd.inputs['A'].is_linked and not nd.inputs['B'].is_linked and nd.inputs['Factor'].is_linked: a_,b2=[np.array(nd.inputs[k].default_value) for k in 'AB']; nd.inputs['A'].default_value=nd.inputs['B'].default_value=tuple(.45*a_+.55*b2)
    b_=mt.node_tree.nodes['Principled BSDF']; b_.inputs['Roughness'].default_value=.48
    pose_apres(s,gonfler); a=np.linspace(0,2*np.pi,97); m=B.mat(s.n+'colh',col,rough=.75); L=[]
    for z0,rx,ry,r in((8.05,.80,.70,.20),(8.24,.70,.62,.215),(8.52,.60,.54,.190)): L.append((np.c_[rx*np.sin(a),.10-ry*np.cos(a),z0+.10*(-np.cos(a))*-1],np.full(97,r)))
    s.lie(B.tubes(L,m,s.n+'colh',s.I+4,14,(0,0,1)),'chest'); K_=[]
    for z0,rx,ry in((8.40,.80,.71),): K_.append((np.c_[rx*np.sin(a),.10-ry*np.cos(a),z0+.10*np.cos(a)],np.full(97,.022)))
@K.coiffe
def capuche_serree(s,ch,n,I,rng,c):
    """capuche de doudoune remontée et serrée autour du visage : on ne voit plus que les yeux, le nez, la bouche"""
    ell,su=B.ell,B.su; CE,RE=A(0,-1.05,-.21),A(.80,.95,.83); ouv=lambda p:ell(p,CE,RE); H=.030; G=B.grid((-1.6,-1.40,-2.15),(1.6,1.75,1.65),H); p=G[0]
    def corps(p):
        x,y,z=p[...,0],p[...,1],p[...,2]; d=ell(p,(0,.14,.12),(1.19,1.24,1.26)); d=su(d,ell(p,(0,.06,-.55),(1.07,1.03,.86)),.25); d=su(d,B.cone(p,(0,.12,-1.0),(0,.16,-1.95),.80,.66),.28); d=su(d,ell(p,(0,-.46,-1.30),(.62,.62,.33)),.14)          # menton : le tissu passe devant, même bouche ouverte
        an=np.arctan2(z+.1,-(y-.35)); d=d-.075*np.abs(np.sin(an*2.6+.35))**.6*B.ss1(.05,.35,ouv(p))          # grands boudins, de l'avant vers l'arrière
        a=np.arctan2(z-CE[2],x); return d+.030*np.sin(27*a+.6*np.sin(3*a))*B.ss1(.42,.03,ouv(p))          # fronces là où le cordon serre
    d=np.maximum(B.ss(corps(p),ouv(p),.05),-2.02-p[...,2]); v,f=B.mesh(d,G[1],H); O=[B.obj(n+'capu',v,f,B.mat(n+'capu',c['top'],rough=.75),I+4)]; P=[]; f_=np.linspace(.10,2.30,800)
    for a in np.linspace(0,2*math.pi,181):
        X=CE+RE*np.stack([np.sin(f_)*math.cos(a),np.cos(f_),np.sin(f_)*math.sin(a)],1); h=corps(X.astype(np.float32))>0; P.append(X[np.argmax(h)])
    P=np.array(P); P[-1]=P[0]
    for _ in range(8): P[:-1]=(np.roll(P[:-1],1,0)+2*P[:-1]+np.roll(P[:-1],-1,0))/4
    P[-1]=P[0]; a=np.linspace(0,2*np.pi,181); r=.092*(1+.20*np.sin(30*a+.5*np.sin(4*a))); r[-1]=r[0]; O.append(B.tubes([(P*A(.985,1.,.985)+A(0,.02,0),r)],B.mat(n+'bordc',c['topd'],rough=.8),n+'bordc',I+5,12,(0,-1,.1)))
    L=[]; b=[]          # cordon serré : deux bouts qui pendent, avec leur stoppeur
    for sd in(-1,1):
        k=P[int(np.argmin(np.abs(a-(1.5*np.pi+sd*.13))))]; t=np.linspace(0,1,12); L.append((k+A(0,-.09,-.03)+np.c_[sd*(.05*t+.05*np.sin(t*2.5)),-.17*np.minimum(1,t*2.5)-.16*t,-.62*t],np.full(12,.026))); e=L[-1][0][-1]; b.append((np.array([e+A(0,0,.03),e+A(0,0,-.10),e+A(0,0,-.13)]),np.array([.045,.045,.030])))
    k=(P[int(np.argmin(np.abs(a-(1.5*np.pi-.13))))]+P[int(np.argmin(np.abs(a-(1.5*np.pi+.13))))])/2+A(0,-.12,-.02); b.append((np.array([k+A(-.11,0,0),k+A(.11,0,0)]),np.full(2,.070)))
    O+=[B.tubes(L,B.mat(n+'cordc','#f4f7fb',rough=.7),n+'cordc',I+5,8),B.tubes(b,B.mat(n+'stop','#1d2233',rough=.4,spec=.6),n+'stop',I+7,10)]; return O
def haut_doudoune(x,y,z):
    """coutures piquées entre les boudins, fermeture éclair"""
    m=manche_entiere(x,y,z); b=TE.bout(x,y,z); t=1-m; l=lambda q:((q.frac()-.5).abs()).sup(.455,.02); return [(t*l((z-5.30)/PAS)*z.inf(8.4),COUTURE),(m*l((b-.10)/(PAS*.92)),COUTURE),(t*y.inf(-.05,.02)*x.abs().inf(.036),SOMBRE),(t*y.inf(-.05,.02)*x.abs().inf(.012),'#f4f7fb')]
def _pan(x,y,z): return [((x.abs()-.98).abs().inf(.0,.01),'#22293f')]
def tenue_froid(): import sofiane; TE.T['sofiane']=dict(haut=haut_doudoune)          # à appeler avant de charger le perso
SOFIANE=dict(type='sweat',top=ORANGE,topd=SOMBRE,pants='#1d2438',shoe='#ff5a4d',sole='#10151c',sw='#10151c',hair='capuche_serree',oreille=.20,blush=.62,accessoires=[('doudoune',ORANGE),('gants_gardien','#1f5fe0','#eef3fb','#0f1838')],decals=[],col=SOMBRE)
