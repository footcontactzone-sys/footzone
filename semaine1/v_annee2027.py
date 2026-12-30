"""Vidéo 3, jeudi 31/12 : « En 2027 je me remets au foot ». Montage refait le 30/12 (demande de Kilyan) : 1re image sur l'étiquette, un seul silence de 0,7 s avant « Huit matchs », fin sur le canapé."""
from moteur import *
V=Voix('annee2027',[(19.95,.41)]);          # la voix s'arrête à 19,79 et reprend à 20,12 : avec 0,41 s de plus, le silence fait 0,70 s
SA,SB=19.80,20.53; TK=V("y'a")-.07; T=V.total(); T27=V('vingt-sept')-.05; TF=V('foot')-.05; TC=V('cette')-.08; TP=V('piège')-.05; TFZ=V('footzone')-.03; A1=V('il',1)-.08; A2=V('il',2)-.08; A3=V('il',3)-.08; TW=V('wallah')-.02; TS=V('ses')-.08; TE=V("l'étiquette")-.08; TB=V('footzone',1)-.06; TM=V('crées')-.18; TR=V('répéter')-.10; TS2=V('semaine')-.05; TV=V('envoies')-.24; TL=V('lien')-.05; TN=V('minuit',1)-.05; T8=V('huit')-.06; TZE=V('zéro')-.05; TX=V('envoie')-.06; TX2=V('reconnaître')-.10; TZ=V('footzone',2)-.06; FIN=round((T+.62)*24)/24
AN=[tampon(a,1240,c,300,g) for a,c,g in(('2024',(38,99,235),-9.),('2025',(234,120,20),7.),('2026',(214,38,54),-6.))]; T1=T2=None; I=json.load(open(ICI1+'/cap/k_match.json'))
def appli(t):
    global T1,T2
    T1=T1 or Tel('k_promet'); T2=T2 or Tel('k_promet',372)
    if t<TV:
        f=T1.frame('k_nouveau' if t<TR else 'k_repete'); T1.doigt(f,I['repete'],(t-TR+.24)/.32); T1.ligne(f,I['repete'],ez((t-TR)/.10)); T1.habille(f)
    else: f=T2.frame('x_kevin0' if t<TL else 'x_kevin1' if t<TN else 'x_kevin2'); BD_.pose(f); EXB_.pose(f)
    return monte_ecran(f,t-TB)
TIT=haut(("CE SOIR À MINUIT, Y'A",'',124),('','UN GARS IL VA TE DIRE :',140),y=378,e=1.12); TDI=V('en')-.06
ST=[(0.,TDI,TIT),(TDI,TC,haut(('« EN 2027, JE ME','',140),('','REMETS AU FOOT. »',160),y=388,e=1.10)),(TC,TP,haut(('CETTE ANNÉE,','',150),y=400)),(TP,A1,haut(('ON LE ','PIÈGE',150),('AVEC ','FOOTZONE.',140),y=372,e=1.04)),(A1,A2,haut(("IL L'A DIT ",'EN 24.',160))),(A2,A3,haut(("IL L'A DIT ",'EN 25.',160))),(A3,TW,haut(("IL L'A DIT ",'EN 26,',160))),(TW,TS,haut(('','WALLAH.',200),y=430)),(TS,TE,haut(('SES ','CRAMPONS,',160))),(TE,TB,haut(('ILS ONT ENCORE','',110),('',"L'ÉTIQUETTE.",160),y=356,e=1.04)),
 (TB,TM,haut(('FOOTZONE, ',"C'EST UNE APPLI GRATUITE.",124),y=366)),(TM,TR,haut(('TU CRÉES ','LE MATCH,',124),y=366)),(TR,TV,haut(('TU METS ','RÉPÉTER CHAQUE SEMAINE,',124),y=366)),(TV,V('avant')-.05,haut(('ET TU LUI ENVOIES ','LE LIEN',124),y=366)),(V('avant')-.05,T8,haut(('AVANT ','MINUIT.',124),y=366)),(T8,TZE,haut(('','HUIT MATCHS,',180),y=410)),(TZE,TX,haut(('ZÉRO EXCUSE ','ZARMA.',160))),(TX,TX2,haut(('ENVOIE ÇA À ','TON POTE,',140))),(TX2,TZ,haut(('IL VA SE','',110),('','RECONNAÎTRE DIRECT, MISKINE.',130),y=352,e=1.08))]
