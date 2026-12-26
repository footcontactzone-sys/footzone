"""VÉRIFICATION OBLIGATOIRE de toute scène à plusieurs persos, AVANT le calcul : aucun corps, bras, vêtement ou ballon n'en traverse un autre.
Dans un script, une fois chaque perso posé :
    import verif_croise as VC
    G={}                                   # la scène
    G['mehdi']=VC.capture(p)               # copie légère des volumes visibles du perso (puis on peut l'effacer de la mémoire)
    G['ballon']=VC.boule(centre,.64)       # chaque ballon ; un ballon tenu : VC.boule(centre,.64,tenu='nassim')
    G['but']=VC.objets([o1,o2])            # poteaux, banc, voiture… si un perso est à côté
    VC.exige(G)                            # affiche tout et ARRÊTE le script s'il y a un croisement
VC.deplace(g,dx,dy) : même perso ailleurs, sans le recharger. VC.ecran(...) : espace visible entre voisins, en pixels."""
import numpy as np
A=lambda *a:np.array(a,float)
def _maille(o):
    me=o.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(o.matrix_world,float); n=len(me.loops); ix=np.empty(n,np.int32); me.loops.foreach_get('vertex_index',ix); lt=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_total',lt); ls=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('loop_start',ls)
    T=[np.c_[ix[ls],ix[ls+1],ix[ls+2]]]; q=lt>3; T.append(np.c_[ix[ls[q]],ix[ls[q]+2],ix[ls[q]+3]]); T=np.vstack(T); return np.float32(v@M[:3,:3].T+M[:3,3]),T
def _partie(nom,p):
    n=nom.split('.')[0]; n=n[len(p.n):] if n.startswith(p.n) else n; return n
def capture(p):
    """volumes visibles du perso, à sa place"""
    L=[]
    for sd in(-1,1):
        for nm,o in p.hand[sd]:
            if not o.hide_render: L.append(('main '+('gauche' if sd<0 else 'droite'),)+_maille(o))
    mains={o.name for sd in(-1,1) for _,o in p.hand[sd]}
    for o in p.tout():
        if o.hide_render or o.type!='MESH' or o.name in mains or not len(o.data.polygons): continue
        L.append((_partie(o.name,p),)+_maille(o))
    return dict(parts=L,sorte='perso',poignets=np.array([np.array(next((o for _,o in p.hand[sd] if not o.hide_render),p.hand[sd][0][1]).matrix_world)[:3,3] for sd in(-1,1)],float),k=float(getattr(p,'k',1.)))
def objets(L,sorte='objet'): return dict(parts=[(o.name.split('.')[0],)+_maille(o) for o in L if o.type=='MESH'],sorte=sorte)
def boule(c,r=.64,tenu=None): return dict(centre=A(*c),r=float(r),tenu=tenu,sorte='ballon',parts=[])
def deplace(g,dx,dy,dz=0.):
    d=np.float32([dx,dy,dz]); h=dict(g,parts=[(n,v+d,f) for n,v,f in g['parts']])
    if 'centre' in g: h['centre']=g['centre']+d
    if 'poignets' in g: h['poignets']=g['poignets']+d
    return h
def sauve(g,f): np.savez(f,sorte=g['sorte'],poignets=g.get('poignets',np.zeros((2,3))),k=g.get('k',1.),noms=np.array([n for n,_,_ in g['parts']]),**{'v%d'%i:v for i,(_,v,_) in enumerate(g['parts'])},**{'f%d'%i:t for i,(_,_,t) in enumerate(g['parts'])})
def charge(f): z=np.load(f); return dict(sorte=str(z['sorte']),poignets=z['poignets'],k=float(z['k']),parts=[(str(n),z['v%d'%i],z['f%d'%i]) for i,n in enumerate(z['noms'])])
def _boite(g):
    if 'centre' in g: return g['centre']-g['r'],g['centre']+g['r']
    V=[v for _,v,_ in g['parts']]; return np.min([v.min(0) for v in V],0),np.max([v.max(0) for v in V],0)
