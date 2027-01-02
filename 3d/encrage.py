"""ENCRAGE : réglage du style « moins de points, plus d'ombres » (24/12). Dosage MOYEN choisi par Kilyan le 24/12. Sans la clé cc['encrage'], post.py ne change rien : l'ancien réglage reste le réglage par défaut.
    p.pose(P); cc=s.render(...); cc['persos']=[encrage.infos(p,face,doux=fille ou jeune)]      # après chaque pose, un par perso visible
    cc['encrage']=dict(scene='nuit')                        scene : calme, jour, nuit, tension, punchline ; le dosage suit (dosage='leger', 'moyen' ou 'fort' pour le forcer)
    cc['lumiere']=(x,y,z)                                   direction vers la lumière, à garder la même pendant tout un plan (sinon : en haut à gauche de la caméra)
    cc['recul']=distance                                    distance caméra-perso retenue pour la taille des motifs : à fixer si la caméra avance pendant le plan
Les motifs sont accrochés à la peau et au tissu (repère de la tête et des os) : ils suivent le perso, sans glisser ni scintiller."""
import math,cv2,numpy as np
A=lambda *a:np.array(a,float); unit=lambda v:v/np.linalg.norm(v); cl=lambda x,a=0.,b=1.:np.clip(x,a,b)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
DOSAGES=dict(leger=dict(seuil=-.02,ombre=.80,raies=.30,points=.45,traits=.50,bande=.09,decor=.35),moyen=dict(seuil=.10,ombre=.92,raies=.60,points=.75,traits=.75,bande=.13,decor=.55),fort=dict(seuil=.20,ombre=1.,raies=.90,points=1.,traits=1.,bande=.16,decor=.80))
SCENES=dict(calme=dict(raies=.30,points=.40,ombre=.90,couleur=1.),jour=dict(raies=.15,points=.40,ombre=.90,couleur=1.),nuit=dict(raies=1.,points=1.,ombre=1.,couleur=1.),tension=dict(raies=1.05,points=.6,ombre=1.,couleur=1.),punchline=dict(raies=1.,points=1.1,ombre=1.,couleur=1.18))
def _lum(h): return sum(k*int(h[i:i+2],16)/255 for k,i in((.30,1),(.59,3),(.11,5)))
SECONDS=('daronne','recruteur')          # seconds rôles : peau simple (une ombre douce, ni points ni raies). PROPRES : lumière de la peau rendue égale avant l'encre (les projecteurs ne la tachent plus), avec les points. Tous les joueurs gardent l'encre et les points (Kilyan, 1/01/2027) ; le daron et le petit frère aussi depuis le 1/01 à 10 h 55, l'arbitre et le gérant depuis 16 h 28
PEAU_OMBRE=(.755,.645,.585)          # ombre du visage des joueurs : un ton plus foncé de leur propre peau, 30 % plus claire qu'avant (Kilyan, 1/01/2027). Avant : (.60,.47,.56), qui tirait sur le violet
PROPRES=('daron','petit_frere','arbitre','gerant')
VESTES=('costume','veste','veste_libre','blouson','gilet','tablier')
def infos(p,face=None,doux=None):
    """ce que le style a besoin de savoir d'un perso posé : repère de la tête et des os (à mettre dans cc['persos'], après p.pose)"""
    doux=bool(p.c.get('femme') or 'visage' in p.c or p.c.get('age',30)<=19) if doux is None else doux          # filles et jeunes : reconnus tout seuls
    S=np.eye(4); q=p.skinned[0]['o']; S=np.array(q.matrix_world,float); J=p.J; B=p.B; O=[]
    def os(n,b,a,c,r): O.append((n,S@np.array(B[b],float),np.array(J[a] if not isinstance(a,np.ndarray) else a,float),np.array(J[c] if not isinstance(c,np.ndarray) else c,float),r))
    v=lambda *a:np.array(a,float); os('cou','neck',v(0,.08,8.0),v(0,.02,8.75),.33); os('buste','chest',v(0,.03,6.3),v(0,.03,7.9),.85); os('bassin','pelvis',v(0,.03,5.0),v(0,.03,6.0),.80)
    for sd in(-1,1): os('bras%d'%sd,('up',sd),('s',sd),('e',sd),.34); os('avant%d'%sd,('fore',sd),('e',sd),('w',sd),.28); os('cuisse%d'%sd,('th',sd),('h',sd),('k',sd),.48); os('tibia%d'%sd,('sh',sd),('k',sd),('a',sd),.36)
    haut_=p.c.get('type')=='sweat' or any(a[0] in VESTES for a in p.c.get('accessoires',()))
    return dict(id=p.c['id'],nez=max([0]+[2 if a[1:]==('forme',) else 1 for a in p.c.get('accessoires',()) if a[0]=='nez_relief']),capuche=p.c.get('hair')=='capuche_serree',plis=any(a[0]=='doudoune' for a in p.c.get('accessoires',())),gros_plan=getattr(p,'gros_plan',0),fille=bool(p.c.get('femme') or 'visage' in p.c),poils=p.poils_visage() if hasattr(p,'poils_visage') else None,hc=p.c.get('hc','#21150f'),souple=1. if haut_ else 0.,HD=np.array(p.HD,float),os=O,face=dict(face or {}),axe=getattr(getattr(p,'face',None),'axe_moustache',None),doux=bool(doux),k=float(getattr(p,'k',1.)),clair=p.c.get('type')!='sweat' and _lum(p.c.get('pants','#000000'))>.55)          # clair : short clair, ombre plus douce entre les jambes
