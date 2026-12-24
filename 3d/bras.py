"""Bras de la base commune (23/12) : vraie forme de bras à chaque pose, dessin animé simple (demande de Kilyan, 23/12 à 13 h 48).
La peau suit d'abord le squelette, puis elle est posée sur un bras lisse : il s'affine de l'épaule au poignet, un seul angle doux dehors, un petit pli dedans. Ni os ni muscle en relief.
Manches courtes : à peine plus larges que le bras, elles tombent un peu dessous au lieu de s'ouvrir en aile.
Activé par la clé bras='v2' de la fiche ; sans elle, rien ne change."""
import numpy as np
A=lambda *a:np.array(a,float); L1,L2=1.80,1.50
def ss1(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def su(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k): return -su(-a,-b,k)
unit=lambda v:v/np.linalg.norm(v)
# une seule ligne qui s'affine de l'épaule au poignet (rayon), sans bosse ni muscle
T0=[-.4,0,.6,1.12,1.8,2.4,2.9,3.3]; R0_=[.290,.290,.282,.262,.222,.194,.168,.150]
def doux(t,T,V):
    """courbe lisse passant par les points"""
    from scipy.interpolate import PchipInterpolator as P; return P(T,V)(np.clip(t,T[0],T[-1]))
def coupe(y,x,a,d,l): h=(a+d)/2; return (np.sqrt(((y-(a-d)/2)/h)**2+(x/l)**2)-1)*np.minimum(h,l)
def cone(p,a,b,ra,rb): ba=b-a; t=np.clip((p-a)@ba/(ba@ba),0,1); return np.linalg.norm(p-a-np.outer(t,ba),axis=1)-(ra+(rb-ra)*t)
def tube(p,a,u,r):
    """tube rond d'épaisseur variable : r(position le long de l'os)"""
    q=p-a; s=q@u; return np.linalg.norm(q-np.outer(s,u),axis=1)-r(s),s
TL_=[-.4,0,.6,1.2,1.8,2.4,2.85,3.1,3.3]; RL_=[.400,.400,.388,.376,.350,.326,.316,.300,.285]          # manche longue (sweat, veste) : même ligne simple, tissu souple autour du bras
def forme(p,E,u1,f1,u2,f2,g,pli,long=False):
    """distance au bras posé, dessin simple : deux tubes qui s'affinent, un seul angle doux dehors, un petit pli dedans, jamais plus large que le haut du bras"""
    if long: ep=lambda t:doux(t,TL_,RL_)*(1-.06*pli*np.exp(-((t-L1)/.45)**2))*g; re=.350*g*(1-.06*pli)
    else: ep=lambda t:doux(t,T0,R0_)*(1-.10*pli*np.exp(-((t-L1)/.45)**2))*(g+(1-g)*ss1(2.95,3.3,t))*np.interp(t,[.3,.6,.95,1.11],[.45,.62,.80,1.]); re=.222*g*(1-.10*pli)
    d1,s1=tube(p,E,u1,lambda s:ep(s+L1)); d2,s2=tube(p,E,u2,lambda s:ep(s+L1)); b=np.linalg.norm(p-E,axis=1)-re
    d1=np.where(s1>0,b,d1); d2=np.where(s2<0,b,d2); d=su(d1,d2,(.16-.11*pli)*g)
    if pli>.02: o=unit(u1-u2); d=su(d,np.linalg.norm(p-E-o*(.060*pli*g),axis=1)-(.160 if not long else .285)*g,.10*g)       # angle doux du coude
    return d
def grosseur(s): return s.c.get('carrure',{}).get('br',1.)
def ell(p,c,r): q=(p-np.array(c,float))/np.array(r,float); return (np.linalg.norm(q,axis=1)-1)*min(r)
def buste(p,g=.10):
    """distance au buste du maillot, sans les manches (même dessin que persos.py)"""
    d=ell(p,(0,.02,7.40),(1.05+g,.62+g,1.0)); d=su(d,ell(p,(0,.0,6.35),(.71+g,.46+g,1.05)),.55); d=su(d,ell(p,(0,.05,5.55),(.77+g,.54+g,.70)),.45); return su(d,cone(p,A(-.93,.05,7.84),A(.93,.05,7.84),.33+g*.4,.33+g*.4),.32)
def tourne(p,ax,th):
    c,s=np.cos(th)[:,None],np.sin(th)[:,None]; return p*c+np.cross(ax,p)*s+np.outer(p@ax,ax)*(1-c)
def aisselle(s,q,sd,X,_,t,Sp,u1,C,th):
    """bras levé : le dessous de la manche se referme autour du bras au lieu de tendre une aile jusqu'à la taille"""
    k=float(ss1(.05,.35,th))
    if k<=0: return X
    if 'ais_' not in q: q['ais_']={}
    if sd not in q['ais_']:
        R=q['repos_']; w=ss1(1.25,.80,np.linalg.norm(R-A(sd*1.35,.03,7.25),axis=1))*(ss1(1.04,.94,t) if s.c['type']!='sweat' else ss1(1.35,1.0,t))*np.maximum(ss1(8.0,7.55,R[:,2]),ss1(.30,.70,t))*q['dehors_']; m=np.where(np.linalg.norm(R-A(sd*1.35,.03,7.25),axis=1)<1.5)[0]; q['ais_'][sd]=(m,w[m],voisins(q['o'],len(R),m))
    m,w,G=q['ais_'][sd]; w=(w*k)[:,None]; g=grosseur(s); c=dict(dict(ep=1,tx=1,ta=1,ha=1,ty=1),**s.c.get('carrure',{})); zk=[4.4,5.5,6.25,7.2,7.95,8.30]; kx=[c['ha'],c['ha'],c['ta'],c['tx'],c['ep'],1]; ky=[1,(1+c['ty'])/2,c['ty'],c['ty'],c['ty'],1]; Ci=np.linalg.inv(C); b=A(0,0,-1)-u1*(-u1[2]); co=np.linalg.norm(b); b=b/max(co,1e-6); hx=np.cross(u1,b)
    T_=np.linspace(-.4,1.4,40); sw=s.c['type']=='sweat'; RT=(manche(T_) if not sw else doux(T_,TL_,RL_))*g; RT=np.maximum(RT,np.interp(T_,[.0,.45],[.385,.30])*g) if not sw else RT
    def f(p):
        l=p@Ci[:3,:3].T+Ci[:3,3]; sx,sy=np.interp(l[:,2],zk,kx),np.interp(l[:,2],zk,ky); db=buste(np.c_[l[:,0]/sx,(l[:,1]-.03)/sy+.03,l[:,2]],.13 if sw else .10)*np.minimum(sx,sy); e=p-Sp; tt=e@u1; ra=np.interp(tt,T_,RT); dr=ss1(.30,1.05,tt)*co*g; y=e@b-.011*dr; h=ra+.007*dr; dt=(np.sqrt((y/h)**2+((e@hx)/ra)**2)-1)*ra; return su(db,smax(dt,-tt-.05,.2),.34)
    p=X[m].copy(); p0=p.copy()
    for i in range(30):
        d=f(p); e=.004; N=np.stack([f(p+e*j)-d for j in np.eye(3)],1)/e; n2=(N*N).sum(1); p=p-w*N*(np.clip(d,-.10,.10)/np.maximum(n2,.25))[:,None]
        if i<26: D=G@p-p; N/=np.sqrt(n2)[:,None]+1e-9; D-=N*(D*N).sum(1)[:,None]; p=p+.8*w*D
    if 'cap' not in q['ais_']: q['ais_']['cap']={}
    if sd not in q['ais_']['cap']: R=q['repos_']; q['ais_']['cap'][sd]=(ss1(.75,.35,np.linalg.norm((R-A(sd*1.30,.05,8.0))/A(1.,1.,.9),axis=1))*ss1(.92,.75,t))[m][:,None]
    cap=q['ais_']['cap'][sd]*k
    for _ in range(14): p=p+.6*cap*(G@p-p)                                       # dessus de l'épaule : une seule courbe, sans cran
    X[m]=p; return X
def epaule(s,q,sd,X,XT,t,Sp,Sc,u1,C,ax,th,tau=0.):
    """bras levé : épaule ronde et pleine qui monte avec le bras (demande de Kilyan, 24/12 à 1 h 08). Le tissu est posé sur une vraie forme : trapèze qui monte du cou, épaule ronde, départ du bras.
    Rien ne bouge tant que le bras reste sous l'horizontale (course, trot, bras le long du corps, bras croisés)."""
    k=float(ss1(-.30,.12,(C[:3,:3].T@u1)[2]))
    if k<=0: return X
    g=grosseur(s); sw=s.c['type']=='sweat'; c=dict(dict(ep=1,tx=1,ta=1,ha=1,ty=1),**s.c.get('carrure',{}))
    if 'epa_' not in q: q['epa_']={}
    if sd not in q['epa_']:
        R=q['repos_']; e=c['ep']; w=ss1(1.62,1.05,np.linalg.norm((R-A(sd*1.10*e,.04,7.72))/A(1.,1.,1.),axis=1))*ss1(.34*e,.62*e,R[:,0]*sd)*(ss1(1.45,1.05,t) if sw else ss1(1.02,.90,t))*q['dehors_']; m=np.where(w>1e-3)[0]; m=np.unique(np.r_[m,np.where((np.linalg.norm(R-A(sd*1.10*e,.04,7.72),axis=1)<1.75)&(R[:,0]*sd>.2*e))[0]]); G=voisins(q['o'],len(R),m); a=np.maximum(q['tissu_'][2][sd],ss1(.52*e,1.16*e,R[:,0]*sd)*ss1(7.45,7.95,R[:,2]))[m]; w_=ss1(0,.25,w[m]); a=np.where(w_>0,a,q['tissu_'][2][sd][m])          # le dessus de l'épaule part avec le bras, le dessous reste au buste
        for _ in range(90): a=a+.9*w_*(G@a-a)                                    # le bras entraîne le tissu en douceur, du cou jusqu'à la manche : plus de pli au raccord
        q['epa_'][sd]=(m,w[m],G,a,w_)
    m,w,G,a2,w_=q['epa_'][sd]; w=(w*k)[:,None]; a2=a2[:,None]; zk=[4.4,5.5,6.25,7.2,7.95,8.30]; kx=[c['ha'],c['ha'],c['ta'],c['tx'],c['ep'],1]; ky=[1,(1+c['ty'])/2,c['ty'],c['ty'],c['ty'],1]; Ci=np.linalg.inv(C); b=A(0,0,-1)-u1*(-u1[2]); co=np.linalg.norm(b); b=b/max(co,1e-6); hx=np.cross(u1,b)
    T_=np.linspace(-.4,1.6,44); RT=(manche(T_) if not sw else doux(T_,TL_,RL_))*g; RT=np.maximum(RT,np.interp(T_,[.0,.45],[.385,.30])*g) if not sw else RT; r0=float(np.interp(0,T_,RT)); P3=lambda x:C[:3,:3]@A(*x)+C[:3,3]; N0=P3((sd*.40*c['ep'],.09,7.93)); D0=Sp+u1*.10; ro=r0*1.13
    def f(p):
        l=p@Ci[:3,:3].T+Ci[:3,3]; sx,sy=np.interp(l[:,2],zk,kx),np.interp(l[:,2],zk,ky); db=buste(np.c_[l[:,0]/sx,(l[:,1]-.03)/sy+.03,l[:,2]],.13 if sw else .10)*np.minimum(sx,sy); e=p-Sp; tt=e@u1; ra=np.interp(tt,T_,RT); dr=ss1(.30,1.05,tt)*co*g; y=e@b-.011*dr; h=ra+.007*dr; dt=(np.sqrt((y/h)**2+((e@hx)/ra)**2)-1)*ra; dt=np.where(tt<0,np.linalg.norm(e,axis=1)-r0,dt); return su(su(db,cone(p,N0,D0,.31,ro),.30),dt,.30)
    Y=XT[m]*(1-a2)+(q['v'][m]@C[:3,:3].T+C[:3,3])*a2; p=tourne(Y-Sc,ax,a2[:,0]*th); p=tourne(p,u1,a2[:,0]*tau*ss1(.25,1.55,t[m])) if tau else p; k_=(w_*k)[:,None]; p=X[m]*(1-k_)+(Sp*a2+Sc*(1-a2)+p)*k_
    for i in range(44):
        d=f(p); e=.004; N=np.stack([f(p+e*j)-d for j in np.eye(3)],1)/e; n2=(N*N).sum(1); p=p-w*N*(np.clip(d,-.12,.12)/np.maximum(n2,.25))[:,None]
        if i<40: D=G@p-p; N/=np.sqrt(n2)[:,None]+1e-9; D-=N*(D*N).sum(1)[:,None]; p=p+.85*w*D
    X[m]=p; return X
def manche(t): return doux(t,T0,R0_)*1.22          # manche : 1,3 fois le bras en comptant le tissu qui tombe
def poser(s,q,out,Mx):
    v=q['v']; g=grosseur(s); nom=q['o'].name.split('.')[0][len(s.n):]
    sw=s.c['type']=='sweat'
    if q['kind']=='bras' and not sw:
        for sd in(-1,1):
            S,E0=s.J['s',sd],s.J['e',sd]; u=unit(E0-S); t=(v-S)@u; U,F=Mx['up',sd],Mx['fore',sd]; u1,f1,u2,f2=U[:3,:3]@u,U[:3,:3]@A(0,-1,0),F[:3,:3]@u,F[:3,:3]@A(0,-1,0); E=U[:3,:3]@E0+U[:3,3]; an=np.arccos(np.clip(u1@u2,-1,1)); pl=float(ss1(.15,2.45,an))
            m=np.where(v[:,0]*sd>0)[0]; p=out[m].copy(); w=ss1(L1+L2+.02,L1+L2-.10,t[m]); f=lambda p:forme(p,E,u1,f1,u2,f2,g,pl)
            if 'voisins' not in q: q['voisins']={}
            if sd not in q['voisins']: q['voisins'][sd]=voisins(q['o'],len(v),m)
            G=q['voisins'][sd]; p0=p.copy(); bouge=(t[m]>.30)[:,None]
            for i in range(14):
                d=f(p); e=.004; N=np.stack([f(p+e*k)-d for k in np.eye(3)],1)/e; n2=(N*N).sum(1); p=p-bouge*N*(np.clip(d,-.08,.08)/np.maximum(n2,.25))[:,None]
                if i<11: D=G@p-p; N/=np.sqrt(n2)[:,None]+1e-9; D-=N*(D*N).sum(1)[:,None]; p=p+.55*D*bouge
            p=np.where(bouge,p,(Mx['up',sd][:3,:3]@S+Mx['up',sd][:3,3])+(p-(Mx['up',sd][:3,:3]@S+Mx['up',sd][:3,3]))*.35)
            out[m]+=w[:,None]*(p-p0)
    elif 'tissu_' in q:
        C=Mx['chest']; haut,W3,a_,t_,r_=q['tissu_']; X=np.zeros_like(v); 
        for k,b in enumerate(('pelvis','belly','chest')): X+=W3[:,k:k+1]*(v@Mx[b][:3,:3].T+Mx[b][:3,3])
        XT=X.copy()
        for sd in(-1,1):
            i=np.where(a_[sd]>1e-4)[0]
            if not len(i): continue
            a=a_[sd][i]; S,E0=s.J['s',sd],s.J['e',sd]; u=unit(E0-S); U=Mx['up',sd]; u1=U[:3,:3]@u; uc=C[:3,:3]@u; Sc=C[:3,:3]@S+C[:3,3]; Sp=U[:3,:3]@S+U[:3,3]; ax=np.cross(uc,u1); n=np.linalg.norm(ax); th=np.arctan2(n,uc@u1); ax=ax/n if n>1e-6 else A(1,0,0)
            if sw: Xc=v[i]@C[:3,:3].T+C[:3,3]; X[i]=X[i]*(1-a)[:,None]+Xc*a[:,None]          # manche longue : l'avant-bras part du buste, jamais du bassin (sinon, buste tourné en course, la manche se replie loin de la main)
            p=tourne(X[i]-Sc,ax,a*th); t=t_[sd][i]
            if sw: X=manche_longue(s,q,sd,X,XT,i,a,t,p,Sp,Sc,C,u,u1,ax,th,Mx); continue
            rad=p-np.outer(p@u1,u1); n_=np.linalg.norm(rad,axis=1); b=A(0,0,-1)-u1*(-u1[2]); couche=np.linalg.norm(b); cote=(rad/np.maximum(n_,1e-6)[:,None])@(b/max(couche,1e-6)); X[i]=Sp*a[:,None]+Sc*(1-a)[:,None]+p; X[i,2]+=ss1(.30,1.05,t)*a*couche*g*(-.004-.014*ss1(-.2,1.,cote))          # la manche repose sur le bras et tombe un peu dessous
            if nom=='top': X=aisselle(s,q,sd,X,None,t_[sd],Sp,u1,C,th); X=epaule(s,q,sd,X,XT,t_[sd],Sp,Sc,u1,C,ax,th)
        out=X
    return out
def dehors_(q,v,s):
    """1 sur la face visible du tissu, 0 sur la doublure"""
    n=q['n']
    if s.c['type']=='sweat': return np.ones(len(v))
    r=v-A(0,.03,0); r[:,2]=0; return np.where((v[:,2]<5.75)&((n*r).sum(1)<-.02),0.,1.)
def manche_longue(s,q,sd,X,XT,i,a,t,p,Sp,Sc,C,u,u1,ax,th,Mx):
    """sweat, veste : la manche tourne autour de l'épaule puis du coude sans se vriller, puis elle est posée sur la même forme simple que le bras, un peu plus large ; les petits plis restent"""
    g=grosseur(s); U,F=Mx['up',sd],Mx['fore',sd]; f0=tourne((C[:3,:3]@A(0,-1,0))[None],ax,np.array([th]))[0]; f0=unit(f0-u1*(f0@u1)); f1=U[:3,:3]@A(0,-1,0); f1=unit(f1-u1*(f1@u1)); tau=np.arctan2(np.cross(f0,f1)@u1,f0@f1); p=tourne(p,u1,a*tau*ss1(.25,1.55,t))
    E0=s.J['e',sd]; E=U[:3,:3]@E0+U[:3,3]; u2=F[:3,:3]@u; f2=F[:3,:3]@A(0,-1,0); h=np.cross(u1,u2); n=np.linalg.norm(h); an=np.arctan2(n,u1@u2); h=h/n if n>1e-6 else A(1,0,0); P=Sp*a[:,None]+Sc*(1-a)[:,None]+p; P=E+tourne(P-E,h,an*a*ss1(L1-.26,L1+.26,t)); X[i]=P; X=aisselle(s,q,sd,X,None,t_tout(q,sd),Sp,u1,C,th); X=epaule(s,q,sd,X,XT,t_tout(q,sd),Sp,Sc,u1,C,ax,th,tau)
    if 'long_' not in q: q['long_']={}
    if sd not in q['long_']:
        v=q['v']; S=s.J['s',sd]; tt=q['tissu_'][3][sd]; aa=q['tissu_'][2][sd]; m=np.where((aa>.5)&(tt>.35))[0]; R=np.linalg.norm(v[m]-S-np.outer(tt[m],u),axis=1); b=np.arange(.4,3.25,.1); med=np.array([np.median(R[np.abs(tt[m]-k)<.09]) for k in b]); q['long_'][sd]=(m,(ss1(.45,.95,tt)*ss1(3.10,2.95,tt)*ss1(.8,1.,aa))[m],voisins(q['o'],len(v),m),np.clip((R-np.interp(tt[m],b,med))*.55,-.022,.030))
    m,w,G,off=q['long_'][sd]; w=w[:,None]; pl=float(ss1(.15,2.45,an)); P=X[m].copy(); f=lambda x:forme(x,E,u1,f1,u2,f2,g,pl,True)-off
    for k in range(14):
        d=f(P); e=.004; N=np.stack([f(P+e*j)-d for j in np.eye(3)],1)/e; n2=(N*N).sum(1); P=P-w*N*(np.clip(d,-.08,.08)/np.maximum(n2,.25))[:,None]
        if k<11: D=G@P-P; N/=np.sqrt(n2)[:,None]+1e-9; D-=N*(D*N).sum(1)[:,None]; P=P+.5*w*D
    X[m]=P; return X
def t_tout(q,sd): return q['tissu_'][3][sd]
def doubler(s,q,out):
    """la doublure reste toujours derrière la face visible : elle ne perce plus le bas du maillot en pleine course (cran de Moussa)"""
    if 'dbl_' not in q:
        from scipy.spatial import cKDTree
        v=q['repos_']; d=v-A(0,.03,0); d[:,2]=0; d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; dot=(q['n']*d).sum(1); z=(v[:,2]<5.75)&(np.abs(v[:,0])<1.3); e=np.where(z&(dot>.45))[0]; i=np.where(z&(dot<-.2))[0]; D,k=cKDTree(v[e]).query(v[i],k=5); m=D[:,0]<.17; i,k,D=i[m],e[k[m]],D[m]; w=1/(D+.03)**2; me=q['o'].data; ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); q['dbl_']=(i,k,w/w.sum(1)[:,None],ix.reshape(-1,4))
    i,k,w,F=q['dbl_']; fn=np.cross(out[F[:,2]]-out[F[:,0]],out[F[:,3]]-out[F[:,1]]); N=np.stack([np.bincount(F.ravel(),np.repeat(fn[:,j],4),len(out)) for j in range(3)],1); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; n=(N[k]*w[...,None]).sum(1); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; out=out.copy(); out[i]=(out[k]*w[...,None]).sum(1)-n*.070; return out
