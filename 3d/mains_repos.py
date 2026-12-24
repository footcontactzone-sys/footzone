"""La main au repos (« relax »), commune à tous les persos. Corrigée le 24/12 : NE PAS REFAIRE.
Repère : poignet en 0, doigts vers -z, dos de la main vers +y, paume vers -y. La main gauche (sd=1) est dessinée, la droite (sd=-1) est son miroir :
le pouce est du côté du torse/devant quand le bras pend (+x pour la gauche, -x pour la droite), comme sur une vraie main."""
import numpy as np
from sdf import *
from scipy.ndimage import map_coordinates as mc
def ss1(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
smax=lambda a,b,k:-su(-a,-b,k)
A=lambda *a:np.array(a,float); un=lambda v:v/np.linalg.norm(v)
# de l'index à l'auriculaire : x, z de l'articulation, longueur, écart de côté, flexion des trois phalanges (degrés), grosseur
DOIGTS=((.170,-.525,.405,-.026,(13,41,57),1.),(.057,-.550,.445,.000,(17,47,64),1.03),(-.057,-.536,.415,.026,(21,53,70),.99),(-.162,-.498,.340,.060,(25,57,74),.89))
POUCE=(A(.120,-.040,-.150),A(.250,-.076,-.330),A(.318,-.102,-.500),A(.340,-.116,-.640)); RP=(.090,.073,.062,.047)
def ongle(d,p,c,u,n,la,lo):
    """la peau est aplatie puis creusée d'un cheveu : l'ongle est une couleur de la peau, pas un objet posé dessus"""
    w=np.cross(n,u); q=p-np.float32(c); U,W,N=q@np.float32(u),q@np.float32(w),q@np.float32(n); e=(np.abs(W/la)**3+np.abs(U/lo)**3)**(1/3)
    return np.where((e<1.5)&(np.abs(N)<.045),smax(d,(N+.30*W**2/la)+.0022*ss1(1.06,.94,e)-.0075*ss1(1.0,1.5,e),.005),d)
def palme(p):
    """plus étroite au poignet, plus large aux articulations, un peu bombée sur le dos"""
    q=np.array(p); w=.70+.30*ss1(-.02,-.40,q[...,2]); q[...,0]/=w; q[...,1]+=.35*q[...,0]**2; return box(q,(0,.010,-.330),(.226,.088,.225),.086)*.85
CACHE={}
def main(sd,peau,h=.009):
    """-> sommets, faces, couleurs. Une seule forme, calculée une fois ; la droite est le miroir de la gauche.
    La 4e valeur change d'un doigt à l'autre : le contour y trace un seul trait fin, net de près comme de loin."""
    if h not in CACHE: CACHE[h]=gauche(h)
    v,f,k,a=CACHE[h]; v=v.copy(); v[:,0]*=sd; return v,([q[::-1] for q in f] if sd<0 else f),np.c_[np.asarray(peau,float)[:3]*k[0]+k[1],a]
def gauche(h):
    p,lo,h=grid((-.40,-.50,-1.06),(.50,.22,.20),h)
    d=su(cone(p,(0,0,.15),(0,0,-.12),.135,.150),palme(p),.10)                    # poignet, paume
    d=su(d,ell(p,(.112,-.058,-.285),(.095,.078,.165)),.06); d=su(d,ell(p,(-.128,-.046,-.290),(.082,.066,.175)),.06)        # base du pouce, bord de la main
    d=su(d,cone(p,(.150,-.030,-.300),(.225,-.050,-.405),.052,.030),.07)                                             # peau entre le pouce et l'index
    O=[]; doigts=[]; plis=[]
    for x,z,L,ec,fl,k in DOIGTS:
        P=[A(x,.012,z)]
        for l,a in zip((.46,.31,.23),np.radians(fl)): P.append(P[-1]+L*l*A(ec*1.6,-np.sin(a),-np.cos(a)))
        r=(.0610*k,.0590*k,.0535*k,.0445*k); g=su(su(cone(p,P[0],P[1],r[0],r[1]),cone(p,P[1],P[2],r[1],r[2]),.012),cone(p,P[2],P[3],r[2],r[3]),.012)
        d=su(d,ell(p,P[0]+A(0,.026,.012),(.050*k,.042,.055)),.035); u=un(P[3]-P[2]); n=A(1,0,0); n=un(np.cross(u,n)); n=n if n[1]>0 or n[2]<0 else -n; n=n if n@A(0,1,-.4)>0 else -n; la,lo_=.0300*k,.0350*k; c=P[3]+u*.006+n*(r[3]*.93); g=ongle(g,p,c,u,n,la,lo_); O.append((c,u,n,la,lo_)); doigts.append(g); plis+=[(P[1],un(P[2]-P[0]),r[1]),(P[2],un(P[3]-P[1]),r[2])]
    m=doigts[0]
    for g in doigts[1:]: m=su(m,g,.012)
    d=su(d,m,.022)
    from scipy.interpolate import PchipInterpolator as PI                                                         # pouce : une seule courbe douce, de plus en plus fine
    w=np.linspace(0,3,13); X=np.stack([PI(np.arange(4),np.array(POUCE)[:,q])(w) for q in range(3)],1); Y=PI(np.arange(4),RP)(w); po=cone(p,X[0],X[1],Y[0],Y[1])
    for q in range(1,12): po=np.minimum(po,cone(p,X[q],X[q+1],Y[q],Y[q+1]))
    d=su(d,po,.050); u=un(X[-1]-X[-3]); n=A(.80,.55,0); n=un(n-u*(n@u)); c=X[-1]-u*.004+n*(RP[3]*.95); d=ongle(d,p,c,u,n,.0345,.0400); O.append((c,u,n,.0345,.0400)); plis.append((POUCE[2],un(POUCE[3]-POUCE[1]),RP[2]))
    v,f=mesh(d,lo,h); ix=((v-lo)/h).T; q=np.stack([mc(g,ix,order=1) for g in doigts]); Q=np.sort(q,0); bas=ss1(-.49,-.62,v[:,2]); alpha=1-.58*(q.argmin(0)%2)*ss1(-.48,-.69,v[:,2]); trait=ss1(.020,.002,Q[1]-Q[0])*ss1(.045,.010,Q[0])*bas; co=np.ones((len(v),3)); pl=np.zeros((len(v),3))
    pm=ss1(.0,-.03,v[:,1]); x,y,z=v.T; lig=np.maximum(np.exp(-((z+.455+.35*(x+.02)**2-.10*x)/.008)**2)*ss1(.17,.10,x)*ss1(-.21,-.15,x),np.exp(-((np.hypot((x-.20)/.155,(z+.235)/.215)-1)/.045)**2)*ss1(-.15,-.20,z)*ss1(.20,.10,x)); co*=(1-.26*lig*pm)[:,None]       # deux lignes légères dans la paume
    for c,u,r in plis: q=v-c; s=q@u; R=np.linalg.norm(q-s[:,None]*u,axis=1); co*=(1-.16*np.exp(-(s/.007)**2)*ss1(r*1.5,r*1.2,R))[:,None]
    for c,u,n,la,lo_ in O:
        w=np.cross(n,u); q=v-c; U,W,N=q@u,q@w,q@n; e=(np.abs(W/la)**3+np.abs(U/lo_)**3)**(1/3); pr=np.abs(N)<.030; on=(ss1(1.02,.90,e)*pr)[:,None]; bo=(np.exp(-((e-1.06)/.10)**2)*(np.abs(N)<.022)*np.clip(1.1-.35*(U/lo_),.6,1.3))[:,None]; co=co*(1-on)+co*A(1.20,1.10,1.10)*on; pl=pl+A(.07,.045,.045)*on; so=1-np.clip(.50*bo,0,.8); co=co*so; pl=pl*so
    return np.array(v),f,(co*(1-.35*trait)[:,None],pl),alpha
if __name__=='__main__':
    import sys,cv2,time; t=time.time(); L=[]
    for sd in(-1,1):
        v,f,c=main(sd,(.55,.25,.11)); F=np.array(f); print(sd,len(v),round(time.time()-t,1))
        for nom,az in(('dos',np.pi),('paume',0),('3/4 dos pouce',sd*2.3),('3/4 paume pouce',sd*.8),('cote pouce',sd*np.pi/2),('cote petit doigt',-sd*np.pi/2)):
            Rz=np.array([[np.cos(az),np.sin(az),0],[-np.sin(az),np.cos(az),0],[0,0,1]]); w=v@Rz.T; P=w[F]; N=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; ok=N[:,1]<0; sh=.45+.55*np.clip(N@un(A(-.4,-.8,.5)),0,1); C=np.clip((c[F].mean(1)[:,:3]*1.)**(1/2.2)*sh[:,None],0,1)*255; S=420; im=np.full((S*2,S*2,3),238,np.uint8); xy=np.int32(np.round(np.stack([S+P[:,:,0]*600,S+(-P[:,:,2]-.42)*600],2)*16))
            for i in np.argsort(-P[:,:,1].mean(1)):
                if ok[i]: cv2.fillConvexPoly(im,xy[i],C[i][::-1].tolist(),cv2.LINE_8,4)
            im=cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA); cv2.putText(im,('droite ' if sd<0 else 'gauche ')+nom,(8,20),0,.55,(0,0,200),1); L.append(im)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[:6]),np.hstack(L[6:])]))