def traits_gp(f):
    """gros plan (01/01) : quelques traits fins selon l'expression (front, entre les sourcils, coin de l'oeil ; jamais sur les joues), chacun avec sa force de 0 à 1 : ils apparaissent et s'effacent en douceur, sans sauter quand il parle"""
    g=lambda k:float(f.get(k) or 0); n=lambda *P:np.array(P,float); s_=lambda a,b,t:float(ss(a,b,t)); L=[]
    L.append((n((.055,.19),(.045,.27),(.055,.34)),s_(.25,.6,g('fur')))); L.append((n((-.055,.20),(-.042,.28),(-.05,.36)),s_(.25,.6,g('fur'))))
    fr=s_(.055,.095,g('bi')); L+=[(n((-.25,.47),(-.05,.505),(.15,.475)),fr),(n((-.13,.565),(.02,.585),(.15,.560)),fr*.8)]          # front plissé
    ll=s_(.09,.17,g('ll')+g('lll')); L+=[(n((-.590,-.025),(-.645,-.010),(-.700,.022)),ll),(n((-.585,-.070),(-.635,-.082),(-.685,-.080)),ll*.8)]          # coin de l'oeil qui rit
    return [(C,w) for C,w in L if w>.03]
def traits(f):
    """petits traits selon l'expression, dans le repère de la tête (azimut, hauteur) : front, entre les sourcils, coin de l'oeil. Visage calme : aucun. Jamais sur les joues : « on dirait des cicatrices » (Kilyan, 1/01/2027)."""
    if 'bz0' in f: d=float(f['bfin']-f['bz0']); f=dict(fur=max(float(f['ride']),.6 if d>.07 else 0.),bi=-.1 if d>.07 else 0.,grin=float(f['plis']))          # visages des filles : autres noms de réglages
    g=lambda k:float(f.get(k) or 0); L=[]; n=lambda *P:np.array(P,float)
    if g('fur')>=.3 and g('bi')<0: L+=[n((-.055,.21),(-.040,.29),(-.050,.38)),n((.060,.19),(.050,.27),(.065,.34))]             # entre les sourcils
    if f.get('_capuche') and (g('fro')>.4 or g('bi')>.09): return [n((-.050,.10),(-.036,.165),(-.046,.235)),n((.046,.09),(.034,.155),(.048,.225))]          # front caché par la capuche : deux petits traits entre les sourcils
    if g('fro')>.4 or g('bi')>.09: L+=[n((-.24,.44),(-.05,.47),(.13,.45)),n((-.13,.53),(.02,.55),(.16,.53))]                    # front plissé
    if g('ll')>.4: L+=[n((.60,-.02),(.70,.01),(.79,.06))]                                                                        # coin de l'oeil qui rit
    return L[:4]
def bouche(p):
    """petits trous entre les mèches ou les locks : on n'y voit plus le décor clignoter, ils prennent la matière du cheveu voisin"""
    from scipy.ndimage import distance_transform_edt as edt
    I=np.round(p['Object Index']); h=I.shape[0]; per=(I>=10)&(I<90); ch=per&(I%10==2); n,lb,sta,_=cv2.connectedComponentsWithStats((~per).astype(np.uint8),connectivity=4); T=[]
    for j in range(1,n):
        if sta[j,4]>(h*.012)**2: continue
        x,y,a,b=sta[j,:4]; s=np.s_[max(0,y-2):y+b+2,max(0,x-2):x+a+2]; m=lb[s]==j; r=(cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0)&~m
        if ch[s][r].mean()>.6: T.append(j)
    lu=(ch&(p['Emission'][...,:3].sum(-1)>.01)&(cv2.erode(per.astype(np.uint8),np.ones((5,5),np.uint8))>0)) if 'Emission' in p else np.zeros_like(ch)          # trou plus petit qu'un pixel : une fenêtre allumée y perce encore
    if not T and not lu.any(): return p
    K=np.ones((3,3),np.uint8); t=np.isin(lb,T)|lu; so=(cv2.erode(ch.astype(np.uint8),K)>0)&~(cv2.dilate(t.astype(np.uint8),np.ones((9,9),np.uint8))>0); t=cv2.dilate(t.astype(np.uint8),np.ones((5,5),np.uint8))>0          # on repart d'un cheveu loin du trou : le bord du trou a déjà pris la couleur du décor
    if not so.any(): return p
    j=edt(~so,return_distances=False,return_indices=True); q=dict(p)
    for k,v in p.items():
        if isinstance(v,np.ndarray) and v.shape[:2]==I.shape: v=v.copy(); v[t]=v[j[0][t],j[1][t]]; q[k]=v
    return q
def reglage(E,q=None):
    """choix de Kilyan (24/12) : moyen partout ; léger pour le calme, le jour, les filles et les jeunes ; fort seulement sur une punchline ou une tension de 1 à 2 s"""
    sc=E.get('scene','nuit'); d=E.get('dosage') or dict(calme='leger',jour='leger',tension='fort',punchline='fort').get(sc,'moyen')
    if q is not None and q.get('doux') and not E.get('dosage'): d=dict(fort='moyen').get(d,'leger')
    D=dict(DOSAGES[d]); S=SCENES[sc]; [D.__setitem__(k,D[k]*S[k]) for k in('raies','points','ombre')]; return D
def grande_forme(F,M,sg,garde):
    """ombre d'un vêtement : on lisse beaucoup, puis on ne garde que la ou les grandes formes (jamais de taches)"""
    M=M.astype(np.float32); G=cv2.GaussianBlur(np.float32(F)*M,(0,0),sg)/np.maximum(cv2.GaussianBlur(M,(0,0),sg),.05)*M; b=(G>.5).astype(np.uint8); n,lb,sta,_=cv2.connectedComponentsWithStats(b)
    if n<2: return np.zeros_like(G)
    s=sta[1:,4]; ok=np.r_[False,s>=max(garde*s.max(),1.5*sg*sg)]; z_=cv2.dilate(ok[lb].astype(np.uint8),np.ones((5,5),np.uint8)); return ss(.44,.56,G)*z_
