"""Mains à la demande, même dessin que la main au repos validée (mains_repos.py : peau, ongles, plis, traits), avec d'autres positions de doigts. Ajouté le 26/12 (demande de Kilyan : doigts fins et longs, phalanges visibles, vrais contacts).
Repère : poignet en 0, doigts vers -z, dos de la main vers +y, paume vers -y, pouce vers +x pour la main gauche (sd=1).
  v,f,co = main('ecartee', sd, peau)          'ecartee' : doigts séparés, un peu courbés (mains dans les cheveux) · 'posee' : à plat sur une table · 'genou' : posée sur le genou ou la cuisse, doigts séparés · 'ecrit' : tient un feutre entre le pouce, l'index et le majeur · 'tel' : derrière un téléphone · 'sachet' : pince le haut d'un sachet
  ajoute(p, 'ecartee')                        l'ajoute à un perso : p.pose(dict(mainl='ecartee', …))
Aperçu : python3 mains_poses.py SORTIE.jpg ecartee"""
import numpy as np
from sdf import *
from persos import obj,mat,tubes
from scipy.ndimage import map_coordinates as mc
from scipy.interpolate import PchipInterpolator as PI
from scipy.optimize import least_squares
import mains_repos as R
from mains_repos import ss1,smax,A,un,ongle,palme
B0=[(.170,-.525,.405,1.),(.057,-.550,.445,1.03),(-.057,-.536,.415,.99),(-.162,-.498,.340,.89)]          # index -> auriculaire : x, z de l'articulation, longueur, grosseur
def plie(i,cible,raide=.62):
    """angles des trois phalanges pour que le bout du doigt i arrive sur la cible (x,y,z)"""
    x,z,L,k=B0[i]; c=A(*cible); 
    def bout(q): a,f,e=q; P=A(x,.012,z); return P+sum((L*l*A(e*np.cos(w),-np.sin(w),-np.cos(w)) for l,w in zip((.46,.31,.23),(a,a+f,a+(1+raide)*f))),A(0,0,0))
    r=least_squares(lambda q:np.r_[bout(q)-c,.02*(q[1]-.6)],[.6,.6,0.],bounds=([-.4,.03,-.9],[1.9,1.75,.9])); a,f,e=r.x; return (e,(a,a+f,a+(1+raide)*f)),np.linalg.norm(bout(r.x)-c)