def _arbre(v,f): from mathutils.bvhtree import BVHTree; return BVHTree.FromPolygons(v.tolist(),f.tolist(),epsilon=0.)
def _zone(v,f,lo,hi):
    m=((v>=lo)&(v<=hi)).all(1); t=m[f].any(1); return f[t]
def croise(a,b):
    """[(partie de a, partie de b, nombre de faces, profondeur en cm)]"""
    R=[]; la,ha=_boite(a); lb,hb=_boite(b); lo,hi=np.maximum(la,lb)-.12,np.minimum(ha,hb)+.12
    if (lo>hi).any(): return R
    if 'centre' in a and 'centre' in b: d=a['r']+b['r']-np.linalg.norm(a['centre']-b['centre']); return [('ballon','ballon',1,d*17.65)] if d>.01 else R
    if 'centre' in b: a,b=b,a; inv=True
    else: inv=False
    if 'centre' in a:
        for n,v,f in b['parts']:
            d=a['r']-np.linalg.norm(v-a['centre'],axis=1); m=d>.012
            if m.any(): R.append((n,'ballon',int(m.sum()),float(d.max()*17.65)) if inv else ('ballon',n,int(m.sum()),float(d.max()*17.65)))
        return R
    X=[(n,v,_zone(v,f,lo,hi)) for n,v,f in a['parts']]; Y=[(n,v,_zone(v,f,lo,hi)) for n,v,f in b['parts']]; X=[(n,v,f,_arbre(v,f)) for n,v,f in X if len(f)]; Y=[(n,v,f,_arbre(v,f)) for n,v,f in Y if len(f)]
    for n,v,f,t in X:
        for m,w,g,u in Y:
            o=t.overlap(u)
            if o: q=np.array(o); P=v[f[np.unique(q[:,0])]].reshape(-1,3); e=np.sort(np.ptp(P,axis=0)); R.append((n,m,len(o),float(e[0]*17.65)))
    return R
def soi(g,tol=1.):
    """mains du perso dans ses propres vêtements ou l'une dans l'autre ; un simple contact (moins de tol cm) est permis"""
    R=[]; M=[q for q in g['parts'] if q[0].startswith('main ')]; T=[q for q in g['parts'] if q[0] in('top','pan','chasub','chasub2')]
    for i,(n,v,f) in enumerate(M):
        if 'poignets' in g: w0=g['poignets'][int(n.endswith('droite'))]; f=f[(np.linalg.norm(v[f].mean(1)-w0,axis=1)>.42*g.get('k',1.))]          # le bord de la manche recouvre le poignet : normal
        if not len(f): continue
        lo,hi=v.min(0)-.1,v.max(0)+.1; t=_arbre(v,f)
        for m,w,h in T+[q for q in M[i+1:] if q[0]!=n]:
            z=_zone(w,h,lo,hi)
            if len(z):
                o=t.overlap(_arbre(w,z))
                if o:
                    q=np.array(o); P=v[f[np.unique(q[:,0])]].reshape(-1,3); e=float(np.sort(np.ptp(P,axis=0))[0]*17.65)
                    if e>tol: R.append((n,m,len(o),e))
    return R
LIENS=('cordon','sifflet','chaine','collier','pendentif','badge','sac','sacs','sacb','bretelle','paquet','gourde'); HABITS=('top','col','colz','capuche','pan','bas','chasub','chasub2','jambes')
def liens(g,tol=.35):
    """colliers, cordons, sifflets et sacs du perso dans ses propres habits (demande de Kilyan, 26/12) : simple contact permis, moins de tol cm. Rapide : distance signée au tissu le plus proche"""
    from scipy.spatial import cKDTree
    R=[]; H=[q for q in g['parts'] if q[0] in HABITS]
    for n,v,f in g['parts']:
        if n not in LIENS or not len(H): continue
        for m,w,h in H:
            c=np.cross(w[h[:,1]]-w[h[:,0]],w[h[:,2]]-w[h[:,0]]); N=np.zeros_like(w); [np.add.at(N,h[:,i],c) for i in range(3)]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; d,i=cKDTree(w).query(v,k=5); e=((v[:,None]-w[i])*N[i]).sum(2).mean(1); pr=(d[:,0]<.25*g.get('k',1.)); q=pr&(e<-tol/17.65)
            if q.any(): R.append((n,m,int(q.sum()),float(-e[q].min()*17.65)))
    return R