def jambes(P,OS,Lu,k,carte,tissu,se):
    """pantalon, short : une seule bande d'ombre par jambe, dessinée d'après l'axe de la jambe (hanche, genou, cheville) et non d'après les plis. Elle glisse doucement avec la jambe, elle ne saute pas d'un pas à l'autre."""
    if not tissu.any(): return None
    Lh=Lu*A(1,1,0); Lh=Lh/(np.linalg.norm(Lh)+1e-6)                               # lumière à plat : la bande garde la même largeur de la hanche à la cheville, même genou plié
    S={n:(M[:3,:3]@a+M[:3,3],M[:3,:3]@b+M[:3,3]) for n,M,a,b,r in OS}; best=np.full(len(P),9.); nl=np.zeros(len(P)); haut=np.zeros(len(P))
    for sd in(-1,1):
        H,K=S['cuisse%d'%sd]; K2,C=S['tibia%d'%sd]; w=np.zeros(len(P)); c=np.zeros((len(P),3)); ax=np.zeros((len(P),3)); dm=np.full(len(P),9.); tt=np.zeros(len(P))
        for a,b,l0 in((H,K,0.),(K2,C,1.)):
            e=b-a; t=np.clip((P-a)@e/(e@e),0,1); p=a+np.outer(t,e); d=np.linalg.norm(P-p,axis=1)/k; v=np.exp(-(d/.16)**2/2)+1e-9; c+=p*v[:,None]; ax+=np.outer(v,e/np.linalg.norm(e)); w+=v; tt=np.where(d<dm,l0+t,tt); dm=np.minimum(dm,d)
        n=P-c/w[:,None]; n/=np.linalg.norm(n,axis=1)[:,None]+1e-6; i=dm<best; best=np.where(i,dm,best); ax/=np.linalg.norm(ax,axis=1)[:,None]+1e-9; Lp=Lh-ax*(ax@Lh)[:,None]; Lp/=np.linalg.norm(Lp,axis=1)[:,None]+1e-6; n=n-ax*(n*ax).sum(1)[:,None]; n/=np.linalg.norm(n,axis=1)[:,None]+1e-6; nl=np.where(i,(n*Lp).sum(1),nl); haut=np.where(i,tt,haut)
    pres=(best<.75)&(haut<1.99)&(haut>.02); z_=tissu&(carte(pres.astype(float),1.)>.5); f=carte(nl,2.); h=carte(haut,2.); return ss(.20,.12,f-(se-.10)*.6)*ss(.10,.32,h),z_
def propre(o,mini):
    """enlève les miettes d'ombre et bouche les petits trous : une ombre d'un seul tenant"""
    for inv in(0,1):
        b=((o<.5) if inv else (o>.5)).astype(np.uint8); n,lb,sta,_=cv2.connectedComponentsWithStats(b); pt=np.zeros(n,bool); pt[1:]=sta[1:,4]<mini*(.5 if inv else 1); g=cv2.dilate(pt[lb].astype(np.uint8),np.ones((5,5),np.uint8))>0; o=np.where(g&((o<=.5) if 0 else True),1. if inv else 0.,o) if pt.any() else o
    return o
