# « 1 degré », image 5 : le tram inventé. Atelier à part : python3 anim.py DOSSIER bus, avec ce fichier dans « plus »
import sys; sys.path.insert(0,ICI_S+'/../blinde7'); import tram as TM; importlib.reload(TM)
if 'TRAM_' not in globals(): TM.quai_du_tram(); TRAM_=1
def lumiere_froide(k=.30):
    for l,c,e in((s.r1,(.50,.66,1.),4200),(s.r2,(.72,.80,1.),3400)): l.data.color=c; l.data.energy=e*k
LUD=(-.85,.60,.40)
GLACE=dict(bi=.07,bo=.0,ba=-.12,lu=.30,ll=.22,mw=.17,mo=.0,cl=-.05,cr=-.05,nas=.15)          # trente minutes de tram, et il le sait
HUGT=dict(handr=(-.40,-.98,-1.72),handl=(.44,-1.30,-.98),elbr=(1,.15,-.50),elbl=(-1,.15,-.50),handdr=(-1,-.05,.16),handdl=(1,-.05,.18),mainl='relax',mainr='relax')
def b_tram():
    """Théo sur le quai, bras croisés serrés, gelé : « Toi, t'as fait trente minutes de tram »"""
    p=P_('theo'); X0,Y0=16.2,5.6; P=dict(DEB,yaw=.62,hip=(0,.05,-.10),chest=(.10,.0,-.02),head=(.06,.03,-.02),epaules=.30,regard=(.1,-.05),**{k:v for k,v in HUGT.items()}); met('theo',P,GLACE,X0,Y0,TM.TR)
    s.lights((X0,Y0-1,8),(-.35,.95),1.0); lumiere_froide(.25)          # plus de vert ni de rose sur lui
    return dict(ombres_sol=[(float(p.world['a',q][0])+.25,float(p.world['a',q][1])-.35,1.15,.75,-.9) for q in(-1,1)],cam=(35.5,-13.0,6.2),to=(11.6,14.5,9.6),lens=29,trait=.40,trames=.6,bouge=['theo'],scene='nuit',lumiere=LUD)
def frisson(t,f=6.3,ph=0.): return math.sin(2*math.pi*f*t+ph)*(.55+.45*math.sin(2*math.pi*.61*t+ph*1.7))*.72+.28*math.sin(2*math.pi*f*1.37*t+ph*2.3)
def plus(a,b): return tuple(float(x)+float(y) for x,y in zip(a,b))
def ecarte_chasubles(p,yaw,d=.13):
    """les chasubles posées sur son épaule s'écartent un peu du maillot quand il se penche : le tissu ne passe plus au travers"""
    import mathutils; f=A(math.sin(yaw),-math.cos(yaw),0)
    for o in [o for o in p.tout() if 'chas' in o.name.lower()]:
        V=np.empty(3*len(o.data.vertices),np.float32); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); M=np.array(o.matrix_world); W=(M[:3,:3]@V.T).T+M[:3,3]; z0,z1=W[:,2].min(),W[:,2].max(); t=np.clip((z1-W[:,2])/(z1-z0)/.35,0,1); av=((W-W.mean(0))@f)>-.45; W=W+(f*d)*(t*av)[:,None]; o.data.vertices.foreach_set('co',np.float32((np.linalg.inv(M[:3,:3])@(W-M[:3,3]).T).T).ravel()); o.data.update()
def lisse_flancs(p,n=90):
    """le maillot sur les côtés du torse : plus de bosse ni de creux sous le bras"""
    import scipy.sparse as sp; q=next(q for q in p.skinned if q['kind']=='top'); me=q['o'].data; V=np.empty(3*len(q['v']),np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float); ix=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',ix); e=ix.reshape(-1,2); e=np.vstack([e,e[:,::-1]]); M=sp.csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(V),len(V))); M=sp.diags(1/np.maximum(np.asarray(M.sum(1)).ravel(),1))@M; r=q['v']; ss_=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); w=(.6*ss_(.55,.80,np.abs(r[:,0]))*ss_(1.45,1.20,np.abs(r[:,0]))*ss_(5.35,5.7,r[:,2])*ss_(7.45,7.05,r[:,2]))[:,None]
    for _ in range(n): V=V+w*(M@V-V)
    me.vertices.foreach_set('co',np.float32(V).ravel()); me.update()
def a_tram():
    """14,85 à 17,90 s : il grelotte, regarde le panneau « 30 MIN » puis se tourne vers nous : « sauf que t'as touché zéro ballon » ; il baisse la tête. Bouche fermée (voix de Mehdi)"""
    p=P_('theo'); X0,Y0=16.2,5.6; f=frisson(T_,5.9,.4); f2=frisson(T_,5.3,2.1)
    P=dict(DEB,yaw=.62,hip=(.012*f2,.05,-.10),chest=plus(tj((.06,.0,.10),(1.35,1.75,(.10,.0,-.04)),(2.35,2.80,(.16,.0,-.02))),(.008*f,.006*f2,.010*f2)),head=plus(tj((-.06,.04,.52),(1.30,1.70,(.05,.03,-.04)),(2.35,2.80,(.24,.06,.02))),(.010*f,.008*f2,.010*f2)),epaules=.30+.040*f+tj(0.,(2.30,2.55,.10),(2.70,2.98,-.02)),**{k:v for k,v in HUGT.items()})
    fr=.045*math.sin(2*math.pi*1.45*T_); P['handr']=plus(P['handr'],(fr,0.,.012*f)); P['handl']=plus(P['handl'],(-fr,0.,.012*f2)); g=tj((.35,.20),(1.25,1.45,(.05,.0)),(2.35,2.60,(.05,-.40)))
    from persos import melange; e=expr('theo',p,GLACE); u=float(doux((T_-2.20)/.30)); e=melange(e,expr('theo',p,dict(GLACE,bi=.10,cl=-.085,cr=-.085,lu=.34)),u) if u>0 else e; e=dict(e); e['gx']=e.get('gx',0.)+g[0]; e['gz']=e.get('gz',0.)+g[1]; q=JM.clin(T_,(.75,2.15)); e['clin']=max(e.get('clin',0.),q)
    p=met('theo',P,e,X0,Y0,TM.TR); ecarte_chasubles(p,P['yaw']); lisse_flancs(p); s.lights((X0,Y0-1,8),(-.35,.95),1.0); lumiere_froide(.25)
    return dict(ombres_sol=[(float(p.world['a',q][0])+.25,float(p.world['a',q][1])-.35,1.15,.75,-.9) for q in(-1,1)],cam=(35.5,-13.0,6.2),to=(11.6,14.5,9.6),lens=29,trait=.40,trames=.6,bouge=['theo'],scene='nuit',lumiere=LUD)
