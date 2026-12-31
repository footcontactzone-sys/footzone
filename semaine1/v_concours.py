"""Vidéo 6, dimanche 3/01 : concours, il finit demain."""
from moteur import *
V=Voix('concours'); T=V.total(); T0=V('zéro')-.05; TA=V('et')-.08; TW=V('wallah')-.02; TC=V('le')-.08; TD=V('demain')-.05; TJ=V("jusqu'à")-.08; TCL=V('club')-.15; T10=V('dix')-.06; T1=V('maillot',1)-.10; T20=V('vingt')-.06; T2=V('maillots',1)-.25; TP=V('pour',1)-.08; TM=V('match')-.10; TV=V('validez')-.18; TR=V('donc')-.08; TCO=V('cousin')-.04; TVO=V('voisin')-.04; TSN=V('gars')-.10; TDA=V('daron')-.12; TG=V("c'est")-.08; TAC=V("y'a")-.05; TL=V('cliques')-.18; TDX=V('dedans')-.05; TZ=V('footzone',1)-.06; FIN=round((T+.62)*24)/24
Z1=None; I={}
P0=Calque([([('0 €',JA)],330)],1290,cx=780,ombre=.95); LEG=Calque([([('Gratuit, sans achat. Règlement dans l\'appli.',BL)],40)],1846,ombre=.9,maxi=960)
def appli(t):
    global Z1
    Z1=Z1 or Tel('c_groupe',30); f=Z1.frame('c_concours'); Z1.ligne(f,[16,170,370,115] if t<T10 else [16,300,370,58] if t<TP else [16,355,370,30],1.,2) if 0 else None; Z1.habille(f); return f
def jersey(n,t0,t):
    """un ou deux maillots qui tombent dans l'image"""
    f=im('c_maillot'); return f
def noms(f,t):
    for x,y,s,a in((760,700,'COUSIN',TCO),(985,640,'VOISIN',TVO),(545,600,'GARS DU SNACK',TSN),(170,640,'DARON',TDA)):
        if t>=a: pop(NO[s],f,t-a,1.3)
    return f
NO={s:Calque([([(s,JA)],58)],y,cx=x,ombre=1.,maxi=320) for s,x,y in(('COUSIN',768,806),('VOISIN',905,692),('GARS DU SNACK',535,692),('DARON',165,728))}
PAL=lambda a,b,y:Calque([([(a,BL)],96),([(b,JA)],150)],y,ecart=1.05,ombre=.95); PA1=PAL('10 PARTICIPANTS','1 MAILLOT',1190); PA2=PAL('20 PARTICIPANTS','2 MAILLOTS',1560)
TIT=haut(('IL TE RESTE','',150),('','UN JOUR',220),y=380,e=1.04); TPG=V('pour')-.06
ST=[(0.,TPG,TIT),(TPG,TA,haut(('POUR GAGNER','',120),('UN MAILLOT ','À ZÉRO EURO,',130),y=364,e=1.10)),(TA,TW,haut(("ET TOI T'ES ",'ALLONGÉ,',150))),(TW,TC,haut(('','WALLAH.',200),y=430)),(TC,TD,haut(('LE CONCOURS ','FOOTZONE,',130))),(TD,TJ,haut(('IL FINIT ','DEMAIN À MINUIT.',140))),(TJ,TCL,haut(("JUSQU'À ",'DEUX MAILLOTS',140))),(TCL,T10,haut(('DU CLUB ','DE TON CHOIX.',140))),(T10,T20,haut(('DIX PARTICIPANTS, ','UN MAILLOT.',120))),(T20,TP,haut(('VINGT, ','DEUX MAILLOTS.',150))),(TP,TM,haut(('POUR PARTICIPER,','',110),('TU JOUES ','UN MATCH AU CITY,',130),y=350,e=1.08)),(TM,TV,haut(('POUR PARTICIPER,','',110),('TU JOUES ','UN MATCH AU CITY,',130),y=350,e=1.08)),(TV,TR,haut(('ET VOUS VALIDEZ ',"LE SCORE SUR L'APPLI.",124),y=366)),
 (TR,TCO,haut(('DONC ','TU RAMÈNES',140),y=380)),(TCO,TVO-.1,haut(('TON ','COUSIN,',150),y=390)),(TVO-.1,TSN,haut(('TON ','VOISIN,',150),y=390)),(TSN,TDA-.3,haut(('LE GARS ','DU SNACK,',150),y=390)),(TDA-.3,TG,haut(('MÊME TON DARON ','ZARMA.',130),y=380)),(TG,TAC,haut(("C'EST ",'GRATUIT,',170),y=410)),(TAC,TL,haut(("Y'A RIEN ",'À ACHETER.',150))),(TL,TDX-.25,haut(('TU CLIQUES ','SUR LE LIEN',140))),(TDX-.25,TZ,haut(("ET T'ES DEDANS",'',120),('','EN DIX SECONDES.',150),y=356,e=1.06))]