def poser(m,s0,s,p,c,idx,hero,oeil):
    """s0 : image peinte sans aucun motif ; s : la même avec l'ancienne trame. Rend l'image avec les ombres nettes, les raies et les points à leur place."""
    E=c['encrage']; S=SCENES[E.get('scene','nuit')]; D=reglage(E)
    W,H=m.W,m.H; z=np.minimum(p['Depth'],900).astype(np.float32); h,w=z.shape; I=np.round(p['Object Index']); R=c['cam'][:3,:3]; T=c['cam'][:3,3]; f=c['lens']/24*h; cu,cv_=c.get('centre',(.5,.5)); Lu=unit(A(*c['lumiere'])) if 'lumiere' in c else unit(-.70*R[:,0]+.50*R[:,2]+A(0,0,.78))
    if c.get('alpha'): zm=cv2.erode(z,np.ones((5,5),np.uint8)); z=np.where(z-zm>2.,zm,z)          # perso détouré sans décor : au bord, la profondeur est mélangée au vide ; on reprend celle du perso (taches claires sur l'oreille, 1/01/2027)
    out=s0.copy(); halo=np.zeros((h,w),np.float32); mesure=c.get('mesure',{}); M_o=np.zeros((H,W),np.float32); M_r=M_o.copy(); M_p=M_o.copy(); M_t=M_o.copy(); TR=np.ones((H,W,3),np.float32); PEAU=M_o.copy()
    ys,xs=np.mgrid[0:h,0:w].astype(np.float32)
    def monde(x,y,z_,f_,w_,h_): d=np.stack([(x+.5-w_*cu)/f_,-(y+.5-h_*cv_)/f_,-np.ones_like(x)],-1); return T+z_[...,None]*(d@R.T)
    perso_=(I>=10)&(I<90)
    for q in c.get('persos',()):
        mk=(I//10==q['id'])&perso_
        if mk.sum()<20: continue
        simple=q.get('peau',E.get('peau'))=='simple'; gpj=bool(q.get('gros_plan')) and not simple; q=dict(q,doux=False) if gpj and not q.get('fille') else q; D=reglage(dict(E,dosage=E.get('dosage') or 'moyen') if gpj and not q.get('fille') else E,q); D['points']*=q.get('points_k',1.); D['bande']*=q.get('bande_k',1.); k=q['k']; HD=q['HD']; Hi=np.linalg.inv(HD); eh=np.linalg.norm(HD[:3,0]); zt=max(.5,float(-((HD[:3,3]-T)@R[:,2]))); hp=2.25*eh*(c['lens']/24)/zt; gros=max(float(ss(.17,.24,hp)),float(E.get('gros',0.))*float(ss(.10,.13,hp)),float(q.get('gros_force',0.))); moy=float(ss(.075,.12,hp)); y0,y1,x0,x1=[int(v) for v in(max(0,np.where(mk.any(1))[0][0]-3),min(h,np.where(mk.any(1))[0][-1]+4),max(0,np.where(mk.any(0))[0][0]-3),min(w,np.where(mk.any(0))[0][-1]+4))]
        X,Y=xs[mk],ys[mk]; P=monde(X,Y,z[mk],f,w,h); N=p['Normal'][mk].astype(float); N/=np.linalg.norm(N,axis=1)[:,None]+1e-6; loc=P@Hi[:3,:3].T+Hi[:3,3]; K=(I[mk]%10); nz=p['Normal'].astype(np.float32); tis=(mk&(I%10>=4)).astype(np.float32); sg=(2.2+5.5*gros)*h/675; bt=cv2.GaussianBlur(tis,(0,0),sg)+1e-4; Nt=(cv2.GaussianBlur(nz*tis[...,None],(0,0),sg)/bt[...,None])[mk]; N=np.where((K>=4)[:,None],Nt,N); N/=np.linalg.norm(N,axis=1)[:,None]+1e-6; tete=(K<=3)&(loc[:,2]>-1.30)&(np.linalg.norm(loc[:,:2],axis=1)<1.7)
        # visage : ombre dessinée d'une seule pièce (normales d'un ovale simple, plus un peu du vrai relief)
        el=loc/A(.95,1.02,1.25)**2; el=el@HD[:3,:3].T; el/=np.linalg.norm(el,axis=1)[:,None]+1e-6; t_=(tete&(K<=1))[:,None]; Nd=N*(1-.80*t_)+el*.80*t_; Nd/=np.linalg.norm(Nd,axis=1)[:,None]+1e-6; nl=Nd@Lu; ns=np.where(t_[:,0],el@Lu,nl)                    # ns : sans le nez ni les plis, pour placer les points
        # ombre portée : on marche vers la lumière et on regarde si quelque chose du perso passe devant (menton, cheveux, bras)
        por=np.zeros(len(P)); zz=np.where(mk,z,1e3)
        for j in range(1,31):
            a=(.05+.062*j)*k; Q=P+N*.02*k+Lu*a-T; zq=-(Q@R[:,2]); u=np.round((Q@R[:,0])/zq*f+w*cu-.5).astype(int); v=np.round(-(Q@R[:,1])/zq*f+h*cv_-.5).astype(int); ok=(u>=0)&(u<w)&(v>=0)&(v<h); zs=np.full(len(P),1e3); zs[ok]=zz[v[ok],u[ok]]; por=np.maximum(por,((zq>zs+.05*k)&(zq<zs+1.1*k)).astype(float))
        def carte(v,fl):
            """valeurs du perso lissées, puis agrandies sans déborder sur le décor"""
            a=np.zeros((h,w),np.float32); a[mk]=v; b=mk.astype(np.float32); r=[cv2.resize(cv2.GaussianBlur(i,(0,0),fl)[y0:y1,x0:x1],((x1-x0)*W//w,(y1-y0)*H//h),interpolation=cv2.INTER_LINEAR) for i in(a,b)]; return r[0]/np.maximum(r[1],1e-3)
        fl=max(.7,h/675*(.8+1.5*gros)); g_=carte(nl,fl); n_=carte(ns,fl*1.5); o_=carte(por,fl*np.where(gros>.5,1.5,1.)); Z_=carte(z[mk],.7); sy,sx=slice(y0*H//h,y0*H//h+g_.shape[0]),slice(x0*W//w,x0*W//w+g_.shape[1]); id_=idx[sy,sx]; mm=(id_//10==q['id'])&(id_<90); kk=id_%10; pe=mm&(kk<=1); ch=mm&(kk==2); ti=mm&(kk>=4)
        se=D['seuil']-(.06 if q['doux'] else 0); d_=.016+.03*(1-gros); sv=np.where(ti,se-.09,se); forme=ss(sv+d_,sv-d_,g_); port=ss(.42,.58,o_); cv=np.zeros_like(g_); hh_=cv2.GaussianBlur(ch.astype(np.float32),(0,0),1.5+3.5*gros); dv=(-A(Lu@R[:,0],-Lu@R[:,1])*A(1,1)); dv=dv/np.linalg.norm(dv)*A(.6,1); dv=dv*.105*eh*(c['lens']/24*H)/zt
        for j in range(1,9): cv=np.maximum(cv,cv2.warpAffine(hh_,np.float32([[1,0,dv[0]*j/8],[0,1,dv[1]*j/8]]),(hh_.shape[1],hh_.shape[0])))
        if q.get('capuche'): port=port*(1-pe*carte(tete.astype(float),1.))          # capuche serrée : son bord ne jette pas de tache sur les yeux ni la bouche, l'ombre du visage est dessinée d'un côté
        if not simple and q.get('nez'): zn=carte(np.where(tete,ss(.40,.30,np.abs(loc[:,0]))*ss(-.80,-.72,loc[:,2])*ss(.16,.06,loc[:,2]),0.),1.); port=port*(1-zn*pe); zn=zn if q['nez']<2 else carte(np.where(tete,ss(.32,.24,np.abs(loc[:,0]))*ss(-.62,-.55,loc[:,2])*ss(.16,.06,loc[:,2]),0.),1.); forme=forme*(1-zn*pe)          # nez dessiné (nez_relief) : pas de deuxième tache d'ombre dessus
        if simple: zn=carte(np.where(tete,ss(.46,.36,np.abs(loc[:,0]))*ss(-.80,-.72,loc[:,2])*ss(-.22,-.32,loc[:,2]),0.),1.); port=port*(1-1.*zn*pe)          # le nez ne jette plus de tache sur la bouche : son ombre est dessinée (commun5.nez_relief)
        port=np.maximum(port,ss(.40,.60,cv)*pe*ss(.26,.36,carte(np.where(tete,loc[:,2],-9.),1.)))                                      # ombre des cheveux sur la peau, juste dessous
        omb=np.maximum(forme,port)*mm*(1-ch*.35); tp=hp*H/2.25; Bu=np.linalg.inv(q['os'][1][1]); zb=carte(P@Bu[2,:3]+Bu[2,3],1.); da=np.full(len(P),9.)
        for nb,Mo,a,b,r in q['os']:
            if nb[:4] in('bras','avan'): a_,b_=[Mo[:3,:3]@v_+Mo[:3,3] for v_ in(a,b)]; e=b_-a_; t=np.clip((P-a_)@e/(e@e),0,1); da=np.minimum(da,np.linalg.norm(P-a_-np.outer(t,e),axis=1)/k)
        tronc=ss(.42,.56,carte(da,1.)); haut=ss(5.7,6.5,zb)*ss(8.05,7.55,zb)          # haut du corps : l'ombre sous le bras, pas les plis du ventre ni l'ombre de la tête sur l'épaule
        omb=omb*(1-float(c.get('bras_clairs',0.))*pe*ss(-1.1,-1.35,carte(np.where(tete,0.,-9.),1.)))          # perso éloigné : les deux bras gardent la même couleur de peau
        jambe=jambes(P,q['os'],Lu,k,carte,ti&(kk!=4),se)
        for g__,ga in((mm&(kk==4),.85),(ti&(kk!=4),.35)):                               # vêtements : une grande forme simple sous le bras
            if ga!=.85 and jambe is not None: g__=g__&~jambe[1]
            if g__.any(): omb=np.where(g__,grande_forme(np.maximum(ss(sv+.12,sv-.12,g_),port)*(haut if ga==.85 else 1),g__*(tronc>.5) if ga==.85 else g__,tp*(.20-.10*gros),ga),omb)
        if jambe is not None and q.get('clair'):                                          # short clair : bande adoucie, plus de tache entre les jambes
            Bb=np.linalg.inv(q['os'][2][1]); lb=P@Bb[:3,:3].T+Bb[:3,3]; lx,lz=carte(np.abs(lb[:,0]),1.),carte(lb[:,2],1.); sf=max(1.,.15*tp); cour=ti&(kk!=4)&(lz>3.45); m_=(cour*ss(.84,.66,lx)).astype(np.float32); fm=cour.astype(np.float32); zo=out[sy,sx]; rf=np.median(zo[cour&(lx<.6)],0) if (cour&(lx<.6)).any() else A(1,1,1); sat=lambda c:c/(c.sum(-1,keepdims=True)+.05); pp_=np.exp(-(np.linalg.norm(sat(zo)-sat(rf),axis=-1)/.16)**2)*ss(.30,.46,(zo@A(.3,.59,.11))/(rf@A(.3,.59,.11)+1e-3)); fm=fm*pp_; m_=m_*cv2.GaussianBlur(pp_.astype(np.float32),(0,0),1.5); fb=cv2.GaussianBlur(fm*(lx<.80),(0,0),sf); fl_=cv2.GaussianBlur(zo*(fm*(lx<.80))[...,None],(0,0),sf)/np.maximum(fb,.02)[...,None]; m_*=ss(5.35,5.05,lz)*.92; out[sy,sx]=zo*(1-m_[...,None])+fl_*m_[...,None]
            jambe=(np.where(cour,cv2.GaussianBlur(jambe[0].astype(np.float32),(0,0),sf)*.34,jambe[0]),jambe[1])
        if jambe is not None: omb=np.where(jambe[1],jambe[0],omb); omb=np.where(ti&(kk!=4)&~jambe[1]&(carte(np.array([1. if v<0 else 0. for v in (P@np.linalg.inv(q['os'][2][1])[2,:3]+np.linalg.inv(q['os'][2][1])[2,3]-4.9)]),1.)>.5),0,omb)          # chaussures : aplat, pas d'ombre qui saute
        omb=propre(omb,(W//90)**2*(1.+6*gros))
        if q.get('ombre_douce'):          # veste (26/12) : petite ombre sous l'aisselle côté sombre, bord fondu, jamais de bord droit
            Bc=np.linalg.inv(q['os'][1][1]); lc=P@Bc[:3,:3].T+Bc[:3,3]; Lc=Bc[:3,:3]@Lu; c_=-1. if Lc[0]>0 else 1.; e2=((lc[:,0]*c_-.98)/.30)**2+((lc[:,1]+.10)/.80)**2+((lc[:,2]-6.75)/.75)**2; dz=carte(np.exp(-e2*1.1),fl*2); sf_=max(1.5,.030*tp); g4=mm&(kk==4); dz=cv2.GaussianBlur((dz*g4*ss(.55,.95,tronc)).astype(np.float32),(0,0),sf_)/np.maximum(cv2.GaussianBlur(g4.astype(np.float32),(0,0),sf_),.3); omb=np.where(g4,.34*q['ombre_douce']*dz,omb)
        elif q.get('souple'):          # vestes et sweats (28/12) : l'ombre reste sous le bras mais fond doucement dans le tissu, plus jamais de bloc foncé
            Bc=np.linalg.inv(q['os'][1][1]); lc=P@Bc[:3,:3].T+Bc[:3,3]; Lc=Bc[:3,:3]@Lu; c_=-1. if Lc[0]>0 else 1.; e2=((lc[:,0]*c_-.98)/.34)**2+((lc[:,1]+.10)/.80)**2+((lc[:,2]-6.65)/.85)**2; g5=mm&(kk>=4)&(zb>4.6); g5=g5&~jambe[1] if jambe is not None else g5; sf_=max(1.5,.030*tp); fo=lambda v,s_:cv2.GaussianBlur((v*g5).astype(np.float32),(0,0),s_)/np.maximum(cv2.GaussianBlur(g5.astype(np.float32),(0,0),s_),.3)
            omb=np.where(g5,q['souple']*np.maximum(.36*fo(carte(np.exp(-e2*1.1),fl*2)*ss(.45,.95,tronc),sf_),.24*fo(omb,max(2.5,.060*tp))),omb)
        if q.get('gros_plan'):          # GROS PLAN (31/12) : une seule ombre douce sur le côté du visage. Elle suit la tête, jamais le nez ni la bouche ; ni ombre des cheveux, ni ombre portée
            Ll=Hi[:3,:3]@Lu; c_=-1. if Ll[0]>0 else 1.; ft=pe&(carte(tete.astype(float),1.)>.5); lx=carte(loc[:,0]*c_-.10*(loc[:,2]+.4),fl*2); lz=carte(loc[:,2],1.); bx=.49-.07*ss(-.55,-1.05,lz)+(.045*np.exp(-((lz+.34)/.17)**2)-.045*np.exp(-((lz+.02)/.16)**2) if gpj else 0)          # la pommette avance, l'orbite rentre ; le bord rentre un peu sous la pommette
            cote=ss(bx-.21,bx+.23,lx)*.95; co=pe&~ft; sf_=max(2.,.022*tp); fo=lambda v,m_:cv2.GaussianBlur((v*m_).astype(np.float32),(0,0),sf_)/np.maximum(cv2.GaussianBlur(m_.astype(np.float32),(0,0),sf_),.25); omb=np.where(ft,cote,np.where(co,.80*fo(omb,co),omb)); omb=np.where(ch,.55*fo(omb,ch),omb)
            jo=float((q['face'] or {}).get('joue',0.) or 0.); zo=out[sy,sx]; hb=m.hexc(q['hc']); hb=hb/max(float(hb@A(.3,.59,.11)),.02); lu_=(zo@A(.3,.59,.11))[...,None]; hf=cv2.GaussianBlur(ch.astype(np.float32),(0,0),.8)[...,None]*.80; zo=zo*(1-hf)+lu_*hb*hf          # cheveux et sourcils : leur vraie couleur, sans reflet violet ni vert
            if q.get('poils') is not None:          # petits poils de barbe, un par un : serrés au milieu, de plus en plus rares au bord (01/01)
                Pa,Pb,Pn,Pf=q['poils']; pj=lambda V_:(lambda Q_:(lambda z_:np.c_[((Q_@R[:,0])/z_*f+w*cu)*W/w-sx.start,(-(Q_@R[:,1])/z_*f+h*cv_)*H/h-sy.start])(-(Q_@R[:,2])))(V_-T); ua,ub=pj(Pa),pj(Pb); fa_=ss(.12,.42,Pn@R[:,2]); vu=fa_>.05; Pf=Pf*fa_; cp=np.zeros(zo.shape[:2],np.uint8); ep=W/1080
                for a_,b_,f_ in zip(ua[vu],ub[vu],Pf[vu]):
                    if not(0<a_[0]<cp.shape[1] and 0<a_[1]<cp.shape[0]): continue
                    mi=a_*.45+b_*.55; t_=lambda v:tuple(int(round(float(i)*16)) for i in v); cv2.line(cp,t_(a_),t_(mi),int(255*f_),max(1,round(2*ep*min(1.,eh*(c['lens']/24*H)/zt/420))),cv2.LINE_AA,4); cv2.line(cp,t_(mi),t_(b_),int(200*f_),1,cv2.LINE_AA,4)
                zo=zo*(1-(cp/255.*cv2.GaussianBlur(ft.astype(np.float32),(0,0),1.))[...,None]*np.float32([.58,.65,.69]))
            if jo:          # la bouche pleine : la joue gonflée est ronde (reflet doux en haut, ombre en croissant dessous et vers la bouche, petit pli)
                sj=1. if jo>0 else -1.; aj=min(1.,abs(jo)); lX=carte(loc[:,0]*sj,fl*1.5); lZ=carte(loc[:,2],fl*1.5); dx_,dz_=(lX-.60)/.36,(lZ+.60)/.33; rr=np.hypot(dx_,dz_); an_=np.arctan2(dz_,-dx_)          # an_ : 0 vers la bouche, négatif vers le bas
                bas=ss(1.15,.35,np.abs(an_+.80)); cr_=np.exp(-((rr-1.06)/.27)**2)*bas*aj*ft; omb=np.maximum(omb,.46*cr_); rf=np.exp(-(((lX-.66)/.17)**2+((lZ+.47)/.13)**2))*aj*ft; zo=zo*(1+.15*rf[...,None])
                li=np.exp(-((rr-1.10)/(.050+.020*np.cos(an_+.35)))**2)*ss(.62,.30,np.abs(an_+.35))*aj*ft; zo=zo*(1-li[...,None]*np.float32([.10,.15,.15]))
            out[sy,sx]=zo
        if gpj: co_=cote/.95; omb=np.where(ft,np.maximum(np.where(omb>cote+.01,omb,0),ss(.49,.57,co_)),omb); g_=np.where(ft,se+(.52-co_)*.34,g_).astype(np.float32); n_=np.where(ft,g_,n_); port=np.where(ft,0,port); forme=np.where(ft,0,forme)          # joueur en gros plan (01/01) : peau propre, les points seulement au bord de l'ombre du côté, quelques raies dans l'ombre
        prof=np.maximum(ss(se-.16,se-.52,g_),port*ss(se+.35,se-.05,g_))*mm
        if gpj: prof=np.where(ft,.50*ss(.80,1.,co_)*ss(.97,.88,carte(np.abs(loc[:,0]),1.)),prof)
        # repère accroché au perso, pixel par pixel (seulement où il y a un motif)
        zone=mm&((prof>.02)|((g_<se+D['bande']+.02)&(g_>se-.05)))&(moy>0)&~ch
        ra,po=np.zeros_like(g_),np.zeros_like(g_)
        if zone.any():
            yy,xx=np.where(zone); PP=monde(xx.astype(np.float32)+sx.start,yy.astype(np.float32)+sy.start,Z_[zone],c['lens']/24*H,W,H); l=PP@Hi[:3,:3].T+Hi[:3,3]; kz=kk[zone]; th=(kz<=3)&(l[:,2]>-1.30)&(np.linalg.norm(l[:,:2],axis=1)<1.7); U,V,RR=np.zeros(len(l)),np.zeros(len(l)),np.ones(len(l)); best=np.full(len(l),1e9); sec_=best.copy()
            for n,Mo,a,b,r in q['os']:
                Mi=np.linalg.inv(Mo); e=PP@Mi[:3,:3].T+Mi[:3,3]; ax=unit(b-a); t=(e-a)@ax; Lg=np.linalg.norm(b-a); d=np.linalg.norm(e-a-np.outer(np.clip(t,0,Lg),ax),axis=1)/r; g1=unit(np.cross(ax,A(0,1,.01))); g2=np.cross(ax,g1); az=np.arctan2((e-a)@g1,-((e-a)@g2)*np.sign(g2[1] or 1)*-1); i=d<best; sec_=np.where(i,best,np.minimum(sec_,d)); best=np.where(i,d,best); U=np.where(i,az,U); V=np.where(i,t*k,V); RR=np.where(i,r*k,RR)
            az=np.arctan2(l[:,0],-l[:,1]-.0); U=np.where(th,az,U); V=np.where(th,l[:,2]*eh,V); RR=np.where(th,.95*eh,RR)
            px=(c['lens']/24*H)/c.get('recul',zt); pas=lambda n_:2**(round(math.log2(n_*(H/1350)**.5/px)*2)/2)                  # pas du motif en unités du monde, par paliers : il ne change pas pendant un petit zoom
            def tour(pp): return np.maximum(4,np.round(2*np.pi*RR/pp))                                             # nombre entier de motifs autour du corps : pas de couture
            pr=pas(11.); n=tour(pr*1.35); ph=U/(2*np.pi)*n+V/pr*.74; tri=np.abs((ph%1)-.5)*2; aa=1.6/(pr*px); ep=.24+.34*prof[zone]; ra[zone]=ss(1-ep-aa,1-ep+aa,tri)*ss(.10,.30,prof[zone])*(np.where(th,1.,ss(.05,.40,sec_-best)) if q.get('plis') else 1.)          # doudoune : les raies s'effacent là où la manche rejoint le buste, pas de coupure nette
            def serre(v,a_,b_):
                """efface le motif là où il se tasse trop à l'écran (bord du visage, cou) : plus de moiré ni de scintillement"""
                m_=np.full(g_.shape,np.nan,np.float32); m_[zone]=v; gy,gx=np.gradient(m_); q_=np.nan_to_num(np.hypot(gx,gy),nan=9.); q_=cv2.GaussianBlur(np.minimum(q_,1.).astype(np.float32),(0,0),2.*W/1080); return ss(a_,b_,1080/W/np.maximum(q_[zone],1e-4))
            if gpj: ra[zone]*=serre(ph,5.,8.5)
            pp=pas(13.*c.get('grain',1.)); n=tour(pp); a_=U/(2*np.pi)*n; b_=V/pp; s3=math.sqrt(3); hx=np.full(len(l),9.)
            for ox,oy in((0,0),(.5,s3/2)): e1=(a_-ox)-np.round(a_-ox); e2=((b_-oy)/s3-np.round((b_-oy)/s3))*s3; hx=np.minimum(hx,np.hypot(e1,e2))
            t=(g_[zone]-se)/D['bande']; ry=.45*np.clip(1-t,0,1)**.8*(t>-.6)*(1-forme[zone])*ss(D['bande']*2.2,D['bande']*1.5,n_[zone]-se)*np.where(th,ss(-1.02,-.72,l[:,2]),1); ry=np.minimum(ry,.36)*ss(-.10,.06,t) if gpj else ry; a2=.9/(pp*px); po[zone]=ss(ry+a2,ry-a2,hx)*(ry>.06)*(1-port[zone])*(np.where(ft[zone]|~pe[zone],1,0) if gpj else 1)
            if gpj: po[zone]*=serre(a_,7.*q.get('serre_k',1.),11.*q.get('serre_k',1.))
        tr=np.zeros_like(g_)
        if gros>0:
            lf=(traits_gp(q['face']) if gpj else []) if q.get('gros_plan') else traits(dict(q['face'],_capuche=q.get('capuche'))); lf=[v if isinstance(v,tuple) else (v,1.) for v in lf]
            if lf:
                yy,xx=np.where(pe); PP=monde(xx.astype(np.float32)+sx.start,yy.astype(np.float32)+sy.start,Z_[pe],c['lens']/24*H,W,H); l=PP@Hi[:3,:3].T+Hi[:3,3]; q_=np.stack([np.arctan2(l[:,0],-l[:,1])*.95,l[:,2]],1); val=np.zeros(len(l)); un=1/(eh*(c['lens']/24*H)/zt)
                for C,w_ in lf:
                    t=np.linspace(0,1,56)[:,None]; B=(1-t)**2*C[0]+2*t*(1-t)*(2*C[1]-.5*C[0]-.5*C[2])+t*t*C[2]; dd=np.linalg.norm(q_[:,None]-B[None],axis=2); j=dd.argmin(1); r=(.0098 if gpj else .0150)*np.sin(np.pi*(.10+.80*j/55))**.8*(.65 if q['doux'] else 1.); val=np.maximum(val,w_*ss(r+un,r-un,dd[np.arange(len(l)),j]))
                tr[pe]=val*(l[:,1]<-.1)*(l[:,2]>-1.05)
                if gpj: zo=out[sy,sx]; out[sy,sx]=zo*(1-tr[...,None]*np.float32([.46,.58,.60])); tr=np.zeros_like(g_)          # gros plan : traits fins, d'un ton plus foncé que la peau, jamais noirs
        if q.get('plis') and gros+moy>0:          # doudoune : les coutures entre les boudins sont encrées (creux du relief), comme au stylo
            n0=p['Normal'].astype(np.float32); m0=(mk&(I%10==4)).astype(np.float32); sp=max(1.,1.9*w/1080); b0=cv2.GaussianBlur(m0,(0,0),sp)+1e-3; c1,c2=[cv2.GaussianBlur((n0@np.float32(R[:,j_]))*m0,(0,0),sp)/b0 for j_ in(0,1)]; cr=-(cv2.Sobel(c1,cv2.CV_32F,1,0,ksize=3)-cv2.Sobel(c2,cv2.CV_32F,0,1,ksize=3))/8*(w/1080)*cv2.erode(m0,np.ones((5,5),np.uint8)); cr[int(h*.965):]=0; cr=cv2.resize(cr[y0:y1,x0:x1],(g_.shape[1],g_.shape[0]),interpolation=cv2.INTER_LINEAR); ho_=carte((loc[:,2]>-1.45).astype(float),1.); tr=np.maximum(tr,ss(.030,.062,cr)*(kk==4)*.80*ss(.6,.2,ho_))          # pas sur la capuche : ses fronces restent douces
        # dosage selon la distance : gros plan tout ; plan moyen ombre et très peu de points ; de loin aplats et une ombre
        w_r=np.where(pe,gros*q.get('raies_peau',1.),gros)*D['raies']; w_p=np.where(pe,gros+(1-gros)*moy*.35,0.)*D['points']
        if E.get('tissu','raies')=='points': w_r=np.where(ti,0,w_r); w_p=np.where(ti,(gros+(1-gros)*moy*.5)*D['points'],w_p)
        if q.get('visage_seul'): vs=carte((tete&(np.abs(loc[:,0])<.93)).astype(float),1.)>.5; w_r=w_r*vs; w_p=w_p*vs          # raies et points sur le visage seulement (ni mains, ni oreilles, ni habits)
        if simple: w_r=np.where(pe,0,w_r); w_p=np.where(pe,0,w_p)          # peau : une ombre simple, ni points ni raies (demandé le 25/12)
        if gpj:          # le cou : ni raies ni points, une ombre fondue, et la même peau jusque dans le col (Yanis, 1/01/2027)
            nk=(pe&~ft).astype(np.float32)*ss(-1.40,-1.62,carte(loc[:,2],1.))*(carte(np.abs(loc[:,1]),1.)<1.2)*(carte(np.abs(loc[:,0]),1.)<1.25); w_r=w_r*(1-(pe&~ft&(carte(np.abs(loc[:,1]),1.)<1.2)&(carte(loc[:,2],1.)<-.9))); w_p=w_p*(1-nk); sn=max(3.,.055*tp); mk_=(pe&~ft).astype(np.float32)*(nk>.02); bl_=cv2.GaussianBlur(mk_,(0,0),sn)+1e-4; zo=out[sy,sx]; out[sy,sx]=zo*(1-nk[...,None])+(cv2.GaussianBlur((zo*mk_[...,None]).astype(np.float32),(0,0),sn)/bl_[...,None])*nk[...,None]; omb=omb*(1-nk)+nk*cv2.GaussianBlur((omb*mk_).astype(np.float32),(0,0),sn)/bl_
        if 'Diffuse Color' in p: al_=p['Diffuse Color'][mk][:,:3]; de_=ss(.30,.55,carte(np.where(tete&(K<=1)&(loc[:,2]<-.35),al_.min(1),0.),.8)); w_r=w_r*(1-de_); w_p=w_p*(1-de_); omb=omb*(1-.55*de_)          # dents : ni points ni raies, une ombre légère
        if q.get('gants_clairs'): omb=np.where(kk==7,0,omb)          # gants de gardien : la même couleur des deux côtés (2/01/2027)
        if q.get('peau_claire'): omb=np.where(pe&~ft,omb*(1-q['peau_claire']),omb); w_r=np.where(pe&~ft,w_r*(1-q['peau_claire']),w_r)          # mains et bras lisibles quand ils tombent dans l'ombre
        oe=1-cl(cv2.GaussianBlur(oeil[sy,sx].astype(np.float32),(0,0),1.6)*1.7); ma=lambda A_,v:A_.__setitem__((sy,sx),np.maximum(A_[sy,sx],v)); ma(M_o,omb*oe*D['ombre']); ma(M_r,ra*w_r*oe); ma(M_p,po*w_p*oe); ma(M_t,tr*gros*D['traits']*(.38 if q['doux'] else 1.)*oe)
        TR[sy,sx]=np.where(pe[...,None],np.float32([.60,.47,.56] if simple else q.get('ombre_peau') or PEAU_OMBRE),np.where(ch[...,None],np.float32([.64,.60,.60] if q.get('gros_plan') else [.62,.60,.72]),np.float32([.50,.47,.64])))*mm[...,None]+TR[sy,sx]*(1-mm[...,None])
        if pe.any(): mesure[q['id']]=dict(tete=round(hp,3),libre=round(float(1-((ra*w_r>.08)|(po*w_p>.08))[pe].mean()),3),ombre=round(float((omb>.5)[pe].mean()),3),traits=len(traits(q['face'])) if gros else 0)
        cx=HD[:3,:3]@A(0,0,0)+HD[:3,3]-T; zc=-(cx@R[:,2]); halo=np.maximum(halo,np.exp(-np.maximum(0,np.hypot(xs-(cx@R[:,0]/zc*f+w*cu),ys-(-(cx@R[:,1])/zc*f+h*cv_))/(1.35*eh/zc*f)-1)**2/.55)) if zc>.5 else halo
    bi=cv2.bilateralFilter(out.astype(np.float32),0,.10,max(2.,W/300)); ti_=(((idx>=10)&(idx<90)&(idx%10>=4))*.8).astype(np.float32); ti_=cv2.GaussianBlur(ti_,(0,0),1.)[...,None]; out=out*(1-ti_)+bi*ti_          # la trame du tissu s'efface : un seul motif à la fois, les numéros restent nets
    M_o=np.minimum(M_o,1); c['_ombre']=M_o; c['_lumiere']=Lu; out=out*(1-M_o[...,None])+out*TR*M_o[...,None]; enc=m.hexc('#0a0626')
    vi=(1-cv2.GaussianBlur((((idx>=10)&(idx<90)&(idx%10<=1))*1.).astype(np.float32),(0,0),1.))[...,None]; pt=out*TR*(.94+.03*(1-vi))+np.float32([.02,0,.035])*vi; a=M_p[...,None]*.85; out=out*(1-a)+pt*a; a=(M_r*.62)[...,None]; out=out*(1-a)+(out*.35+enc*.65)*a; a=(M_t*.92)[...,None]; out=out*(1-a)+enc*a
    if S['couleur']!=1: g=m.lum(out)[...,None]; out=cl(g+(out-g)*S['couleur'])
    hl=cv2.resize(halo.astype(np.float32),(W,H))[...,None]; dec=s0+(s-s0)*D['decor']*(1-.85*hl); per=(cv2.GaussianBlur(((idx>=10)&(idx<90)).astype(np.float32),(0,0),.8))[...,None]; bal=(idx==97)[...,None]; return np.where(bal,s,dec*(1-per)+out*per).astype(np.float32)