def fin(s):
    """bandes de manche : cousues sur le tissu, dans toutes les poses"""
    L=[q for q in s.skinned if q['o'].name.split('.')[0].endswith('lisere')]
    if not L: return
    from scipy.spatial import cKDTree
    T=next(q for q in s.skinned if q['o'].name.split('.')[0]==s.n+'top'); me=T['o'].data; V=np.empty(3*len(me.vertices),np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3).astype(float)
    if 'F4' not in T: ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); T['F4']=ix.reshape(-1,4)
    F=T['F4']
    def nor(X): fn=np.cross(X[F[:,2]]-X[F[:,0]],X[F[:,3]]-X[F[:,1]]); N=np.stack([np.bincount(F.ravel(),np.repeat(fn[:,k],4),len(X)) for k in range(3)],1); return N/(np.linalg.norm(N,axis=1)[:,None]+1e-9)
    n=nor(V)
    for q in L:
        if 'cousu' not in q: d,i=cKDTree(T['v']).query(q['v'],k=8); w=1/(d+.015)**2; q['cousu']=(i,w/w.sum(1)[:,None])
        i,w=q['cousu']; N=(n[i]*w[...,None]).sum(1); N/=np.linalg.norm(N,axis=1)[:,None]; P=(V[i]*w[...,None]).sum(1)+N*q.get('ep',.016); q['o'].data.vertices.foreach_set('co',np.float32(P).ravel()); q['o'].data.update()
