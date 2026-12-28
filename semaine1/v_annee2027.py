"""Vidéo 3, jeudi 31/12 : « En 2027 je me remets au foot »."""
from moteur import *
V=Voix('annee2027'); T=V.total(); T27=V('vingt-sept')-.05; TF=V('foot')-.05; TC=V('cette')-.08; TP=V('piège')-.05; TFZ=V('footzone')-.03; A1=V('il',1)-.08; A2=V('il',2)-.08; A3=V('il',3)-.08; TW=V('wallah')-.02; TS=V('ses')-.08; TE=V("l'étiquette")-.08; TB=V('footzone',1)-.06; TM=V('crées')-.18; TR=V('répéter')-.10; TS2=V('semaine')-.05; TV=V('envoies')-.24; TL=V('lien')-.05; TN=V('minuit',1)-.05; T8=V('huit')-.06; TZE=V('zéro')-.05; TX=V('envoie')-.06; TX2=V('reconnaître')-.10; TZ=V('footzone',2)-.06; FIN=round((T+.62)*24)/24
AN=[tampon(a,1240,c,300,g) for a,c,g in(('2024',(38,99,235),-9.),('2025',(234,120,20),7.),('2026',(214,38,54),-6.))]; T1=T2=None; I=json.load(open(ICI1+'/cap/k_match.json'))
def appli(t):
    global T1,T2
    T1=T1 or Tel('k_promet'); T2=T2 or Tel('k_promet',372)
    if t<TV:
        f=T1.frame('k_nouveau' if t<TR else 'k_repete'); T1.doigt(f,I['repete'],(t-TR+.24)/.32); T1.ligne(f,I['repete'],ez((t-TR)/.10)); T1.habille(f)
    else: f=T2.frame('x_kevin0' if t<TL else 'x_kevin1' if t<TN+.35 else 'x_kevin2'); BD_.pose(f); EXB_.pose(f)
    return monte_ecran(f,t-TB)
TIT=haut(("CE SOIR À MINUIT, Y'A",'',124),('','UN GARS IL VA TE DIRE :',140),y=378,e=1.12); TDI=V('en')-.06
ST=[(0.,TDI,TIT),(TDI,TC,haut(('« EN 2027, JE ME','',140),('','REMETS AU FOOT. »',160),y=388,e=1.10)),(TC,TP,haut(('CETTE ANNÉE,','',150),y=400)),(TP,A1,haut(('ON LE ','PIÈGE',150),('AVEC ','FOOTZONE.',140),y=372,e=1.04)),(A1,A2,haut(("IL L'A DIT ",'EN 24.',160))),(A2,A3,haut(("IL L'A DIT ",'EN 25.',160))),(A3,TW,haut(("IL L'A DIT ",'EN 26,',160))),(TW,TS,haut(('','WALLAH.',200),y=430)),(TS,TE,haut(('SES ','CRAMPONS,',160))),(TE,TB,haut(('ILS ONT ENCORE','',110),('',"L'ÉTIQUETTE.",160),y=356,e=1.04)),
 (TB,TM,haut(('FOOTZONE, ',"C'EST UNE APPLI GRATUITE.",124),y=366)),(TM,TR,haut(('TU CRÉES ','LE MATCH,',124),y=366)),(TR,TV,haut(('TU METS ','RÉPÉTER CHAQUE SEMAINE,',124),y=366)),(TV,V('avant')-.05,haut(('ET TU LUI ENVOIES ','LE LIEN',124),y=366)),(V('avant')-.05,T8,haut(('AVANT ','MINUIT.',124),y=366)),(T8,TZE,haut(('','HUIT MATCHS,',180),y=410)),(TZE,TX,haut(('ZÉRO EXCUSE ','ZARMA.',160))),(TX,TX2,haut(('ENVOIE ÇA À ','TON POTE,',140))),(TX2,TZ,haut(('IL VA SE','',110),('','RECONNAÎTRE DIRECT, MISKINE.',130),y=352,e=1.08))]