rad=lambda *a:tuple(np.radians(a))
FEUTRE=dict(Q=A(.150,-.300,-.760),d=un(A(-.30,-.52,-.80)),r=.052)                              # où passe le feutre dans la main qui écrit : point de pince, direction vers la pointe, rayon
def poses():
    Q,d,r=FEUTRE['Q'],FEUTRE['d'],FEUTRE['r']; cote=un(np.cross(d,A(0,0,1))); haut=un(np.cross(cote,d)); haut=haut if haut[1]>0 else -haut; cote=cote if cote[0]>0 else -cote; R_=r+.040
    return dict(
        ecartee=dict(d=[(.19,rad(6,15,22)),(.04,rad(4,15,24)),(-.12,rad(6,17,26)),(-.31,rad(9,20,28))],p=(A(.120,-.040,-.150),A(.275,-.085,-.300),A(.395,-.130,-.425),A(.480,-.185,-.530))),
        posee=dict(d=[(.045,rad(6,24,34)),(.0,rad(4,24,36)),(-.05,rad(6,26,38)),(-.12,rad(10,28,38))],p=(A(.120,-.040,-.150),A(.262,-.085,-.310),A(.352,-.120,-.455),A(.400,-.150,-.580))),
        genou=dict(d=[(.17,rad(3,15,20)),(.045,rad(1,15,21)),(-.085,rad(3,16,22)),(-.23,rad(6,18,24))],p=(A(.120,-.040,-.150),A(.290,-.070,-.300),A(.402,-.105,-.430),A(.478,-.150,-.548))),          # posée sur le genou : doigts longs, bien séparés, qui suivent l'arrondi (28/12)
        ecrit=dict(d=[plie(0,Q+haut*R_*1.02+d*.02)[0],plie(1,Q-haut*R_*.55-cote*R_*.85+d*.03)[0],plie(2,A(-.045,-.30,-.60))[0],plie(3,A(-.150,-.27,-.545))[0]],p=(A(.120,-.040,-.150),A(.262,-.120,-.330),A(.292,-.215,-.520),Q+cote*R_*.96-d*.02)),
        sachet=dict(d=[plie(0,(.128,-.225,-.800))[0],plie(1,(.038,-.225,-.850))[0],plie(2,(-.052,-.225,-.825))[0],plie(3,(-.140,-.205,-.745))[0]],p=(A(.120,-.040,-.150),A(.262,-.150,-.330),A(.255,-.285,-.545),A(.120,-.352,-.755))),          # pince le haut d'un sachet : quatre doigts devant, pouce derrière (le bord du sachet passe en y = -.29)
        tendue=dict(d=[(.030,rad(4,10,14)),(.0,rad(3,10,14)),(-.030,rad(4,11,16)),(-.075,rad(6,13,18))],p=(A(.120,-.040,-.150),A(.285,-.050,-.290),A(.385,-.055,-.420),A(.440,-.062,-.548))),          # main tendue pour serrer la main : doigts joints, pouce ouvert
        index=dict(d=[(.02,rad(4,9,13)),(.0,rad(76,158,205)),(-.03,rad(78,160,207)),(-.06,rad(80,160,205))],p=(A(.120,-.040,-.150),A(.262,-.150,-.300),A(.225,-.275,-.430),A(.085,-.318,-.500))),          # il montre du doigt : index tendu, les autres repliés, pouce posé dessus (31/12)
        tacos=dict(d=[(.050,rad(3,24,62)),(.010,rad(2,24,64)),(-.035,rad(3,25,64)),(-.090,rad(5,26,60))],p=(A(.120,-.040,-.140),A(.262,-.150,-.115),A(.335,-.310,-.085),A(.350,-.465,-.110))),          # tient un tacos (3d/objets/tacos.py) : les doigts passent devant, le pouce derrière (01/01)
        porte=dict(d=[(.10,rad(5,9,13)),(.02,rad(4,9,13)),(-.06,rad(5,10,14)),(-.16,rad(7,12,16))],p=(A(.120,-.040,-.150),A(.312,-.110,-.310),A(.285,-.228,-.460),A(.165,-.243,-.590))),          # carnet ouvert posé sur la paume, pouce sur la page
        tel=dict(d=[(.055,rad(0,22,50)),(.010,rad(2,26,56)),(-.035,rad(3,27,58)),(-.085,rad(4,26,54))],p=(A(.120,-.040,-.150),A(.275,-.075,-.285),A(.360,-.130,-.420),A(.395,-.175,-.545))))
def oriente(doigts,paume):
    """matrice (repère de la main -> monde) pour une direction des doigts et une direction de la paume"""
    z=-un(A(*doigts)); y=-A(*paume); y=un(y-z*(y@z)); return np.stack([np.cross(y,z),y,z],1)
def aligne(v,vm,w,wm):
    """rotation qui envoie v sur vm exactement et w vers wm au mieux"""
    b=lambda a,c:np.stack([un(a),un(np.cross(a,c)),un(np.cross(a,np.cross(a,c)))],1); return b(A(*vm),A(*wm))@b(A(*v),A(*w)).T
CACHE={}
def main(nom,sd,peau,h=.009,moins=None):
    """moins : fonction p -> distance d'un objet tenu ; la peau épouse l'objet sans le traverser"""
    if nom=='tacos' and moins is None: import tacos; moins=tacos.dist
    if (nom,h) not in CACHE: CACHE[nom,h]=gauche(poses()[nom],h,moins)
    v,f,k,a=CACHE[nom,h]; v=v.copy(); v[:,0]*=sd; return v,([q[::-1] for q in f] if sd<0 else f),np.c_[np.asarray(peau,float)[:3]*k[0]+k[1],a]