def cale_ballon(g,c,sens,r=.64,jeu=.006):
    """pousse le ballon depuis c dans la direction sens jusqu'à ce qu'il touche le buste sans y entrer ; renvoie son centre"""
    s=A(*sens)/np.linalg.norm(sens); V=np.vstack([v[::2] for n,v,_ in g['parts'] if n in('top','bas','pan','cuff')]) ; c=A(*c)
    for _ in range(400):
        if np.linalg.norm(V-c,axis=1).min()>=r+jeu: break
        c=c+s*.01
    return c
def ecart(a,b):
    """plus petite distance entre deux persos, en cm"""
    from scipy.spatial import cKDTree
    p=lambda g:g['centre'][None] if 'centre' in g else np.vstack([v[::3] for _,v,_ in g['parts']]); r=sum(g.get('r',0) for g in(a,b)); return float((cKDTree(p(a)).query(p(b))[0].min()-r)*17.65)
def verifie(G,mini=0.,mains=True,dit=True):
    """mini : distance minimale voulue entre deux persos, en cm. Renvoie la liste des problèmes (vide = tout va bien)."""
    N=list(G); R=[]; B={n:_boite(G[n]) for n in N}
    for i,a in enumerate(N):
        if mains and G[a]['sorte']=='perso': R+=[(a,a)+q for q in soi(G[a])+liens(G[a])]
        for b in N[i+1:]:
            if G[a]['sorte']==G[b]['sorte']=='objet' or (np.maximum(B[a][0],B[b][0])>np.minimum(B[a][1],B[b][1])+max(.12,mini/17.65)).any(): continue
            c=croise(G[a],G[b]); R+=[(a,b)+q for q in c]
            if not c and mini and G[a].get('tenu')!=b and G[b].get('tenu')!=a:
                e=ecart(G[a],G[b])
                if e<mini: R.append((a,b,'trop près','',0,e))
    if dit:
        for q in R: print('CROISEMENT' if q[2]!='trop près' else 'TROP PRÈS ','%s (%s) / %s (%s) : %d faces, %.1f cm'%(q[0],q[2],q[1],q[3],q[4],q[5]))
        print('%d volumes contrôlés : %s'%(len(N),'%d problème(s)'%len(R) if R else 'OK, rien ne se traverse'),flush=True)
    return R
def exige(G,**k):
    R=verifie(G,**k)
    if R: raise SystemExit('Scène refusée : corriger les poses ou les places avant le calcul.')
def ecran(G,cam,vers,lens,L,H):
    """silhouettes à l'écran : {nom: masque}. Voisins : VC.espace(m['a'],m['b']) en pixels (négatif : ils se couvrent)"""
    import cv2; c,t=A(*cam),A(*vers); z=c-t; z/=np.linalg.norm(z); x=np.cross([0,0,1.],z); x/=np.linalg.norm(x); y=np.cross(z,x); fo=lens/24*H if H<=0 else lens/24*H; M={}
    for n,g in G.items():
        im=np.zeros((H,L),np.uint8)
        for _,v,f in g['parts']: d=v-c; q=-(d@z); P=np.c_[L/2+d@x/q*fo,H/2-d@y/q*fo]; T=np.int32(np.round(P[f]*16)); cv2.fillPoly(im,list(T),1,shift=4) if len(T)<4000 else [cv2.fillPoly(im,T[i:i+4000],1,shift=4) for i in range(0,len(T),4000)]
        if 'centre' in g: d=g['centre']-c; q=-(d@z); cv2.circle(im,(int(L/2+d@x/q*fo),int(H/2-d@y/q*fo)),int(g['r']/q*fo),1,-1)
        M[n]=im
    return M
def espace(a,b):
    import cv2; r=int((a&b).sum())
    if r: return -r
    return float(cv2.distanceTransform(1-a,cv2.DIST_L2,5)[b>0].min())