# DY : le plan de la fin descend un peu, le titre reste sur le mur, au-dessus de la fenêtre
COUV=haut(('« EN 2027, JE ME','',102),('','REMETS AU FOOT »',132),y=334,e=1.05,m=960)
VF=voile(330,600,.78); DY=52; LOGOF=image(G3_+'logo_word.png',296,1300,520); APPF=Calque([([('FOOTZONE.APP',JA)],140)],1432,cx=296,maxi=520,ombre=.85)
ENET=EFLOU=None
def etiq(t):
    """1re image : l'étiquette nette, tout le reste flou, zoom lent (l'étiquette avance un peu plus vite que le fond)"""
    global ENET,EFLOU
    if ENET is None: ENET=cv2.imread(ICI1+'/rendus/k_etiq_net.png',-1).astype(np.float32); ENET[...,:3]*=ENET[...,3:]/255; EFLOU=cv2.imread(ICI1+'/rendus/k_etiq_flou.jpg')
    u=t/TK; m=lambda z:np.float32([[.8*z,0,540-690*.8*z+12],[0,.8*z,1130-1425*.8*z+10]]); g=lambda i,z:cv2.warpAffine(i,m(z),(W,H),flags=cv2.INTER_AREA if z*.8<1 else 1,borderMode=cv2.BORDER_REPLICATE)
    f=g(EFLOU,1.03+.03*u); n=g(ENET,1.03+.085*u); return np.uint8(np.clip(f*(1-n[...,3:]/255)+n[...,:3],0,255)+.5)
FX3=((205,330,165,.00),(575,250,150,.22),(650,520,120,.52),(395,560,105,.78),(120,585,90,1.02),(385,120,95,1.22)); DFE=ZF=None
def seul(t):
    """la fin : Kévin tout seul au bout du canapé, les feux d'artifice éclatent l'un après l'autre derrière lui"""
    global DFE,ZF
    from anime import Seq
    f=an('k_seul',t).astype(np.float32)
    if DFE is None: E0=cv2.imread(ICI1+'/rendus/k_seul0.jpg'); DFE=an('k_seul',0.).astype(np.float32)-cv2.resize(E0,(W,H)); DFE[1040:]=0
    if ZF is None:          # chaque point de la fenêtre appartient à un seul feu d'artifice (le plus proche)
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); k=67.97*7.2/810; ZF=[np.hypot(xx-(540+(u-405)*k),yy-(960-(16.6-v/900*8-9.5)*67.97))/(ra*k) for u,v,ra,t0 in FX3]; n=np.argmin(ZF,0); ZF=[(d,n==i) for i,d in enumerate(ZF)]
    M=np.zeros((H,W),np.float32)
    for (d,n),(u,v,ra,t0) in zip(ZF,FX3):
        q=(t-t0)/.42
        if q>0: M+=n*np.clip((1.32*(1-(1-min(1.,q))**3)-d)*14+.5,0,1)
    return np.uint8(np.clip(f-DFE*(1-M[...,None]),0,255)+.5)
def fin(t):
    u=t-TZ; f=seul(u); f=pv(tf(f,1.+.05*(1-min(1,u/.16))**2,540,900,*(lambda s_:(s_[0],s_[1]+DY))(sec(t,TZ,16,.24))),VF); f=blanc(f,.5*(1-u/.10)) if u<.10 else f; pop(COUV,f,u+.02,1.25); pop(LOGOF,f,u-.10,1.18); pop(APPF,f,u-.45,1.20); return f