def gauche(G,h,moins=None,fin=1.):
    p,lo,h=grid((-.55,-.62,-1.10),(.62,.22,.20),h)
    d=su(cone(p,(0,0,.15),(0,0,-.12),.135,.150),palme(p),.10); d=su(d,ell(p,(.112,-.058,-.285),(.095,.078,.165)),.06); d=su(d,ell(p,(-.128,-.046,-.290),(.082,.066,.175)),.06)
    O=[]; doigts=[]; plis=[]; axes=[]
    for (x,z,L,k),(ec,fl) in zip(B0,G['d']):
        P=[A(x,.012,z)]
        for l,a in zip((.46,.31,.23),fl): P.append(P[-1]+L*l*A(ec*np.cos(a),-np.sin(a),-np.cos(a)))
        k=k*fin; r=(.0610*k,.0585*k,.0525*k,.0430*k); g=su(su(cone(p,P[0],P[1],r[0],r[1]),cone(p,P[1],P[2],r[1],r[2]),.012),cone(p,P[2],P[3],r[2],r[3]),.012)
        d=su(d,ell(p,P[0]+A(0,.026,.012),(.050*k,.042,.055)),.035); u=un(P[3]-P[2]); a3=fl[2]; n=A(0,np.cos(a3),-np.sin(a3)); n=un(n-u*(n@u)); la,lo_=.0285*k,.0340*k; c=P[3]+u*.006+n*(r[3]*.93); g=ongle(g,p,c,u,n,la,lo_); O.append((c,u,n,la,lo_)); doigts.append(g); plis+=[(P[1],un(P[2]-P[0]),r[1]),(P[2],un(P[3]-P[1]),r[2])]; axes.append(P)
    m=doigts[0]
    for g in doigts[1:]: m=su(m,g,.006)
    d=su(d,m,.022); T=G['p']; RP=np.array((.090,.073,.060,.045))*np.array((1.,1.,1.,1.) if fin==1. else (1.,.5+.5*fin,fin,fin))
    w=np.linspace(0,3,13); X=np.stack([PI(np.arange(4),np.array(T)[:,q])(w) for q in range(3)],1); Y=PI(np.arange(4),RP)(w); po=cone(p,X[0],X[1],Y[0],Y[1])
    for q in range(1,12): po=np.minimum(po,cone(p,X[q],X[q+1],Y[q],Y[q+1]))
    v0=G.get('np',A(.80,.55,0)); u=un(X[-1]-X[-3]); n=un(v0-u*(v0@u)); c=X[-1]-u*.004+n*(RP[3]*.95); po=ongle(po,p,c,u,n,.0330,.0390); d=su(d,po,.030); O.append((c,u,n,.0330,.0390)); plis.append((T[2],un(T[3]-T[1]),RP[2]))
    if moins is not None: d=np.maximum(d,-moins(p))
    v,f=mesh(d,lo,h); ix=((v-lo)/h).T; q=np.stack([mc(g,ix,order=1) for g in doigts]+[mc(po,ix,order=1)]); S=np.sort(q,0); bas=ss1(-.49,-.62,v[:,2]-.25*np.clip(-v[:,1]-.1,0,1)); ig=q.argmin(0); alpha=1-.58*(ig%2)*bas; trait=ss1(.020,.002,S[1]-S[0])*ss1(.045,.010,S[0])*bas; co=np.ones((len(v),3)); pl=np.zeros((len(v),3))
    for c,u,r in plis: q=v-c; s=q@u; Rr=np.linalg.norm(q-s[:,None]*u,axis=1); co*=(1-.24*(np.exp(-(s/.0065)**2)+.5*np.exp(-((s-.016)/.005)**2))*ss1(r*1.5,r*1.2,Rr))[:,None]          # pli de chaque phalange, un peu plus marqué que sur la main au repos
    for c,u,n,la,lo_ in O:
        w=np.cross(n,u); q=v-c; U,W,N=q@u,q@w,q@n; e=(np.abs(W/la)**3+np.abs(U/lo_)**3)**(1/3); pr=np.abs(N)<.030; on=(ss1(1.02,.90,e)*pr)[:,None]; bo=(np.exp(-((e-1.06)/.10)**2)*(np.abs(N)<.022)*np.clip(1.1-.35*(U/lo_),.6,1.3))[:,None]; co=co*(1-on)+co*A(1.12,1.05,1.05)*on; pl=pl+A(.04,.025,.025)*on; so=1-np.clip(.40*bo,0,.8); co=co*so; pl=pl*so          # ongles discrets
    return np.array(v),f,(co*(1-.35*trait)[:,None],pl),alpha