COUV=haut(("PLUS QU'",'UN JOUR',124),y=262); VFIN=voile(230,430,.38); MEN=[Calque([([(v,BL)],36)],y,cx=627,ombre=1.) for v,y in(('Gratuit, sans achat.',1428),("Règlement dans l'appli.",1478))]; _M=[]          # fin du 31/12 : le maillot accroché au grillage (c_cintre)
def mention(f,u):
    """« Gratuit, sans achat » dans le vide entre le petit frère et Nassim, au-dessus de la légende TikTok, sur un voile doux qui passe derrière les persos"""
    if not _M:
        y,x=np.mgrid[0:H,0:W].astype(np.float32); z=np.load(ICI1+'/masques/c_cintre.npz'); _M.extend([.62*np.exp(-(np.abs((x-630)/185)**4+np.abs((y-1448)/78)**4)),z['t'],z['m']])
    a,T_,m=_M; q=np.float32(np.unpackbits(m[int(np.abs(T_-u).argmin())])[:810*1440].reshape(1440,810)); a=(a*(1-cv2.GaussianBlur(cv2.resize(q,(W,H)),(0,0),1.5)))[...,None]; f=np.uint8(f*(1-a)+np.float32([48,34,14])*a); [c.pose(f) for c in MEN]; return f
ZS=None
def score(t):
    global ZS
    ZS=ZS or Tel('c_groupe',-330); f=ZS.frame('a_conf%d'%(0 if t<TV+.45 else 1 if t<TV+.75 else 2)); ZS.habille(f); return monte_ecran(f,t-TV)
def image2(t):
    if t<TA: f=pv(tf(im('c_maillot'),1.+.05*lim(t,0,TA)+.05*ez((t-T0)/.10),540,1050,*sec(t,T0,18,.25)),VN)
    elif t<TC: f=pv(tf(an('c_allonge2',t-TA),1.+.05*ez((t-TW)/.12),540,1150,*sec(t,TW,18,.28)),VN)
    elif t<TJ: f=pv(tf(im('c_maillot'),1.05,540,1050),VN); f=horloge(f,18+6*ez(lim(t,TC,TD+.55)),540,1060,300)
    elif t<T10: f=pv(cadre('c_maillot',540,1000,1.04+.05*lim(t,TJ,T10)),VN)
    elif t<TP: f=pv(cv2.GaussianBlur(tf(im('c_maillot'),1.10,540,1000),(0,0),11),voile(300,1900,.55)); pop(PA1,f,t-T10,1.3); pop(PA2,f,t-T20,1.3)
    elif t<TV: f=pv(tf(an('c_match',t-TP),1.06,540,1300),VN)
    elif t<TR: f=score(t)
    elif t<TG: f=noms(pv(an('c_ramene',t-TR),VN),t)
    elif t<TL: f=pv(cadre('c_maillot',540,1080,1.05+.10*ez((t-TAC)/.12)),VN)
    elif t<TZ: f=pv(tf(an('c_clique',t-TL),1.03,540,1100),VN)
    else: return fin_scene('c_cintre',t,TZ,COUV,VFIN,mention)
    finit(f,t,ST); LEG.pose(f); return f
def son(sortie):
    B=Bande(FIN); p=B.pose; bo=B.boom; p(tinte(2600,.6),T0,-14); p(toc(),T0,-12); p(wh(),TA-.10,-19); p(bo,TW,-10.5); p(wh(),TC-.10,-20); [p(tic(),TC+.11*i,-17) for i in range(int((TD+.55-TC)/.11))]; p(toc(1.),TD+.55,-12); p(wh(),TJ-.08,-19); p(toc(),T10,-13); p(B.succes,T1,-16); p(toc(),T20,-12); p(B.succes,T2+.1,-15); p(wh(),TP-.08,-19); p(wh(.26,400,4600),TV,-21); p(B.poc,TV+.45,-15); p(B.succes,TV+.75,-15); p(wh(),TR-.08,-19)
    for i,x in enumerate((TCO,TVO,TSN,TDA)): r=1+.08*i; q=np.arange(0,len(B.poc)-1,r); p(np.interp(q,np.arange(len(B.poc)),B.poc),x,-12)
    p(B.court(bo,1.),TDA+.30,-11); p(wh(),TG-.08,-19); p(tinte(2900,.5),TG+.1,-17); p(B.snipe,TAC-.06,-13); p(B.tap,TL+.18,-14); p(B.succes,TDX,-16); p(wh(),TZ-.12,-18); p(bo,TZ,-8.5)
    mixe(sortie,V,B,(('jour',2.),('zéro',3.),('allongé',3.),('wallah',3.),('footzone',2.),('demain',2.5),('deux',2.),('choix',2.),('match',2.),('cousin',2.),('voisin',2.),('snack',2.5),('daron',3.),('gratuit',2.5),('rien',2.5),('point',2.5),('app',3.)),[('musique-synth-rap-melo',16.,0.,TA-.02,0.),('musique-synth-rap-melo',22.,TC,FIN,0.)],FIN,coupes=((TZ-.06,FIN+1,.72),))
sort(image2,FIN,son)
