"""Vidéo 2, mercredi 30/12 : « La daronne »."""
from moteur import *
V=Voix('daronne'); T=V.total(); TQ=V('daronne')-.05; T10=V('dix')-.05; TH=V("c'était")-.10; TW=V('wallah')-.02; TS=V('si')-.08; TF=V('footzone')-.03; TP=V('problème')-.4; TR=V('repas')-.32; TF1=V('froid')-.04; TD=V('ton')-.08; TD1=V('ronfle')-.04; TE=V('et')-.08; TC=V('claquettes-chaussettes')-.10; TA=V('douze')-.08; TU=V("t'es")-.08; TU2=V('fugitif')-.06
TB=V('footzone',1)-.06; TM=V('crées')-.18; TL=V('lieu')-.02; TH1=V("l'heure")-.02; TV=V('envoies')-.22; TV2=V('lien')+.05; TT1=V('rassurée')-.30; TX=V('par')-.08; TX2=V('trouver')-.06; TZ0=V('envoie')-.06; TZ=V('footzone',2)-.06; FIN=round((T+.62)*24)/24
AF=None
def affiche():
    """avis de recherche avec le visage de Nassim"""
    n,m=900,1180; p=Image.new('RGB',(n,m),(244,226,184)); d=ImageDraw.Draw(p); A_=lambda s:ImageFont.truetype(ANT,s); d.rectangle((24,24,n-25,m-25),outline=(72,38,26),width=10); d.text((n/2,130),'RECHERCHÉ',font=A_(176),fill=(72,38,26),anchor='mm'); v=im('m_porte')[590:990,352:752]; v=cv2.resize(v,(620,620),interpolation=cv2.INTER_CUBIC); p.paste(Image.fromarray(v[...,::-1]),(140,238)); d.rectangle((140,238,759,857),outline=(72,38,26),width=8); d.text((n/2,930),'PAR SA DARONNE',font=A_(104),fill=(190,36,48),anchor='mm'); d.text((n/2,1040),'VU AVEC UN BALLON',font=A_(66),fill=(72,38,26),anchor='mm'); a=np.float32(p)[...,::-1]; r=np.random.default_rng(4); g=cv2.resize(cv2.GaussianBlur(r.normal(0,1,(118,90)).astype(np.float32),(0,0),3),(n,m)); return np.uint8(np.clip(a+g[...,None]*40,0,255))
def recherche(t):
    global AF
    AF=affiche() if AF is None else AF; f=np.uint8(cv2.GaussianBlur(im('m_joue'),(0,0),14)*.62); u=t-TU2; z=(1.+.35*(1-min(1,max(0,u+.10)/.12))**2)*.98 if u>-.10 else 0
    if z<=0: return f
    M=cv2.getRotationMatrix2D((450,590),3.,z); M[:,2]+=(90,560); dx,dy=sec(t,TU2,18,.28); M[:,2]+=(dx,dy); a=cv2.warpAffine(np.full(AF.shape[:2],255,np.uint8),M,(W,H)); o=cv2.GaussianBlur(np.float32(np.roll(a,26,0)),(0,0),24)[...,None]/255*.6; f=np.float32(f)*(1-o); a=np.float32(a)[...,None]/255; return np.uint8(f*(1-a)+cv2.warpAffine(AF,M,(W,H),flags=cv2.INTER_AREA)*a)
T1=T2=None; I=json.load(open(ICI1+'/cap/m_match.json'))
def appli(t):
    global T1,T2
    T1=T1 or Tel('m_city'); T2=T2 or Tel('m_city',372); c=I['card']
    if t<TV:
        f=T1.frame('m_nouveau' if t<TL-.16 else 'm_j1'); T1.doigt(f,I['btn'],(t-TL+.44)/.32); T1.ligne(f,[c[0]+100,c[1]+8,1,1],0)
        if t>=TL-.10: T1.ligne(f,[90/300*402*0+16,372,150,30],0); T1.ligne(f,[14,383,232,30] if t<TH1 else [c[0]+6,c[1]+12,172,28],1.,4)
        T1.habille(f)
    else: f=T2.frame('x_maman0' if t<TV2 else 'x_maman1' if t<TT1+.30 else 'x_maman2'); BD_.pose(f); EXB_.pose(f)
    return monte_ecran(f,t-TB)
