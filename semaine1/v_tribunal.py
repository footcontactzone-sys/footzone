"""Vidéo 5, samedi 2/01 : « Le tribunal du city » (la Ligue 1 reprend à 17 h)."""
from moteur import *
V=Voix('tribunal'); T=V.total(); TM=V('mais')-.06; TD=V('scandale')-.06; TC=V('dans')-.30; TW=V('wallah')-.02; TS=V('sans')-.08; TT=V('tribunal')-.05; TY=V("y'a")-.08; TY2=V("d'arbitre")-.05; TE=V('enzo')-.08; TE2=V('seul')-.10; TPE=V('demande')-.18; TPE2=V('penalty')-.03; TVI=V('la',1)-.05; TAV=V('avocat')-.10; TSC=V('le',1)-.08; T54=V('cinq-quatre')-.05; T72=V('sept-deux')-.05
TB=V('footzone',1)-.06; TA=V('après')-.05; TME=V('score',1)-.05; TCO=V('autres',1)-.15; TCF=V('confirment')-.05; TAF=V('affaire')-.08; TAC=V('classée')-.05; TX=V('envoie')-.06; TF=V("y'avait")-.10; TF2=V('faute')-.03; TZ=V('footzone',2)-.06; FIN=round((T+.62)*24)/24
T1=None; I=json.load(open(ICI1+'/cap/a_score.json'))
def appli(t):
    global T1
    T1=T1 or Tel('a_dispute',-160 if t<TCO else -330)
    if t<TCO and T1.yt!=60: T1=Tel('a_dispute',60)
    if t>=TCO and T1.yt!=-330: T1=Tel('a_dispute',-330)
    if t<TCO: f=T1.frame('a_res0' if t<TME else 'a_res1' if t<TME+.16 else 'a_res2'); T1.ligne(f,I['score'],ez((t-TME)/.10))
    else: k=0 if t<TCF else 1 if t<TCF+.22 else 2; f=T1.frame('a_conf%d'%k); c=I['card']; T1.ligne(f,[c[0]+8,c[1]+103,300,22],1.,4)
    BD_.pose(f); (EXB_ if t<TCO else EX_).pose(f); return monte_ecran(f,t-TB)
SC1=Calque([([('5 – 4',BL)],210)],1330,cx=265,ombre=.95,maxi=440); SC2=Calque([([('7 – 2',JA)],210)],1330,cx=815,ombre=.95,maxi=440); CL=tampon('AFFAIRE CLASSÉE',1230,(22,163,74),190,-7.); TR_=tampon('TRIBUNAL',1240,(214,38,54),250,-8.)
def video(f,t):
    """la vidéo : l'écran de contrôle"""
    q=f.copy(); g=np.float32(q)*.86; g[::4]*=.72; f=np.uint8(g); cv2.rectangle(f,(70,640),(1010,1620),(255,255,255),10,cv2.LINE_AA)
    if int(t*5)%2==0: cv2.circle(f,(140,712),24,(54,38,230),-1,cv2.LINE_AA)
    REV.pose(f); return f
REV=Calque([([('RALENTI',BL)],62)],736,cx=290,ombre=.6)
TIT=haut(('LA LIGUE 1','',170),('ELLE REPREND ',"AUJOURD'HUI,",150),y=392,e=1.06); TIL=V('il')-.06
ST=[(0.,TM,TIT),(TM,TIL,haut(('MAIS LE VRAI SCANDALE','',116),('',"D'ARBITRAGE,",170),y=356,e=1.06)),(TIL,TW,haut(('IL EST DANS ','TON CITY,',150))),(TW,TS,haut(('','WALLAH.',200),y=430)),(TS,V('chaque')-.05,haut(('SANS ','FOOTZONE,',160))),(V('chaque')-.05,TY,haut(('CHAQUE MATCH, ÇA FINIT','',104),('','AU TRIBUNAL.',170),y=350,e=1.06)),(TY,TE,haut(("Y'A PAS ","D'ARBITRE.",160))),(TE,TPE,haut(('ENZO, IL TOMBE ','TOUT SEUL,',130))),(TPE,TVI,haut(('IL DEMANDE ','UN PENALTY,',140))),(TVI,TAV-.12,haut(('','LA VIDÉO,',180),y=410)),(TAV-.12,TSC,haut(('ET ','UN AVOCAT.',180),y=410)),(TSC,T54,haut(('LE ','SCORE ?',190),y=420)),(T54,T72,haut(('CINQ-QUATRE ','POUR LES UNS.',130))),(T72,TB,haut(('SEPT-DEUX ','POUR LES AUTRES.',130))),
 (TB,TA,haut(('FOOTZONE, ',"C'EST UNE APPLI GRATUITE.",124),y=366)),(TA,TME,haut(('APRÈS LE MATCH, ','TU METS LE SCORE,',124),y=366) if 0 else haut(('APRÈS LE MATCH, ','TU METS',124),y=366)),(TME,TCO,haut(('','LE SCORE,',130),y=368)),(TCO,TCF,haut(('ET LES ','AUTRES JOUEURS,',124),y=366)),(TCF,TAF,haut(('ILS ','CONFIRMENT.',130),y=368)),(TAF,TX,haut(('AFFAIRE ','CLASSÉE.',170),y=410)),(TX,TF,haut(('ENVOIE ÇA À CELUI','',112),('QUI DIT ','TOUJOURS,',150),y=356,e=1.06)),(TF,TZ,haut(("Y'AVAIT ",'FAUTE.',190),y=420))]