def feutre(x,ecart=0.):
    """distance au feutre tenu (main gauche)"""
    Q,d,r=FEUTRE['Q'],FEUTRE['d'],FEUTRE['r']; return cone(x,Q+d*.30,Q-d*.62,r+ecart,r+ecart)
def objet_feutre(p,coul='#22a24a',sd=1):
    """le feutre tenu par la main droite (sd=-1) ou gauche (sd=1) du perso, en position « ecrit » ; renvoie la pointe dans le repère de la main"""
    Q,d,r=FEUTRE['Q'],FEUTRE['d'],FEUTRE['r']; m=A(sd,1,1); u=np.array([-.62,-.60,-.10,-.095,.28,.31,.38,.43]); R_=np.array([.70,1.,1.,.96,.96,.62,.40,.16])*r; o=tubes([((Q+np.outer(u,d))*m,R_)],mat(p.n+'feutre',coul,rough=.3,spec=.6),p.n+'feutre',p.I+7,14); o.hide_render=True; p.hand[sd].append(('ecrit',o)); return (Q+.435*d)*m
def ajoute(p,nom,cotes=(-1,1)):
    """ajoute cette position aux deux mains du perso (ou d'un seul : cotes=(1,) = la main à droite de l'image quand il est de face, c'est sa main gauche)"""
    for sd in cotes:
        if any(n==nom for n,_ in p.hand[sd]): continue
        v,f,co=main(nom,sd,p.sk,moins=feutre if nom=='ecrit' else None); o=obj(p.n+'main',v,f,p.mskin,p.I+1,co); o.hide_render=True; p.hand[sd].append((nom,o))
def apercu(v,f,c,vues,S=420,z=600):
    import cv2; F=np.array([list(q)+[q[-1]]*(4-len(q)) for q in f]); L=[]
    for nom,az in vues:
        Rz=np.array([[np.cos(az),np.sin(az),0],[-np.sin(az),np.cos(az),0],[0,0,1]]); w=v@Rz.T; P=w[F]; N=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; ok=N[:,1]<0; sh=.45+.55*np.clip(N@un(A(-.4,-.8,.5)),0,1); C=np.clip((c[F].mean(1)[:,:3]*1.)**(1/2.2)*sh[:,None],0,1)*255; im=np.full((S*2,S*2,3),238,np.uint8); xy=np.int32(np.round(np.stack([S+P[:,:,0]*z,S+(-P[:,:,2]-.46)*z],2)*16))
        for i in np.argsort(-P[:,:,1].mean(1)):
            if ok[i]: cv2.fillConvexPoly(im,xy[i],C[i][::-1].tolist(),cv2.LINE_8,4)
        im=cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA); cv2.putText(im,nom,(8,20),0,.55,(0,0,200),1); L.append(im)
    return np.hstack(L)
if __name__=='__main__':
    import sys,cv2; L=[]
    for nom in sys.argv[2:]: v,f,c=main(nom,1,(.72,.36,.20)); L.append(apercu(v,f,c,((nom+' dos',np.pi),('paume',0),('3/4 paume',.8),('cote pouce',np.pi/2),('cote petit doigt',-np.pi/2))))
    cv2.imwrite(sys.argv[1],np.vstack(L)); [print(i,plie(i,c)[1]) for i,c in((0,(.15,-.3,-.75)),(2,(-.045,-.30,-.60)))]