COUV=haut(('« EN 2027, JE ME','',130),('','REMETS AU FOOT »',160),y=362,e=1.10)
def cases(f,t):
    """huit matchs : huit cases qui se cochent"""
    for i in range(8):
        u=t-T8-.09*i
        if u<0: break
        x,y=190+(i%4)*234,1290+(i//4)*230; k=1.+.25*(1-min(1,u/.10)); r=int(92*k); cv2.circle(f,(x,y),r+7,(38,18,10),-1,cv2.LINE_AA); cv2.circle(f,(x,y),r,(94,197,34),-1,cv2.LINE_AA); q=[(x-int(44*k),y+int(4*k)),(x-int(12*k),y+int(38*k)),(x+int(48*k),y-int(34*k))]; cv2.polylines(f,[np.int32(q)],False,(255,255,255),int(20*k),cv2.LINE_AA)
    return f
def image2(t):
    if t<TC: f=pv(tf(im('k_promet'),1.+.05*lim(t,0,TC)+.05*ez((t-T27)/.12),540,1000,*sec(t,T27,12,.22)),VN)
    elif t<TP: f=pv(cadre('k_promet',560,800,1.7+.05*lim(t,TC,TP)),VN)
    elif t<A1: f=pv(cadre('k_choc',560,860,1.12+.06*lim(t,TP,A1)),VN)
    elif t<TS:
        i=0 if t<A2 else 1 if t<A3 else 2; a=(A1,A2,A3)[i]; b=(V('vingt-quatre'),V('vingt-cinq'),V('vingt-six'))[i]-.04; f=im('k_promet') if i!=1 else cv2.flip(im('k_promet'),1) if 0 else im('k_promet'); f=pv(tf(f,1.+.03*i+.03*lim(t,a,a+1.4)+(.08*ez((t-TW)/.12) if t>=TW else 0),540,1000,*sec(t,b,18,.22)),VN); g=(1.,.86,.72)[i]; f=np.uint8(f*g+np.uint8((0,8,16))*i) if i else f
        for j in range(i): AN[j].pose(f,.35) if 0 else None
        if t>=b: AN[i].pose(f,1.,1.+.5*(1-min(1,(t-b)/.09))**2)
    elif t<TB: f=pv(tf(im('k_crampons'),1.+.10*ez((t-TE)/.14)+.03*lim(t,TS,TB),560,1380,*sec(t,TE,14,.25)),VN)
    elif t<T8: f=appli(t)
    elif t<TX: f=pv(tf(np.uint8(im('k_choc')*.78),1.02+.04*lim(t,T8,TX),540,900,*sec(t,TZE,18,.25)),VN); f=cases(f,t)
    elif t<TX2: f=pv(tf(im('k_canape'),1.+.05*lim(t,TX,TX2),540,1050),VN)
    elif t<TZ: f=pv(cadre('k_canape',545,1010,1.9+.10*lim(t,TX2,TZ)),VN)
    else: return finit(couverture(im('k_fin'),t,TZ,COUV),t,[])
    return finit(f,t,ST)
def son(sortie):
    B=Bande(FIN); p=B.pose; bo=B.boom; p(feu(),.0,-17); p(feu(),.9,-22); p(toc(),T27,-13); p(wh(),TC-.10,-19); p(B.snipe,TP-.08,-12); p(wh(),A1-.10,-20)
    for i,k in enumerate(('vingt-quatre','vingt-cinq','vingt-six')): p(marteau(),V(k)-.05,-11+i)
    p(bo,TW,-10.); p(wh(),TS-.10,-20); p(tinte(2700,.5),TE,-15); p(B.court(bo,1.),TE,-12); p(wh(.26,400,4600),TB,-21); p(B.tap,TR-.06,-14); p(B.succes,TR+.04,-18); p(B.tap,TV,-15); p(B.notif,TL,-14); p(B.notif,TN+.35,-17)
    for i in range(8): r=1+.06*i; q=np.arange(0,len(B.poc)-1,r); p(np.interp(q,np.arange(len(B.poc)),B.poc),T8+.09*i,-14)
    p(B.court(bo,1.),TZE+.05,-10); p(wh(),TX-.10,-18); p(ouie(B),TX2+.75,-14); p(wh(),TZ-.12,-18); p(bo,TZ,-8.5); p(feu(),TZ+.35,-17)
    mixe(sortie,V,B,(('minuit',2.),('vingt-sept',2.5),('foot',2.5),('piège',3.),('footzone',2.),('vingt-quatre',2.),('vingt-cinq',2.5),('vingt-six',3.),('wallah',3.),("l'étiquette",3.),('répéter',2.),('huit',2.5),('zéro',3.),('reconnaître',2.),('point',2.5),('app',3.)),[('musique-rap-melo',16.,0.,TS-.02,0.),('musique-rap-melo',22.,TE+.02,FIN,0.)],FIN,coupes=((TZ-.06,FIN+1,.72),))
sort(image2,FIN,son)
