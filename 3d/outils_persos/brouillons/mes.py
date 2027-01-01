import sys,os; D3='/home/claude/footzone/3d'; os.chdir(D3+'/persos/groupe2'); sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos',D3]
from voir2 import *; from mouvement import *; from mouvements import enchainer,course,trot
import bras as BR
V='ventre' in sys.argv
s=scene(1)
if V: src=open('/home/claude/footzone/buche3d/plans.py').read()
def lire(o): a=np.empty(3*len(o.data.vertices),np.float32); o.data.vertices.foreach_get('co',a); return a.reshape(-1,3).astype(float)
for cle in ([a for a in sys.argv[1:] if a!='ventre'] or ['mehdi','karim','kevin']):
    M=perso(cle)
    if V: globals()['M']=M; exec(src[src.index('def ventre('):src.index('def cache(')],globals())
    a=Acteur(M,(0.,20.),enchainer([course.sprint(6,expression='effort',balle=False)])); lag=a.simule(-3,14,[1+i for i in range(12)])
    for k in range(12):
        t=1+k
        if V: ventre(1.95)
        q=a.P(t); M.pose(dict(q,lag=lag[t])); T=next(x for x in M.skinned if x['o'].name.split('.')[0]==M.n+'top'); X=lire(T['o']); out=[]
        for sd in(-1,1):
            t_=T['tissu_'][3][sd]; a_=T['tissu_'][2][sd]; Mx=M.Mx if hasattr(M,'Mx') else None
            r=[]
            for lo,hi in((2.0,2.2),(2.5,2.7),(2.9,3.1)):
                m=(a_>.8)&(t_>lo)&(t_<hi); P=X[m]; c=P.mean(0); w=np.linalg.svd(P-c,full_matrices=False)[1]/np.sqrt(len(P)); r.append(round(float(w[1]),2))
            cu=[o for o in M.skinned if 'cuff' in o['o'].name]; cu=min(cu,key=lambda o:0 if o['B'][0][1]==sd else 1); C=lire(cu['o']).mean(0); m=(a_>.8)&(t_>2.9)&(t_<3.1); r.append(round(float(np.linalg.norm(X[m].mean(0)-C)),2)); out.append(r)
        print(cle,k,out,flush=True)
if 0:
    q=a.P(3.); 
    for nom,qq in(('avec',dict(q,lag=lag[3.])),('sans',dict(q))):
        M.pose(qq); X=lire(T['o']); print(nom,[np.round(X[(T['tissu_'][2][-1]>.8)&(np.abs(T['tissu_'][3][-1]-c)<.1)].mean(0),2).tolist() for c in(.6,1.,1.4,1.8,2.2,2.6,3.0)])
    a_=T['tissu_'][2][-1];t_=T['tissu_'][3][-1]; print('a',[np.round(np.percentile(a_[(np.abs(t_-c)<.1)&(a_>.05)],[0,20,50,100]),2).tolist() for c in(1.,1.8,2.2,2.6,3.0)])
if 0:
    Mx={b:np.array(m) for b,m in M.B.items()}
    for b,j in ((('up',-1),'s'),(('up',-1),'e'),(('fore',-1),'e'),(('fore',-1),'w')): print(b,j,np.round(Mx[b][:3,:3]@M.J[j,-1]+Mx[b][:3,3],2))
    S,E=M.J['s',-1],M.J['e',-1]; u=BR.unit(E-S); C=Mx['chest']; U=Mx['up',-1]; F=Mx['fore',-1]; uc=C[:3,:3]@u;u1=U[:3,:3]@u;u2=F[:3,:3]@u
    print('th',np.arccos(uc@u1),'an',np.arccos(u1@u2),'handedness',np.linalg.det(U[:3,:3]))
    import types
    o_=BR.aisselle; BR.aisselle=lambda s,q,sd,X,*a:X; M.pose(dict(a.P(3.))); X=lire(T['o']); print('sans aisselle',[np.round(X[(T['tissu_'][2][-1]>.8)&(np.abs(T['tissu_'][3][-1]-c)<.1)].mean(0),2).tolist() for c in(1.4,1.8,2.2,2.6,3.0)])
    m,w,G,off=T['long_'][-1]; print(len(m),w.max(),np.percentile(w,[10,50,90]))
    src_=open(D3+'/bras.py').read(); i0=src_.index('def manche_longue('); i1=src_.index('def t_tout('); code=src_[i0:i1].replace("X[i]=P; X=ais","X[i]=P; dbg_('avant',P,np.where(a>.8,t,-9)); X=ais").replace("    X[m]=P; return X","    dbg_('apres',P,q['tissu_'][3][sd][m]); dbg_('n',np.c_[P[:,0]*0+1,w,w],q['tissu_'][3][sd][m]); X[m]=P; return X").replace("f1=U[:3,:3]@A(0,-1,0);","dbg_('p',p+Sp,np.where(a>.8,t,-9)); dbg_('a',np.c_[a,a*th,p@u1],np.where(a>.8,t,-9)); f1=U[:3,:3]@A(0,-1,0);",1)
    BR.dbg_=lambda n,P,t:print(n,[np.round(P[np.abs(t-c)<.1].mean(0),2).tolist() for c in(1.4,1.8,2.2,2.6,3.0)]); exec(compile(code,'x','exec'),BR.__dict__); M.pose(dict(a.P(3.))); X=lire(T['o']); print('final',np.round(X[(np.abs(T['tissu_'][3][-1]-3.)<.1)&(T['tissu_'][2][-1]>.8)].mean(0),2))