def voisins(o,n,m):
    from scipy.sparse import coo_matrix,diags; ed=np.empty(len(o.data.edges)*2,np.int32); o.data.edges.foreach_get('vertices',ed); i,j=ed[::2],ed[1::2]; G=coo_matrix((np.ones(2*len(i)),(np.r_[i,j],np.r_[j,i])),(n,n)).tocsr()[m][:,m]; return diags(1/np.maximum(np.asarray(G.sum(1)).ravel(),1))@G
def preparer(s):
    """une fois par perso, au repos : manches ajustées et nouveaux poids à l'aisselle ; peau du bras plus fine en polygones"""
    g=grosseur(s); sw=s.c['type']=='sweat'; J=s.J
    for q in s.skinned:
        n=q['o'].name.split('.')[0][len(s.n):]; v=q['v']
        if n=='bras' and not sw: m=q['o'].modifiers.new('fin','SUBSURF'); m.levels=m.render_levels=1
        if n=='top':
            at=q['o'].data.attributes['rest'].data; R0=np.empty(3*len(v),np.float32); at.foreach_get('vector',R0); R0=R0.reshape(-1,3).astype(float); z=v[:,2]; c=ss1(6.1,7.3,z); p=ss1(5.95,5.35,z); W3=np.c_[p,np.clip(1-c-p,0,1),c]; G=voisins(q['o'],len(v),np.arange(len(v))); a_,t_={},{}
            for sd in(-1,1):
                S0=A(sd*1.14,.05,7.86); S,E=J['s',sd],J['e',sd]; u=unit(E-S); t0=(R0-S0)@u; da=np.linalg.norm(R0-S0-np.outer(np.clip(t0,0,9),u),axis=1); a=ss1(.0,.20,buste(R0,.13 if sw else .10)-(da-.44))*ss1(.02,.42,t0)*(R0[:,0]*sd>.6)
                bout=ss1(.02,.08,buste(R0,.13 if sw else .10))*ss1(.70,.92,t0)*(R0[:,0]*sd>.9)*(da<.8); a=np.maximum(a,bout)
                for _ in range(5): a=np.maximum(.4*a+.6*(G@a),bout)
                t=(v-S)@u; r=v-S-np.outer(t,u); R=np.linalg.norm(r,axis=1)
                if sw: a_[sd],t_[sd]=a,t; continue
                dehors=unit(A(sd,0,0)-u*(u[0]*sd)); m=(a>.02)&(t>0); ext=(a>.3)&((r@dehors)>.1); b=np.arange(.45,1.11,.1); o_=np.array([np.percentile(R[ext&(np.abs(t-k)<.08)],70) for k in b]); i_=R[(a>.8)&(t>1.02)&(t<1.12)].min()
                arm=doux(t,T0,R0_)*g; Ro=np.interp(t,b,o_); cible=manche(t)*g; k=ss1(.0,.40,t); neuf=np.where((R>(Ro+i_)/2)|(t<.85),cible+np.clip(R-Ro,-.10,.05)*.35,arm+.018*g+np.clip(R-i_,0,.1)*.2); R2=R*(1-k)+np.minimum(neuf,R*1.05)*k; v+=(r*(np.where(m,R2/np.maximum(R,1e-6),1)-1)[:,None])*np.clip(a*1.3,0,1)[:,None]; a_[sd],t_[sd]=a,t
            q['repos_']=v.copy(); q['dehors_']=dehors_(q,v,s); q['tissu_']=(1,W3,a_,t_,0)
        elif not sw and isinstance(q['B'][0],tuple) and q['B'][0][0]=='up' and len(q['B'])==1:              # brassard : posé sur la manche
            sd=q['B'][0][1]; S=J['s',sd]; u=unit(J['e',sd]-S); t=(v-S)@u; r=v-S-np.outer(t,u); R=np.linalg.norm(r,axis=1); arm=doux(t,T0,R0_)*g; R2=manche(t)*g+.030+(R-R.min())*.6+(.012 if n!='brassard' else 0); v+=r*(R2/R-1)[:,None]; q['tissu_']=(0,np.tile(A(0,0,1),(len(v),1)),{sd:np.ones(len(v)),-sd:np.zeros(len(v))},{sd:t,-sd:t},0)