COUV=haut(("« Y'AVAIT",'',150),('','FAUTE ! »',210),y=370,e=1.06)
def image2(t):
    if t<TM: f=pv(tf(im('a_card'),1.+.05*lim(t,0,TM),540,1050),VN)
    elif t<TC: f=pv(cadre('a_card',560,860,1.35+.10*ez((t-TD)/.12)),VN); f=flash(f,t,TD,.4,.12)
    elif t<TW: f=pv(tf(im('a_dispute'),1.+.05*lim(t,TC,TW),540,1100),VN)
    elif t<TS: f=pv(cadre('a_dispute',560,860,1.30+.03*lim(t,TW,TS)),VN); dx,dy=sec(t,TW,20,.28); f=tf(f,1.03,540,960,dx,dy)
    elif t<TY: f=pv(tf(im('a_dispute'),1.+.05*lim(t,TS,TY),540,1100,*sec(t,TT,22,.28)),VN); (TR_.pose(f,1.,1.+.5*(1-min(1,(t-TT)/.09))**2) if t>=TT else None)
    elif t<TE: f=pv(tf(im('a_card' if t<TY2 else 'a_vide'),1.03,540,1050),VN) if os.path.exists(ICI1+'/rendus/a_vide.jpg') else pv(cadre('a_dispute',560,1000,1.15),VN); f=flash(f,t,TY2,.7,.18)
    elif t<TPE: f=pv(tf(im('a_enzo'),1.+.05*lim(t,TE,TPE)+.06*ez((t-TE2)/.12),540,1200,*sec(t,TE2,16,.25)),VN)
    elif t<TVI: f=pv(cadre('a_enzo',430,930,1.6+.10*ez((t-TPE2)/.10)),VN)
    elif t<TAV-.12: f=pv(video(cadre('a_enzo',540,1200,1.12),t),VN)
    elif t<TSC: f=pv(cadre('a_enzo',430,900,2.1+.08*lim(t,TAV,TSC)),VN)
    elif t<TB:
        f=pv(tf(im('a_dispute'),1.02+.03*lim(t,TSC,TB),540,1100,*(sec(t,T54,14,.2) if t<T72 else sec(t,T72,18,.25))),VN)
        if t>=T54: pop(SC1,f,t-T54,1.4)
        if t>=T72: pop(SC2,f,t-T72,1.4)
    elif t<TAF: f=appli(t)
    elif t<TX: f=pv(tf(im('a_paix' if os.path.exists(ICI1+'/rendus/a_paix.jpg') else 'a_dispute'),1.+.04*lim(t,TAF,TX),540,1100,*sec(t,TAC,20,.28)),VN); (CL.pose(f,1.,1.+.5*(1-min(1,(t-TAC)/.09))**2) if t>=TAC else None)
    elif t<TF: f=pv(tf(im('a_fin'),1.+.05*lim(t,TX,TF),540,1100),VN)
    elif t<TZ: f=pv(cadre('a_fin',330,1180,1.7+.12*ez((t-TF2)/.10)),VN)
    else: return finit(couverture(im('a_fin'),t,TZ,COUV),t,[])
    return finit(f,t,ST)
def son(sortie):
    B=Bande(FIN); p=B.pose; bo=B.boom; p(sifflet(),.0,-18); p(toc(),TD,-13); p(wh(),TC-.08,-20); p(bo,TW,-10.5); p(wh(),TS-.08,-20); p(marteau(),TT,-9.); p(marteau(),TT+.20,-12); p(B.snipe,TY2-.10,-12); p(wh(),TE-.08,-19); p(toc(1.),TE2,-11); p(sifflet(.35),TPE2,-20); p(tinte(1500,.4),TVI,-18); p(B.court(bo,1.1),TAV,-9.5); p(wh(),TSC-.08,-20); p(toc(),T54,-12); p(toc(),T72,-11); p(B.court(B.buzz,.45,.2),T72+.45,-20)
    p(wh(.26,400,4600),TB,-21); p(B.tap,TME-.02,-14); p(B.tap,TME+.14,-15); p(B.poc,TCF,-14); p(B.succes,TCF+.22,-15); p(marteau(),TAC,-8.); p(wh(),TX-.10,-18); p(ouie(B),TF2+.32,-15); p(wh(),TZ-.12,-18); p(bo,TZ,-8.5)
    mixe(sortie,V,B,(('scandale',3.),('city',2.),('wallah',3.),('footzone',2.),('tribunal',3.),('seul',2.5),('penalty',2.5),('vidéo',2.),('avocat',3.),('cinq-quatre',2.),('sept-deux',2.5),('confirment',2.),('classée',3.),('faute',3.),('point',2.5),('app',3.)),[('musique-synth-drill',16.,0.,TT-.02,0.),('musique-synth-drill',22.,TY,TAV-.02,0.),('musique-synth-drill',16.,TSC,FIN,0.)],FIN,coupes=((TZ-.06,FIN+1,.72),))
sort(image2,FIN,son)
