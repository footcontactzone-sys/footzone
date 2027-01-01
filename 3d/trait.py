"""TRAIT : contours plus fins et vivants. FIN (-50 %) choisi par Kilyan le 24/12 : il se met tout seul dès que cc['encrage'] existe. Sans encrage, post.py garde l'ancien contour, au pixel près.
    cc['trait']=.50        pour forcer une autre épaisseur ; None : ancien contour
Le contour ne descend jamais sous 2 pixels en 1080p, même de loin ou dans une foule. Grande photo de groupe (3300 pixels de large) : cc['trait']=.13 et cc['finesse']=.42, pour garder l'épaisseur des planches.
Rien ne dépend du numéro de l'image ni de l'écran : le trait suit le perso, il ne tremble pas.
On garde exactement le même dessin : chaque trait est aminci sur son axe. Plus épais du côté de l'ombre et sous les formes, plus fin du côté de la lumière ; l'intérieur toujours plus fin que le contour.
S'utilise avec le réglage « encrage » (la lumière et les ombres viennent de là)."""
import cv2,numpy as np
cl=lambda x,a=0.,b=1.:np.clip(x,a,b)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
DEDANS=.68; VISAGE=.55          # épaisseur des traits intérieurs, puis de ceux du visage et des doigts, par rapport au contour
def elague(k,n):
    """enlève les petites barbes de l'axe (moins de n pixels) sans raccourcir les vrais traits"""
    V=np.float32([[1,1,1],[1,0,1],[1,1,1]]); q=k.copy(); T=[]
    for _ in range(n): v=cv2.filter2D(q.astype(np.float32),-1,V); e=(q>0)&(v<=1); T.append(e); q=np.where(e,0,q).astype(np.uint8)
    v=cv2.filter2D(q.astype(np.float32),-1,V); b=((q>0)&(v<=1)).astype(np.uint8); r=b.copy()
    for _ in range(n): r=cv2.dilate(r,np.ones((3,3),np.uint8))&k
    return q|r
def axes(I,u):
    """axe continu de chaque trait et sa demi-épaisseur, lissée le long du trait"""
    from skimage.morphology import skeletonize
    b=(I>.5).astype(np.uint8); d=cv2.distanceTransform(b,cv2.DIST_L2,5); k=elague(skeletonize(b>0).astype(np.uint8),int(round(6*u))); n,lb,sta,_=cv2.connectedComponentsWithStats(k,connectivity=8); k=(k>0)&(sta[:,4]>=16*u)[lb]; kf=k.astype(np.float32); sg=6*u; hw=cv2.GaussianBlur(d*kf,(0,0),sg)/np.maximum(cv2.GaussianBlur(kf,(0,0),sg),1e-4); return k,hw
def verres(idx,c,W,H,u):
    """petit bout de décor vu dans un verre de lunettes, au bord du visage : pas d'encre autour, sinon des miettes noires dans la monture"""
    r=np.zeros((H,W),np.float32); C=c['cam']; fo=c['lens']/24*H
    for q in c.get('persos',()):
        d=(q['HD'][:3,3]-C[:3,3])@C[:3,:3]
        if d[2]>-.5: continue
        t=1.25*float(np.linalg.norm(q['HD'][:3,0]))*fo/-d[2]; cu,cv_=c.get('centre',(.5,.5)); x,y=W*cu-d[0]/d[2]*fo,H*cv_+d[1]/d[2]*fo; x0,x1,y0,y1=[int(np.clip(v,0,m)) for v,m in((x-t,W),(x+t,W),(y-t,H),(y+t,H))]
        if x1-x0<8 or y1-y0<8: continue
        z=idx[y0:y1,x0:x1]; fd=((z<10)|(z>=90)).astype(np.uint8); fd=1-cv2.morphologyEx(1-fd,cv2.MORPH_CLOSE,np.ones((2*int(2*u)+1,)*2,np.uint8)); n,lb,st,_=cv2.connectedComponentsWithStats(fd,connectivity=4)
        for j in range(1,n):
            a,b,w,h,s=st[j]
            if a==0 or b==0 or a+w==fd.shape[1] or b+h==fd.shape[0] or s>.05*t*t: continue
            m_=(lb==j).astype(np.uint8); g=cv2.dilate(m_,np.ones((5,5),np.uint8))-m_
            if (z[g>0]%10<=1).mean()>.85: r[y0:y1,x0:x1]=np.maximum(r[y0:y1,x0:x1],cv2.dilate(m_,np.ones((2*int(10*u)+1,)*2,np.uint8)))
    return r
