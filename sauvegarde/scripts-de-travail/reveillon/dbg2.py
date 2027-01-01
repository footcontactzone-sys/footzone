import sys,os,math; D3='/tmp/studio/3d'; os.chdir(D3+'/persos/groupe2'); sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos',D3]
from voir2 import *; from mouvement import *; from mouvements import enchainer,course,trot
s=scene(9); M=perso('mehdi',1); src=open('/tmp/studio/buche3d/plans.py').read(); exec(src[src.index('def ventre('):src.index('def cache(')],globals())
def ecart(nom):
    """distance entre l'axe de la manche, au bout de l'avant-bras, et le poignet"""
    q=next(q for q in M.skinned if q['o'].name.split('.')[0]=='%stop'%M.n); me=q['o'].data; V=np.empty(3*len(me.vertices),np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); r=[]
    for sd in(-1,1):
        t=q['tissu_'][3][sd]; a=q['tissu_'][2][sd]; F=np.array(M.B['fore',sd]); U=np.array(M.B['up',sd]); S,E,W=[np.array(M.J[j,sd]) for j in 'sew']; w=F[:3,:3]@W+F[:3,3]; e=F[:3,:3]@E+F[:3,3]
        m=(a>.9)&(t>3.)&(t<3.4); m2=(a>.9)&(t>2.2)&(t<2.6); r+=[round(float(np.linalg.norm(V[m].mean(0)-w)),2),round(float(np.linalg.norm(V[m2].mean(0)-(e*.6+w*.4))),2),int(m.sum())]
    return r

import bras; AX=bras.aisselle; TO=[]
def esp(X,sd,q,lab):
    t=q['tissu_'][3][sd]; a=q['tissu_'][2][sd]; F=np.array(M.B['fore',sd]); W=np.array(M.J['w',sd]); w=F[:3,:3]@W+F[:3,3]; m=(a>.9)&(t>3.)&(t<3.4); TO.append((lab,sd,round(float(np.linalg.norm(X[m].mean(0)-w)),2)))
def ais(s_,q,sd,X,_,t,Sp,u1,C,th):
    esp(X,sd,q,'avant aisselle'); Y=AX(s_,q,sd,X,_,t,Sp,u1,C,th); esp(Y,sd,q,'après aisselle'); return Y
bras.aisselle=ais; ML=bras.manche_longue
def ml(s_,q,sd,X,i,a,t,p,Sp,Sc,C,u,u1,ax,th,Mx):
    S,E0,W0=[M.J[j,sd] for j in 'sew']; E=Mx['up',sd][:3,:3]@E0+Mx['up',sd][:3,3]; F=Mx['fore',sd]; u2=F[:3,:3]@u; w=F[:3,:3]@W0+F[:3,3]; TO.append(('th',round(th,2),'pli',round(float(np.arccos(u1@u2)),2),'E-S',round(float(np.linalg.norm(E-Sp)),2),'axe avant-bras',round(float(np.linalg.norm(E+u2*1.5-w)),3),'axe repos',np.round(u,2),np.round(unit(W0-E0),2), 'pdir', np.round((p[(t>3)&(a>.9)].mean(0))@u1,2), 'a', round(float(a[(t>3)].min()),2)))
    Y=ML(s_,q,sd,X,i,a,t,p,Sp,Sc,C,u,u1,ax,th,Mx); esp(Y,sd,q,'fin'); return Y
bras.manche_longue=ml
a=Acteur(M,(0.,20.),enchainer([course.sprint(10,expression='effort',balle=False)]))
for k in (3,18): q=a.P(1.+k); q['face']=M.expr('neutre'); TO.clear(); M.pose(q); print('sprint',k,ecart('')); [print('  sprint',x) for x in TO]