TA2=None
def appels(t):
    global TA2
    TA2=TA2 or Tel('m_joue',330); f=TA2.frame('x_appels'); f=tf(f,1.+.03*lim(t,TA,TU),540,900,*sec(t,TA+.10,12,.6)); BD_.pose(f); return monte_ecran(f,t-TA)
TIT=haut(("T'AS DIT À",'',150),('','TA DARONNE :',190),y=384,e=1.04); TJR=V('je')-.05
ST=[(0.,TJR,TIT),(TJR,TH,haut(('« JE REVIENS DANS','',130),('','DIX MINUTES. »',180),y=378,e=1.04)),(TH,TW,haut(("C'ÉTAIT IL Y A",'',130),('','QUATRE HEURES,',170),y=370,e=1.06)),(TW,TS,haut(('','WALLAH.',200),y=430)),(TS,TP,haut(("SI T'AVAIS ",'FOOTZONE,',140))),(TP,TR,haut(("T'AURAIS PAS",'',130),('','CE PROBLÈME, FRÈRE.',130),y=370,e=1.06)),
 (TR,TF1,haut(('LE REPAS,','',180),y=410)),(TF1,TD,haut(('IL EST ','FROID.',190),y=420)),(TD,TD1,haut(('TON ','DARON,',180),y=410)),(TD1,TE,haut(('IL ','RONFLE.',190),y=420)),(TE,TC,haut(('ET ELLE, ',"ELLE T'ATTEND",140))),(TC,TA,haut(('EN','',90),('','CLAQUETTES-CHAUSSETTES.',150),y=330,e=1.10)),(TA,TU,haut(('','DOUZE APPELS',118),('EN ABSENCE.','',90),y=342,e=.92) if 0 else haut(('','DOUZE APPELS EN ABSENCE.',124),y=366)),
 (TU,TU2,haut(("T'ES PLUS UN",'',120),('','FOOTBALLEUR,',160),y=366,e=1.06)),(TU2,TB,haut(("T'ES ",'UN FUGITIF.',180),y=420)),(TB,TM,haut(('FOOTZONE, ',"C'EST UNE APPLI GRATUITE.",124),y=366)),(TM,TL,haut(('TU CRÉES ','LE MATCH,',124),y=366)),(TL,TH1,haut(("Y'A ",'LE LIEU,',124),y=366)),(TH1,TV,haut(("Y'A ","L'HEURE,",124),y=366)),(TV,TT1,haut(('ET TU LUI ENVOIES ','LE LIEN.',124),y=366)),
 (TT1,TX,haut(('ELLE EST ','RASSURÉE.',124),y=366) if 0 else haut(('ELLE EST ','RASSURÉE.',160))),(TX,V('elle',3)-.05,haut(('PAR CONTRE, ','MAINTENANT,',140))),(V('elle',3)-.05,TX2,haut(('ELLE SAIT ','OÙ',170))),(TX2,TZ0,haut(('TE TROUVER, ','MISKINE.',160))),(TZ0,V('encore')-.10,haut(('ENVOIE ÇA À ','CELUI QUI',130))),(V('encore')-.10,TZ,haut(('A ENCORE DIT','',120),('','DIX MINUTES.',160),y=366,e=1.06))]
COUV=haut(('« JE REVIENS DANS','',120),('','10 MINUTES »',190),y=360,e=1.10)
def dodo(f,t):
    """les Z du daron qui ronfle"""
    for k in range(3):
        u=(t-TD-.10-k*.40)/1.1
        if 0<u<1: pose_a(ZZ[k],f,min(1.,4*u,4*(1-u)),40*math.sin(u*5+k),-190*u)
    return f