def moustaches(c,W,H,u):
    """moustache vue de loin : le trait n'en cernait qu'un bout, comme un carré gris sous le nez (Kilyan, 30/12). De loin, pas de trait dedans ; de près, rien ne change"""
    r=np.zeros((H,W),np.uint8); C=c['cam']; fo=c['lens']/24*H; cu,cv_=c.get('centre',(.5,.5))
    for q in c.get('persos',()):
        if not q.get('moustache'): continue
        P=[]
        for a in np.linspace(0,2*np.pi,25)[:-1]:
            v=(q['HD']@np.array([.46*np.cos(a),-.92,-.62+.20*np.sin(a),1.]))[:3]-C[:3,3]; d=v@C[:3,:3]; P.append((W*cu-d[0]/d[2]*fo,H*cv_+d[1]/d[2]*fo,-d[2]))
        P=np.array(P)
        if P[:,2].min()<.5 or np.linalg.norm(q['HD'][:3,0])*fo/P[:,2].mean()>120*u: continue
        cv2.fillPoly(r,[np.int32(np.round(P[:,:2]))],1)
    return r>0
def cous(c,p,idx,W,H,u):
    """gros plan : aucun trait entre le cou et la peau visible dans le col, on aurait dit une tête posée sur le corps (Kilyan, 1/01/2027). La ligne du menton et le bord du col restent"""
    r=np.zeros((H,W),bool); L=[q for q in c.get('persos',()) if q.get('gros_plan')]; z=p.get('Depth')
    if not L or z is None: return r
    z=np.minimum(np.float32(z),900); z=cv2.resize(z,(W,H),interpolation=cv2.INTER_NEAREST) if z.shape!=(H,W) else z; C=c['cam']; fo=c['lens']/24*H; cu,cv_=c.get('centre',(.5,.5)); y,x=np.mgrid[0:H,0:W].astype(np.float32); d=np.stack([(x+.5-W*cu)/fo,-(y+.5-H*cv_)/fo,-np.ones_like(x)],-1); P=C[:3,3]+z[...,None]*(d@C[:3,:3].T)
    for q in L: Hi=np.linalg.inv(q['HD']); l=P@Hi[:3,:3].T+Hi[:3,3]; pe=cv2.erode((idx==q['id']*10+1).astype(np.uint8),np.ones((2*int(round(2*u))+1,)*2,np.uint8))>0; r|=pe&(l[...,2]<-1.52)&(l[...,2]>-3.2)&(np.abs(l[...,1])<1.15)&(np.abs(l[...,0])<1.2)
    return r
