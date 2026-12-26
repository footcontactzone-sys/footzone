"""Cordon autour du cou (sifflet, badge, médaille), commun à tous les persos. Ajouté le 26/12 (demande de Kilyan) : il fait tout le tour du cou, passe par-dessus le col et repose sur le vêtement sans jamais rentrer dedans.
Ce n'est plus un trait collé sur la veste : à chaque pose, le cordon tombe vraiment (poids, longueur fixe) sur le tissu posé. Rien à régler dans les scènes.
Dans un accessoire :   import cordon; cordon.Cordon(s, '#dc2626', longueur=4.6, bout=(objet, demi_epaisseur))
bout : objet dessiné autour de son point d'attache (x côté, y vers l'arrière, z en haut).   Contrôle : verif_croise.colliers(p)"""
import numpy as np
from scipy.spatial import cKDTree
A=lambda *a:np.array(a,float); un=lambda v:v/(np.linalg.norm(v)+1e-9); VETEMENTS=('top','chest','cou')
class Cordon:
    N=96; M=10
    def __init__(s,p,coul,longueur=4.6,rayon=.032,bout=None,idx=7):
        import moteur; B=moteur.B; s.B,s.p,s.L,s.r,s.bout=B,p,longueur,rayon,bout; n,m=s.N,s.M; F=[(i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j) for i in range(n) for j in range(m)]
        t=np.linspace(0,2*np.pi,n,endpoint=False); C=np.c_[.72*np.sin(t),.10+.62*np.cos(t),8.75-.2*(1-np.cos(t))]; s.o=B.obj(p.n+'cordon',s.tube(C),F,B.mat(p.n+'cordon',coul,rough=.7),p.I+idx); p.lie(s.o,'chest')
        if bout: s.vb=B.getv(bout[0]).astype(float); p.lie(bout[0],'chest')
        p.cordons=getattr(p,'cordons',[])+[s]
    def tube(s,C):
        T=np.roll(C,-1,0)-np.roll(C,1,0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; X=np.zeros_like(C); x=un(np.cross(T[0],A(0,0,1)))
        for i in range(len(C)): x=un(x-T[i]*(x@T[i])); X[i]=x
        Y=np.cross(T,X); d=np.arctan2(X[-1]@Y[0],X[-1]@X[0]); k=-d*np.arange(len(C))/len(C); X,Y=X*np.cos(k)[:,None]+Y*np.sin(k)[:,None],-X*np.sin(k)[:,None]+Y*np.cos(k)[:,None]; a=np.linspace(0,2*np.pi,s.M,endpoint=False)
        return (C[:,None]+s.r*(X[:,None]*np.cos(a)[None,:,None]+Y[:,None]*np.sin(a)[None,:,None])).reshape(-1,3)
    def tissu(s):
        """points et normales du tissu posé (torse, col, cou), dessus seulement"""
        p,B=s.p,s.B; V=[];N=[]; Ci=np.linalg.inv(np.array(p.B['chest'])); noms={s.o.name}|({s.bout[0].name} if s.bout else set())
        def ajoute(o,poids=None):
            v=B.getv(o).astype(float); o.data.update(); n=np.empty(len(v)*3,np.float32); o.data.vertices.foreach_get('normal',n); n=n.reshape(-1,3).astype(float); l=v@Ci[:3,:3].T+Ci[:3,3]; h=n@Ci[:3,:3].T; ax=l-A(0,.06,0)*1.; ax[:,2]=np.clip(l[:,2]-8.0,-.3,.6); m=(np.abs(l[:,0])<1.35)&(l[:,2]>5.7)&(l[:,2]<9.0)&((h*ax).sum(1)>-.02*np.linalg.norm(ax,axis=1))
            if poids is not None: m&=poids
            V.append(v[m]); N.append(n[m])
        for q in p.skinned:
            if q['o'].name in noms or q['o'].hide_render or q['kind'] not in VETEMENTS or q['o'].name.split('.')[0].endswith(('zip','tirette','cordon')): continue
            w=sum((q['W'][:,i] for i,b in enumerate(q['B']) if b in('up','fore') or (isinstance(b,tuple) and b[0] in('up','fore'))),np.zeros(len(q['v']))); ajoute(q['o'],w<.55)
        return np.vstack(V),np.vstack(N)
    def poser(s):
        V,N=s.tissu(); T=cKDTree(V); C=np.array(s.p.B['chest']); n=s.N; k=n//2; g=A(0,0,-.0035)
        def dist(P,K=6): d,i=T.query(P,k=K); w=1/(d+1e-3); w/=w.sum(1)[:,None]; m=(N[i]*w[...,None]).sum(1); m/=np.linalg.norm(m,axis=1)[:,None]+1e-9; e=(((P[:,None]-V[i])*N[i]).sum(2)*w).sum(1); return e,m
        t=np.linspace(0,2*np.pi,n,endpoint=False); a=(1-np.cos(t))/2; l=np.c_[.80*np.sin(t)*(1-.35*a**3),.12+.62*np.cos(t)-1.0*a**2,8.56-1.05*a**1.7]; P=l@C[:3,:3].T+C[:3,3]; U=np.zeros_like(P); w=np.ones(n); w[k]=.08; Lo=s.L/n          # i=0 : la nuque ; i=n/2 : le sifflet
        for it in range(520):
            U*=.93; U+=g*(1 if it<380 else .6); U[k]+=g*2.; P0=P.copy(); P=P+U
            for _ in range(10):
                for o in(0,1):
                    i=np.arange(o,n,2); j=(i+1)%n; D=P[j]-P[i]; L=np.linalg.norm(D,axis=1); e=np.maximum(L-Lo,0) if it<60 else L-Lo; q=(D/(L[:,None]+1e-9))*(e/(w[i]+w[j]))[:,None]*.9; P[i]+=q*w[i][:,None]; P[j]-=q*w[j][:,None]
            l=(P-C[:3,3])@C[:3,:3]; b=l[:,:2]-A(0,.10); h=np.linalg.norm(b,axis=1); f=np.clip(.52+s.r-h,0,.1)*(l[:,2]>8.25)          # le cou : le cordon ne passe jamais au travers ni par-dessus la tête
            P=P+np.c_[b/(h[:,None]+1e-9)*f[:,None],0*h]@C[:3,:3].T; e,m=dist(P); c=np.clip(s.r+.030-e,0,.12); P=P+m*c[:,None]; U=P-P0; t_=c>0; U[t_]=(U[t_]-m[t_]*(U[t_]*m[t_]).sum(1)[:,None])*.55
        for _ in range(12):                                                       # dernière passe : courbe douce, jamais dans le tissu
            Q=.5*P+.25*(np.roll(P,1,0)+np.roll(P,-1,0)); Q[k]=P[k]; e,m=dist(Q); P=Q+m*np.clip(s.r+.026-e,0,.2)[:,None]
        s.C=P; s.B.setv(s.o,s.tube(P)); s.marge=float((dist(P)[0]-s.r).min())
        if s.bout:
            e,m=dist(P[k:k+1]-A(0,0,.15),12); y=-un(m[0]*A(1,1,.8)); z=un(A(0,0,1)-y*y[2]); x=np.cross(y,z); R=np.stack([x,y,z],1); W=s.vb@R.T+P[k]
            for _ in range(60):
                e,_m=dist(W[::3]); d=.006-e.min()
                if d<=0: break
                W=W-y*max(d,.003)
            s.B.setv(s.bout[0],W); s.marge_bout=float(dist(W)[0].min())
