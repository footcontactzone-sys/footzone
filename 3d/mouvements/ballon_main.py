"""BALLON SOUS LE BRAS, commun à tous (25/12) : la paume et les doigts touchent vraiment le ballon et le portent par-dessous.
prise(p)          la pose du bras gauche (côté droit de l'image), calculée pour le corps du perso : ballon calé contre la hanche, sans rien traverser
placer(p,ballon)  à appeler après p.pose(…) : le ballon se met dans la main, donc il la touche toujours
La main est la main au repos (mains_repos.py) : ses doigts pliés ont déjà l'arrondi du ballon."""
import numpy as np
A=lambda *a:np.array(a,float); un=lambda v:np.asarray(v,float)/np.linalg.norm(v); RAYON=.64
PAUME,DOIGTS,COUDE,HAUT=(-.23,-.18,.96),(-.36,-.79,-.43),(.65,.98,-.45),(-.41,6.08)          # sens de la paume, des doigts, du coude ; y et z du centre du ballon (repère du buste)
def _main(p): return [o for n,o in p.hand[1] if n=='relax'][0]
def creux(p):
    """centre du ballon dans le repère de la main : paume, doigts et pouce au contact, rien dedans"""
    if hasattr(p,'_creux'): return p._creux
    n=len(_main(p).data.vertices); v=np.empty(3*n,np.float32); _main(p).data.vertices.foreach_get('co',v); v=v.reshape(-1,3).astype(float); V=v[v[:,2]<-.05][::3]; k=getattr(p,'k',1.); r=RAYON/k; e=max(1.,abs(v[:,2]).max()/1.0); best=None
    Z=[(V[:,2]>-.5*e)&(np.abs(V[:,0])<.2*e),(V[:,2]<-.55*e)&(V[:,2]>-.72*e)&(V[:,0]<.24*e),(V[:,2]<-.74*e)&(V[:,0]<.24*e),V[:,0]>.27*e]
    for cx in np.arange(.02,.17,.025):
        for cz in np.arange(-.50,-.28,.02):
            q=(V[:,0]-cx)**2+(V[:,2]-cz)**2; m=q<r*r; t=(np.sqrt(r*r-q[m])-V[m,1]).max(); d=np.sqrt(q+(V[:,1]+t)**2)-r; s=sum(min(.12,d[z].min()) for z in Z if z.any())
            if best is None or s<best[0]: best=(s,A(cx,-t,cz),[round(float(d[z].min()),3) for z in Z if z.any()])
    p._creux=best[1]; p._contact=best[2]; return best[1]
def flanc(p):
    """points du buste et du bassin, côté gauche, au repos (sans le bras)"""
    if hasattr(p,'_flanc'): return p._flanc
    S,E=p.J['s',1],p.J['e',1]; L=[]
    for q in p.skinned: v=np.asarray(q['v'],float); u=un(E-S); t=np.clip((v-S)@u,0,3.4); da=np.linalg.norm(v-S-np.outer(t,u),axis=1); L.append(v[(v[:,2]>4.6)&(v[:,2]<7.2)&(v[:,0]>.2)&(da>.62)])
    p._flanc=np.vstack(L); return p._flanc
def prise(p,paume=None,doigts=None,coude=None,haut=None,jeu=.015):
    k=getattr(p,'k',1.); r=RAYON/k; y,z=haut or HAUT; F=flanc(p); q=(F[:,1]-y)**2+(F[:,2]-z)**2; m=q<r*r; x=(F[m,0]+np.sqrt(r*r-q[m])).max()+jeu; C=A(x,y,z)
    d=un(doigts or DOIGTS); a=A(*(paume or PAUME)); a=un(a-d*(a@d)); Y,Z=-a,-d; X=np.cross(Y,Z); c=creux(p); W=C-X*c[0]-Y*c[1]-Z*c[2]; S=p.J['s',1]; T=W-S; pol=A(*(coude or COUDE)); l1,l2=1.80,1.50; D=np.linalg.norm(T); u=T/D; b=(l1*l1-l2*l2+D*D)/(2*D); h=np.sqrt(max(0,l1*l1-b*b)); E=u*b+un(pol-u*(pol@u))*h; f=un(T-E)
    return dict(handr=tuple(T),elbr=tuple(pol),handdr=tuple(-f*.55+d),handxr=tuple(a),mainr='relax'),dict(C=C,W=W,E=S+E,avant=f,poignet=float(np.degrees(np.arccos(np.clip(f@d,-1,1)))),portee=D,dessous=float(np.degrees(np.arccos(a[2]))),degage=float(np.linalg.norm(np.cross(S+E-C,f))))
def placer(p,ballon,rot=(.5,.7),tissu=True):
    from mathutils import Matrix
    M=np.array(_main(p).matrix_world); c=(M@np.r_[creux(p),1.])[:3]; R=M[:3,:3]/np.linalg.norm(M[:3,0]); ballon.matrix_world=Matrix.Translation(c)@Matrix(R.tolist()).to_4x4()@Matrix.Rotation(rot[0],4,'X')@Matrix.Rotation(rot[1],4,'Z')
    if tissu: presser(p,c)
    return c
def presser(p,c,r=RAYON,marge=.010):
    """le tissu (manche, poignet, haut) s'écrase contre le ballon au lieu d'entrer dedans"""
    for q in p.skinned:
        o=q['o']; n=len(o.data.vertices); v=np.empty(3*n,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3).astype(float); M=np.array(o.matrix_world); k=np.linalg.norm(M[:3,0]); c_=(np.linalg.inv(M)@np.r_[c,1.])[:3]; w=v-c_; d=np.linalg.norm(w,axis=1); R=r/k; z=R+.10; m=d<z          # de l'entrée au bord : déplacement progressif, l'ordre des couches est gardé
        if not (d<R+marge).any(): continue
        dm=d.min(); nd=R+marge+(d[m]-dm)/(z-dm)*(z-R-marge); v[m]=c_+w[m]/d[m][:,None]*np.maximum(nd,d[m])[:,None]; o.data.vertices.foreach_set('co',v.astype(np.float32).ravel()); o.data.update()
def controle(p,c,r=RAYON):
    """profondeur maximale de chaque morceau du perso dans le ballon, et distance de la main au ballon"""
    L={}
    for o in p.tout():
        if o.type!='MESH' or o.hide_render: continue
        n=len(o.data.vertices); v=np.empty(3*n,np.float32); o.data.vertices.foreach_get('co',v); M=np.array(o.matrix_world); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; d=np.linalg.norm(v-c,axis=1)-r
        if d.min()<.12: L[o.name]=round(float(d.min()),3)
    return L