def meches(s,c,idx,W,H,u):
    """cheveux longs vus de loin : ils devenaient une coulée lisse dans la nuque (Kilyan, 30/12). De loin, on fait ressortir chaque mèche et on fonce celles qui passent derrière la peau, comme sur les planches ; de près, rien ne change"""
    h=(idx>=10)&(idx<90)&(idx%10==2); C=c['cam']; fo=c['lens']/24*H; g=np.zeros((H,W),np.float32)
    for q in c.get('persos',()):
        if not q.get('meches'): continue
        d=(q['HD'][:3,3]-C[:3,3])@C[:3,:3]
        if d[2]>-.5: continue
        t=float(np.linalg.norm(q['HD'][:3,0]))*fo/-d[2]; cu,cv_=c.get('centre',(.5,.5)); x,y=W*cu-d[0]/d[2]*fo,H*cv_+d[1]/d[2]*fo; cv2.circle(g,(int(x),int(y)),int(2.6*t),float(cl((150*u-t)/(60*u))),-1)
    g=g*h
    if g.max()<=0: return s
    # pointes d'un pixel qui dépassent sous le contour, comme de la peinture qui goutte : on remet le décor de derrière
    M=cv2.GaussianBlur((((idx>=10)&(idx<90))).astype(np.float32),(0,0),1.4*u)>.5; pr=cv2.dilate((g>0).astype(np.uint8),np.ones((2*int(16*u)+1,)*2,np.uint8))>0; go=((idx>=10)&(idx<90)&(idx%10==2)&~M).astype(np.uint8); go=(cv2.dilate(go,np.ones((5,5),np.uint8))>0)&pr&~M
    v=((idx>=90)&~(cv2.dilate(go.astype(np.uint8),np.ones((3,3),np.uint8))>0)&~M&~(cv2.dilate(((idx>=10)&(idx<90)).astype(np.uint8),np.ones((5,5),np.uint8))>0)).astype(np.float32); f_=cv2.GaussianBlur(s.astype(np.float32)*v[...,None],(0,0),4*u)/(cv2.GaussianBlur(v,(0,0),4*u)[...,None]+1e-3); go=cv2.GaussianBlur(go.astype(np.float32),(0,0),.7*u)*(~M); go=cl(go*1.6)[...,None]; s=s*(1-go)+f_*go
    w=h.astype(np.float32); Y=s.astype(np.float32)@np.float32([.3,.6,.1]); B=lambda k:cv2.GaussianBlur(Y*w,(0,0),k*u)/(cv2.GaussianBlur(w,(0,0),k*u)+1e-3)
    pe=cv2.GaussianBlur(((idx>=10)&(idx<90)&(idx%10<=1)).astype(np.float32),(0,0),6*u); a,b=B(1.2),B(4.); f=s*(cl(1+(.9*(Y-a)+.8*(a-b))/(Y+.05),.45,1.4)*(1-.42*cl(pe*1.6)))[...,None]
    return s*(1-g[...,None])+f*g[...,None]
def ombres_sol(s,p,c,idx,W,H):
    """ombres de contact au sol (z=0), sous un perso assis ou sous ses pieds : c['ombres_sol']=[(x, y, demi-largeur, demi-profondeur, angle)] dans le monde. Rien si la liste est vide"""
    L=c.get('ombres_sol')
    if not L: return s
    C=c['cam']; R=C[:3,:3]; fo=c['lens']/24*H; cu,cv_=c.get('centre',(.5,.5)); y,x=np.mgrid[0:H,0:W].astype(np.float32); d=np.stack([(x-W*cu)/fo,-(y-H*cv_)/fo,-np.ones_like(x)],-1)@R.T.astype(np.float32); k=np.where(d[...,2]<-1e-4,-C[2,3]/np.minimum(d[...,2],-1e-4),1e6); X,Y=C[0,3]+d[...,0]*k,C[1,3]+d[...,1]*k; o=np.ones((H,W),np.float32)
    for X0,Y0,a,b,t in L: u,v=(X-X0)*np.cos(t)+(Y-Y0)*np.sin(t),(Y-Y0)*np.cos(t)-(X-X0)*np.sin(t); q=ss(0,1,cl(1.5*(1-np.hypot(u/a,v/b)))); o*=1-.58*q
    z=p.get('Z',p.get('Depth.Z',p.get('Depth'))); sol=(idx>=90)&(idx!=98)
    if z is not None and z.shape!=(H,W): z=cv2.resize(np.float32(z),(W,H),interpolation=cv2.INTER_NEAREST)          # calcul en 810, style en 1080
    if z is not None: sol&=np.abs(z-k)<.03*k+.3          # seulement la pelouse, pas ce qui est devant
    o=(1-(1-o)*cv2.GaussianBlur(sol.astype(np.float32),(0,0),.7))[...,None]; return s*(o+(1-o)*m_ombre)