ZZ=[Calque([([('Z',BL)],s_)],y,cx=x) for s_,x,y in((110,690,800),(150,770,760),(200,860,720))]
def image2(t):
    if t<TH: f=pv(tf(an('n_porte',t),1.+.05*ez((t-T10)/.12),540,1050,*sec(t,T10,10,.2)),VN)
    elif t<TS: f=pv(tf(an('n_joue',t-TH),1.02,540,1100,*sec(t,TW,14,.25)),VN); k=ez(lim(t,TH,TW+.05)); q=1-ez((t-TW-.16)/.16); f=horloge(f,18.17+3.95*k,820,850,190,(1.+.10*max(0,1-abs(t-TW)/.12))*q) if q>.12 else f
    elif t<TR: f=pv(tf(an('n_stop',t-TS),1.+.06*ez((t-TP)/.14),540,900),VN)
    elif t<TD: f=pv(tf(im('m_plat'),1.+.08*ez((t-TF1)/.12)+.03*lim(t,TR,TD),540,1300,*sec(t,TF1,16,.25)),VN)
    elif t<TE: f=dodo(pv(an('n_ronfle',t-TD),VN),t)
    elif t<TC: f=pv(an('n_attend',t-TE),VN)
    elif t<TA: f=pv(tf(an('n_pieds',t-TC),1.+.05*ez((t-TC)/.10),540,1500,*sec(t,TC,20,.28)),VN)
    elif t<TU: f=appels(t)
    elif t<TU2-.10: f=pv(an('n_panique',t-TU),VN)
    elif t<TB: f=pv(recherche(t),VN); f=flash(f,t,TU2,.45,.14)
    elif t<TT1: f=appli(t)
    elif t<TX: f=pv(an('n_rassure',t-TT1),VN)
    elif t<TX2: f=pv(an('n_entend',t-TX),VN)
    elif t<TZ0: f=pv(tf(an('n_trouve',t-TX2),1.+.04*ez((t-TX2-.45)/.10),480,980,*sec(t,TX2+.45,26,.32)),VN); f=flash(f,t,TX2,.5,.14)
    elif t<TZ: f=pv(an('n_fin',t-TZ0),VN)
    else: return finit(couverture(an('n_fin',t-TZ0),t,TZ,COUV),t,[])
    return finit(f,t,ST)
def son(sortie):
    B=Bande(FIN); p=B.pose; bo=B.boom; p(toc(.7),T10,-14); p(wh(),TH-.10,-18); [p(tic(),TH+.09*i,-19) for i in range(int((TW-TH)/.09))]; p(bo,TW,-10.5); p(wh(),TS-.08,-20); p(toc(.6),TF,-16); p(wh(),TR-.10,-20); p(tinte(3100,.6),TF1,-15); p(toc(),TF1,-13); p(ronfle(),TD1-.05,-11); p(wh(),TE-.10,-20); p(B.court(bo,1.2),TC,-9.5)
    p(B.notif,TA,-14); [p(bp(rgs.normal(0,1,int(.22*SR)),90,260)*3,TA+.10+.30*i,-18) for i in range(3)]; p(wh(),TU-.08,-20); p(B.snipe,TU2-.10,-10); p(B.court(B.rires,1.0,.4),TU2+.35,-23); p(wh(.26,400,4600),TB,-21); p(B.tap,TL-.16,-14); p(B.succes,TL-.02,-17); p(B.poc,TH1,-15); p(B.tap,TV,-15); p(B.notif,TV2,-15); p(B.succes,TT1+.05,-18); p(wh(),TX-.10,-20); p(bo,TX2,-8.5); p(ouie(B),TX2+.95 if TZ0-TX2>1.2 else TX2+.55,-13); p(wh(),TZ0-.10,-18); p(wh(),TZ-.12,-18); p(bo,TZ,-8.5)
    mixe(sortie,V,B,(('daronne',2.),('dix',2.5),('quatre',2.5),('wallah',3.),('footzone',2.),('froid',2.5),('ronfle',2.5),('claquettes-chaussettes',3.),('douze',2.),('fugitif',3.),('lien',2.),('trouver',3.),('miskine',2.),('point',2.5),('app',3.)),[('musique-afrotrap',16.,0.,TA-.02,0.),('musique-afrotrap',22.,TU2,TX-.02,0.),('musique-afrotrap',16.,TX2+.02,FIN,0.)],FIN,coupes=((TZ-.06,FIN+1,.72),))
sort(image2,FIN,son)