def cases(f,t):
    """huit matchs : huit cases qui se cochent"""
    for i in range(8):
        u=t-T8-.09*i
        if u<0: break
        x,y=190+(i%4)*234,1290+(i//4)*230; k=1.+.25*(1-min(1,u/.10)); r=int(92*k); cv2.circle(f,(x,y),r+7,(38,18,10),-1,cv2.LINE_AA); cv2.circle(f,(x,y),r,(94,197,34),-1,cv2.LINE_AA); q=[(x-int(44*k),y+int(4*k)),(x-int(12*k),y+int(38*k)),(x+int(48*k),y-int(34*k))]; cv2.polylines(f,[np.int32(q)],False,(255,255,255),int(20*k),cv2.LINE_AA)
    return f
PR=(('vingt-quatre',1.,540),('vingt-cinq',1.12,600),('vingt-six',1.26,560))
def image2(t):
    if t<TK: f=pv(etiq(t),VN)
    elif t<TC: f=pv(tf(an('k_dit',float(np.interp(t,[0,1.2,T27-.02,T27+2.4],[0,1.2,3.08,5.50]))),1.+.05*ez((t-T27)/.12),540,1000,*sec(t,T27,12,.22)),VN)
    elif t<A1: f=pv(an('k_piege',t-TC),VN)
    elif t<TS:
        i=0 if t<A2 else 1 if t<A3 else 2; b=V(PR[i][0])-.04; u=t-b          # la même promesse, trois ans de suite : le même poing levé
        f=an('k_dit',3.42+max(-.55,min(.45,u))); f=pv(tf(f,PR[i][1]*(1+(.05*ez((t-TW)/.12) if t>=TW else 0)),PR[i][2],820,*sec(t,b,18,.22)),VN); g=(1.,.86,.72)[i]; f=np.uint8(f*g+np.uint8((0,8,16))*i) if i else f
        if t>=b: AN[i].pose(f,1.,1.+.5*(1-min(1,(t-b)/.09))**2)
    elif t<TB: f=pv(tf(im('k_crampons'),1.+.03*lim(t,TS,TB),560,1300) if t<TE else tf(cadre('k_crampons',755,1600,1.12+.55*ez((t-TE)/.18)+.05*lim(t,TE,TB)),1.,540,960,*sec(t,TE+.05,14,.25)),VN)
    elif t<T8: f=appli(t)
    elif t<TX: f=pv(tf(np.uint8(an('k_grille',t-T8)*.80),1.02,540,900,*sec(t,TZE,18,.25)),VN); f=cases(f,t)
    elif t<TZ: f=pv(tf(an('k_chips',t-TX),1.+.10*ez((t-TX2)/.14),545,900,*sec(t,TX2,12,.2)),VN)
    else: return finit(fin(t),t,[])
    return finit(f,t,ST)
def son(sortie):
    B=Bande(FIN); p=B.pose; bo=B.boom; p(tinte(2700,.5),.02,-15); p(feu(),.0,-19); p(feu(),.9,-22); p(wh(),TK-.10,-18); p(toc(),T27,-13); p(wh(),TC-.10,-19); p(B.snipe,TP-.08,-12); p(wh(),A1-.10,-20)
    for i,k in enumerate(('vingt-quatre','vingt-cinq','vingt-six')): p(marteau(),V(k)-.05,-11+i)
    p(bo,TW,-10.); p(wh(),TS-.10,-20); p(tinte(2700,.5),TE,-15); p(B.court(bo,1.),TE,-12); p(wh(.26,400,4600),TB,-21); p(B.tap,TR-.06,-14); p(B.succes,TR+.04,-18); p(B.tap,TV,-15); p(B.notif,TL,-14); p(B.notif,TN-.03,-16)
    p(bo,T8-.015,-7.5)          # le boom, juste après le silence
    for i in range(8): r=1+.06*i; q=np.arange(0,len(B.poc)-1,r); p(np.interp(q,np.arange(len(B.poc)),B.poc),T8+.09*i,-14)
    p(toc(),TZE+.03,-13); p(wh(),TX-.10,-18); p(ouie(B),TX2+.75,-14); p(wh(),TZ-.12,-18); p(bo,TZ,-9.5); [p(feu(),TZ+q,g) for q,g in((.02,-15),(.24,-18),(.54,-20),(.80,-21),(1.04,-22))]
    mixe(sortie,V,B,(('minuit',2.),('vingt-sept',2.5),('foot',2.5),('piège',3.),('footzone',2.),('vingt-quatre',2.),('vingt-cinq',2.5),('vingt-six',3.),('wallah',3.),("l'étiquette",3.),('répéter',2.),('huit',2.5),('zéro',3.),('reconnaître',2.),('point',2.5),('app',3.)),[('musique-rap-melo',16.,0.,SB,0.),('musique-rap-melo',22.,SB,FIN,0.)],FIN,coupes=((TZ-.06,FIN+1,.72),),silence=(SA,SB))
sort(image2,FIN,son)