m_ombre=np.float32([.05,.13,.22])          # l'ombre tire vers le bleu nuit
def miettes(s,idx,W,H,u,E=None,N=None,frise=None):
    """une boucle de cheveux toute seule à côté de la tête devenait un point noir (contour des deux côtés ; Kilyan, 30/12) : les bouts de perso minuscules et détachés sont remplacés par le décor de derrière"""
    E=None if E is None else E.copy(); N=None if N is None else N.copy(); (idx,s),E,N=trous(s,idx,W,H,u,E,N); P=(idx>=10)&(idx<90); R=np.zeros((H,W),bool)          # d'abord les trous : un bout du perso de derrière vu dans un trou n'est pas une miette
    for i in np.unique(idx[P]//10):
        q=idx//10==i; M=(cv2.GaussianBlur((q&P).astype(np.float32),(0,0),1.4*u)>.5).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(M,connectivity=8); pt=(st[:,4]<150*u*u)&(st[:,4]<.02*max(1,M.sum())); pt[0]=False
        if frise and i==frise: R|=(q&P)&(cv2.dilate(M,np.ones((5,5),np.uint8))==0)          # boucles plus fines qu'un trait, loin de la tête
        if pt.any(): R|=(cv2.dilate(pt[lb].astype(np.uint8),np.ones((7,7),np.uint8))>0)&q&(M==pt[lb])
    if frise:          # cheveux frisés du petit frère vus de dos : une boucle qui dépasse toute seule fait une petite tache noire à côté de la tête
        M=(cv2.GaussianBlur(((idx//10==frise)&P).astype(np.float32),(0,0),1.4*u)>.5).astype(np.uint8); k=2*int(round(7*u))+1; O=cv2.morphologyEx(M,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))); K=cv2.dilate((idx==frise*10+2).astype(np.uint8),np.ones((5,5),np.uint8))>0; b=((M>0)&(O==0)&K).astype(np.uint8); d=cv2.distanceTransform(1-O,cv2.DIST_L2,5); n,lb,st,_=cv2.connectedComponentsWithStats(b,connectivity=8)
        for j in range(1,n):
            x,y,w,h=st[j,:4]; t=lb[y:y+h,x:x+w]==j
            if d[y:y+h,x:x+w][t].max()>4.5*u: R[y:y+h,x:x+w]|=t&(d[y:y+h,x:x+w]>1.2*u)
        R|=(cv2.dilate(R.astype(np.uint8),np.ones((5,5),np.uint8))>0)&(idx==frise*10+2)&(O==0)
    if not R.any(): return s,idx,E,N
    s=s.astype(np.float32); idx=idx.copy(); I0=idx//10; Rd=cv2.dilate(R.astype(np.uint8),np.ones((3,3),np.uint8))>0; n,lb,st,_=cv2.connectedComponentsWithStats(R.astype(np.uint8),connectivity=8)
    for j in range(1,n):          # chaque miette prend la couleur (et le numéro) de ce qu'il y a derrière : le décor, ou le perso d'à côté
        x,y,w,h=st[j,:4]; m=int(16*u)+3; y0,y1,x0,x1=max(0,y-m),min(H,y+h+m),max(0,x-m),min(W,x+w+m); t=lb[y0:y1,x0:x1]==j; i_=int(np.bincount(I0[y0:y1,x0:x1][t].astype(int)).argmax()); d=cv2.dilate(t.astype(np.uint8),np.ones((3,3),np.uint8))>0; z=s[y0:y1,x0:x1]; v=((I0[y0:y1,x0:x1]!=i_)&~Rd[y0:y1,x0:x1])
        v=(cv2.erode(v.astype(np.uint8),np.ones((3,3),np.uint8))>0)
        if v.sum()<25: continue
        d&=(I0[y0:y1,x0:x1]!=i_)|t
        vf=v.astype(np.float32); q=cv2.GaussianBlur(z*vf[...,None],(0,0),3*u)/(cv2.GaussianBlur(vf,(0,0),3*u)[...,None]+1e-6); _,la=cv2.distanceTransformWithLabels(1-v.astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); tab=np.zeros(la.max()+1,idx.dtype); tab[la[v]]=idx[y0:y1,x0:x1][v]; pr=tab[la]
        a=np.maximum(d.astype(np.float32),cv2.GaussianBlur(d.astype(np.float32),(0,0),.8*u)*((I0[y0:y1,x0:x1]!=i_)|d))[...,None]; s[y0:y1,x0:x1]=z*(1-a)+q*a; idx[y0:y1,x0:x1][d&(I0[y0:y1,x0:x1]==i_)]=pr[d&(I0[y0:y1,x0:x1]==i_)]
        for L in(E,N):
            if L is not None: L[y0:y1,x0:x1][(cv2.dilate(d.astype(np.uint8),np.ones((2*int(3*u)+1,)*2,np.uint8))>0)&((I0[y0:y1,x0:x1]!=i_)|d)]=0
    return s,idx,E,N
def trous(s,idx,W,H,u,E,N):
    """un trou minuscule entre le bras et le corps se remplissait d'encre (contour des deux côtés) : une petite ombre de la couleur d'à côté, sans contour"""
    P=(idx>=10)&(idx<90); T=[]
    for i in np.unique(idx[P]//10):
        M=(cv2.GaussianBlur(((idx//10==i)&P).astype(np.float32),(0,0),1.4*u)>.5).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(1-M,connectivity=4)
        for k in np.where(st[:,4]<330*u*u)[0]:
            x,y,w,h=st[k,:4]
            if x>1 and y>1 and x+w<W-1 and y+h<H-1: T.append((i,k,lb if len(T)==0 or T[-1][0]!=i else T[-1][2]))
    if not T: return (idx,s),E,N
    idx=idx.copy(); s=s.astype(np.float32).copy(); E=None if E is None else E.copy(); N=None if N is None else N.copy()
    for i,k,lb in T:
        ys,xs=np.where(lb==k); m=int(14*u)+4; y0,y1,x0,x1=max(0,ys.min()-m),min(H,ys.max()+m),max(0,xs.min()-m),min(W,xs.max()+m); t=(lb[y0:y1,x0:x1]==k); d=cv2.dilate(t.astype(np.uint8),np.ones((2*int(2*u)+1,)*2,np.uint8))>0; z=s[y0:y1,x0:x1]; v=((idx[y0:y1,x0:x1]//10==i)&~d).astype(np.float32)
        if v.sum()<20: continue
        q=cv2.GaussianBlur(z*v[...,None],(0,0),4*u)/(cv2.GaussianBlur(v,(0,0),4*u)[...,None]+1e-3); a=cv2.GaussianBlur(d.astype(np.float32),(0,0),.9*u)[...,None]; s[y0:y1,x0:x1]=z*(1-a)+q*.84*a; idx[y0:y1,x0:x1][d]=i*10+1
        for L in(E,N):
            if L is not None: L[y0:y1,x0:x1][cv2.dilate(d.astype(np.uint8),np.ones((3,3),np.uint8))>0]=0
    return (idx,s),E,N
def poser(m,s,E,N,p,c,idx,hero,char,TT,MI):
    W,H=m.W,m.H; s,idx,E,N=miettes(s,idx,W,H,W/1080,E,N,c.get('ids',{}).get('petit_frere') if c.get('ombres_sol') else None); s=ombres_sol(s,p,c,idx,W,H); s=meches(s,c,idx,W,H,W/1080); f0=float(c['trait']); tenu=(idx>=96)&(idx<=99); per=(((idx>=10)&(idx<90))|tenu).astype(np.uint8);          # ballon et téléphone : même trait que le perso
    u=W/1080
    # côté lumière / côté ombre du contour : direction du bord comparée à la lumière vue à l'écran
    R=c['cam'][:3,:3]; L=c.get('_lumiere'); L=np.array(L if L is not None else -.7*R[:,0]+.5*R[:,2]+np.array([0,0,.78])); l2=np.array([L@R[:,0],-(L@R[:,1])]); l2=l2/(np.linalg.norm(l2)+1e-6)
    ids=[int(i) for i in np.unique(idx//10) if 1<=i<9]+([9] if tenu.any() else []); ab=np.full((H,W),1e3,np.float32); dans=np.zeros((H,W),bool); cote=np.zeros((H,W),np.float32); Q_=[]          # chaque perso a son propre contour : quand deux persos se touchent, plus de petites pointes entre les deux (28/12)
    for i in ids:
        M=(tenu if i==9 else (idx//10==i)&(per>0)).astype(np.uint8); M=(cv2.GaussianBlur(M.astype(np.float32),(0,0),1.4*u)>.5).astype(np.uint8); q=np.where(M>0,cv2.distanceTransform(M,cv2.DIST_L2,5)-.5,.5-cv2.distanceTransform(1-M,cv2.DIST_L2,5)); g=cv2.GaussianBlur(M.astype(np.float32),(0,0),7*u); gx,gy=cv2.Sobel(g,cv2.CV_32F,1,0),cv2.Sobel(g,cv2.CV_32F,0,1); n=np.hypot(gx,gy)+1e-5; k=-(gx*l2[0]+gy*l2[1])/n; q=q.astype(np.float32); k=k.astype(np.float32); plus=np.abs(q)<ab; ab=np.where(plus,np.abs(q),ab); dans|=q>0; cote=np.where(plus,k,cote); Q_.append((cv2.GaussianBlur(np.clip(q,-60,60),(0,0),1.1*u),k))          # k=1 : bord éclairé, -1 : bord à l'ombre
    omb=c.get('_ombre',np.zeros((H,W),np.float32)); omb=cv2.GaussianBlur(omb.astype(np.float32),(0,0),6*u); k10=idx%10; peau=cv2.GaussianBlur(((k10<=1)&(per>0)).astype(np.float32),(0,0),4*u)
    I=np.maximum(E,N).astype(np.float32)*(1-verres(idx,c,W,H,u)); k,hw=axes(I,u); sd=cv2.GaussianBlur(np.clip(np.where(dans,ab,-ab),-60,60).astype(np.float32),(0,0),1.1*u); pres=np.abs(sd)<4*u; W0=3.*u          # demi-épaisseur de l'ancien contour (6 pixels en 1080p), fixe pour ne pas varier d'une image à l'autre
    pt=[q['HD'][:3,3]-c['cam'][:3,3] for q in c.get('persos',())][:1]; dx,dy=(0.,0.) if not pt else (float(pt[0]@R[:,0]/-(pt[0]@R[:,2])*c['lens']/24*H),float(pt[0]@R[:,1]/(pt[0]@R[:,2])*c['lens']/24*H)); br=cv2.warpAffine(cv2.GaussianBlur(m.BRUSH,(0,0),12*u),np.float32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REFLECT)          # accrochée au perso
    vit=1+.10*np.sin(br*4)                         # petite variation, comme une main qui appuie plus ou moins
    # contour extérieur : suit exactement le bord du perso, là où l'ancien dessin en avait un
    lieu=ss(.18,.42,cv2.GaussianBlur(cv2.dilate((I>.35).astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32),(0,0),2*u)); mo_=(1-.36*cote)*vit; ou=(np.abs(sd)<1)&(lieu>.9); nm=float(mo_[ou].mean()) if ou.sum()>40 else 1.; mo_=mo_/nm; mn=float(c.get('finesse',1.)); la=np.maximum(W0*f0*mo_,1.0*u*mn)          # en moyenne, exactement l'épaisseur demandée
    ex=np.zeros((H,W),np.float32)
    for q,k_ in Q_: l_=np.maximum(W0*f0*(1-.36*k_)*vit/nm,1.0*u*mn); ex=np.maximum(ex,cl(l_-np.abs(q+.15*l_)+.5))
    ex=ex*lieu
    # traits intérieurs : même axe que l'ancien, toujours plus fins que le contour
    ki=k&(np.abs(sd)>W0*.9+1.2*u)&(sd>0); ob=((k10>=5)&(per>0)).astype(np.uint8); r_=2*int(round(3.5*u))+1; fil=(ob>0)&(cv2.morphologyEx(ob,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r_,r_)))==0); ki=ki&~fil          # cordon trop fin pour deux bords : jamais de trait au milieu
    ki=ki&~moustaches(c,W,H,u)&~cous(c,p,idx,W,H,u)
    n_,lb_,st_,_=cv2.connectedComponentsWithStats(ki.astype(np.uint8),connectivity=8); ki=ki&(st_[:,4]>=10*u)[lb_]          # pas de miettes de trait isolées
    ha=cv2.erode(((k10==4)&(per>0)).astype(np.uint8),np.ones((2*int(3*u)+1,)*2,np.uint8)); fr=np.bincount(lb_.ravel(),weights=ha.ravel().astype(float),minlength=n_)/np.maximum(1,st_[:,4]); ki=ki&~((fr>.80)&(st_[:,4]<150*u))[lb_]          # petits traits noirs perdus dans un maillot ou une veste, sous les bras : enlevés (Kilyan, 1/01/2027). Le bord d'un bras qui passe devant le corps est plus long : il reste
    if c.get('ombres_sol'):          # petite étoile d'encre entre deux cordons de capuche : ni un trait ni un détail du visage
        ps=np.bincount(lb_.ravel(),weights=peau.ravel(),minlength=n_)/np.maximum(1,st_[:,4]); ki=ki&~((np.maximum(st_[:,2],st_[:,3])<15*u)&(ps<.15))[lb_]
    D=cv2.distanceTransform((~ki).astype(np.uint8),cv2.DIST_L2,5); D=cv2.GaussianBlur(np.minimum(D,40),(0,0),.8*u); li=np.minimum(hw,W0*1.1)*f0*(c.get('dedans',DEDANS)+(c.get('visage',VISAGE)-c.get('dedans',DEDANS))*cl(peau*1.6))*(.88+.34*omb)*vit; li=np.maximum(li,.50*u*mn); inn=cl(li-D+.75)*(sd>-1)
    bord=ss(-.02,.02,ex-inn).astype(np.float32); bord=np.maximum(bord,ss(.02,.2,ex)); zone=cv2.GaussianBlur(cv2.dilate(per,np.ones((27,27),np.uint8)).astype(np.float32),(0,0),1.5); A=np.maximum(ex,inn)*zone+I*(1-zone)*(1-ss(.2,.6,zone)); c.setdefault('mesure_trait',{})['t']=dict(ancien=2*W0,contour=2*float(np.mean(la[(np.abs(sd)<1)&(lieu>.9)])),dedans=2*float(np.mean(li[ki])) if ki.any() else 0)
    fin=cl(f0/.5*.5+.62,.80,1.)                                                   # un trait très fin reste lisible
    A=A.astype(np.float32); al=A*(.93*bord+.90*(1-bord)*fin)
    # couleur : noir teinté par la matière d'à côté, plus foncé autour du perso
    w_=((per>0)&(I<.35)).astype(np.float32); sg=5*u; C=cv2.GaussianBlur(s.astype(np.float32)*w_[...,None],(0,0),sg)/(cv2.GaussianBlur(w_,(0,0),sg)[...,None]+1e-3); Y=m.lum(C)[...,None]+.03; T=cl(C/Y,0,3.2); T=T*.75+.25; noir=m.hexc('#0a0626'); int_=cl(T*(.105-.025*cl(peau))[...,None]); ext=noir*.62+cl(T*.050)*.38; vu=cl(cv2.GaussianBlur(w_,(0,0),sg)*6)[...,None]; int_=int_*vu+noir*(1-vu); col=int_*(1-bord[...,None])+ext*bord[...,None]; col=col*zone[...,None]+noir*(1-zone[...,None])
    c['ink']=A; c['hero']=hero
    # liserés d'impression rose et vert : plus fins et plus discrets
    r=(.55+.25*f0)*c.get('liseres',1.); q=max(3,round(7*(.45+.55*f0)*u)); e_=E*0+A*char*bord*(1-.75*TT)*(1-.95*MI); g2=m.shift(e_,-q,round(q*.57))*(1-A); g3=m.shift(e_,q,-round(q*.57))*(1-A); s=s*(1-g2[...,None]*.6*r)+m.hexc('#19e68c')*g2[...,None]*.6*r; s=s*(1-g3[...,None]*.5*r)+m.hexc('#ff2e88')*g3[...,None]*.5*r
    # le perso reste détaché : le décor s'éclaircit à peine juste derrière lui
    ho=np.exp(-np.maximum(0,-sd)/(16*u))*(sd<0)*(per==0)*.16*(1-MI*.4); s=s*(1-ho[...,None])+(s*.55+m.hexc('#8a86c8')*.55)*ho[...,None]
    return s*(1-al[...,None])+col*al[...,None]
