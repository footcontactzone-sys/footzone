"""Vidéo 4, vendredi 1/01 : « Le daron »."""
from moteur import *
V=Voix('daron'); T=V.total(); TE=V('époque')-.10; TPR=V('pro')-.03; TA=V('alors')-.08; TFZ=V('footzone')-.03; T4=V('tenu')-.22; TW=V('wallah')-.02; TS=V('sorti')-.22; T98=V('quatre-vingt-dix-huit')-.05; TEC=V('trente')-.50; TSP=V('premier')-.08; TSP2=V('sprint')-.04; TG=V('le',1)-.08; TG2=V('genou')-.04; TPF=V('petit')-.20; TPP=V('petit',1)-.10; TPA=V('pardon')-.55; TM=V('mais')-.08; TV=V('venu')-.35; TB=V('footzone',1)-.06; TC=V('crées')-.18; TN=V('choisis')-.20; TD=V('débutant')-.06; TH=V('honte')-.45; TX=V('envoie')-.06; TNO=V('non')-.06; TP=V("l'envoie")-.10; TZ=V('footzone',2)-.06; FIN=round((T+.62)*24)/24
T1=None; I=json.load(open(ICI1+'/cap/d_match.json'))
def appli(t):
    global T1
    T1=T1 or Tel('d_vante'); f=T1.frame('d_nouveau' if t<TD-.02 else 'd_niveau'); T1.doigt(f,I['niveau'],(t-TD+.28)/.32); T1.ligne(f,I['niveau'],ez((t-TN)/.12)); T1.habille(f); return monte_ecran(f,t-TB)
def chrono(f,t):
    """les quatre minutes, sur une vraie horloge"""
    return horloge(f,17.+4/60*ez(lim(t,T4,TW))+.0,820,850,190,1.+.10*max(0,1-abs(t-TW)/.12))
def trait(f,t):
    """la balle file entre les jambes : deux traits de vitesse"""
    u=lim(t,TPP,TPP+.25)
    for x,y,l in((470,1580,150),(500,1625,110)): cv2.line(f,(int(x-l*u),int(y+l*.55*u)),(x,y),(255,255,255),9,cv2.LINE_AA) if u>0 else None
    return f
TIT=haut(('TON DARON','',170),('','IL A DIT :',190),y=390,e=1.06); TMO=V('à')-.06; TJF=V("j'ai")-.06
ST=[(0.,TMO,TIT),(TMO,TJF,haut(('« À MON ','ÉPOQUE,',160))),(TJF,TA,haut(("J'AI FAILLI",'',150),('','SIGNER PRO. »',190),y=384,e=1.08)),(TA,T4,haut(("ALORS TU L'AS MIS",'',110),('SUR ','FOOTZONE.',160),y=356,e=1.04)),(T4,TW,haut(('IL A TENU','',110),('','QUATRE MINUTES,',170),y=356,e=1.06)),(TW,TS,haut(('','WALLAH.',200),y=430)),(TS,T98,haut(('IL A SORTI ','LE SURVÊT',150))),(T98,TEC,haut(('DE ','QUATRE-VINGT-DIX-HUIT.',150))),(TEC,TSP,haut(('IL A FAIT TRENTE MINUTES','',100),('',"D'ÉCHAUFFEMENT.",150),y=346,e=1.08)),(TSP,TG,haut(('PREMIER ','SPRINT.',180),y=420)),(TG,TPF,haut(('LE ','GENOU.',210),y=436)),
 (TPF,TPP,haut(('ET LE PETIT FRÈRE,','',130),y=390)),(TPP,TPA,haut(('IL LUI MET ','UN PETIT PONT,',140))),(TPA,TM,haut(('IL DIT MÊME PAS ','PARDON.',140))),(TM,TV,haut(('MAIS SAH, ','RESPECT,',160))),(TV,TB,haut(('LUI AU MOINS, ','IL EST VENU.',140))),
 (TB,TC,haut(('FOOTZONE, ',"C'EST UNE APPLI GRATUITE.",124),y=366)),(TC,TN,haut(('TU CRÉES ','LE MATCH,',124),y=366)),(TN,TD,haut(('ET TU CHOISIS ','LE NIVEAU.',124),y=366)),(TD,TH,haut(('','DÉBUTANT,',130),y=368)),(TH,TX,haut(("Y'A PAS DE HONTE, ",'FRÈRE.',124),y=366)),(TX,TNO,haut(('ENVOIE ÇA ','À TON DARON.',140))),(TNO,TP,haut(('','NON, EN FAIT,',170),y=410)),(TP,TZ,haut(("L'ENVOIE ",'PAS.',200),y=428))]
COUV=haut(("« J'AI FAILLI",'',130),('','SIGNER PRO »',170),y=360,e=1.08)
def image2(t):
    if t<TE: f=pv(tf(im('d_vante'),1.+.05*lim(t,0,TE),540,1100),VN)
    elif t<TA: f=pv(cadre('d_vante',540,800,1.45+.10*ez((t-TPR)/.10)+.04*lim(t,TE,TA),),VN)
    elif t<T4: f=pv(cadre('d_vante',540,740,1.95+.06*lim(t,TA,T4)),VN)
    elif t<TS: f=pv(tf(im('d_genou'),1.02+.04*lim(t,T4,TS),430,1050,*sec(t,TW,20,.28)),VN); f=chrono(f,t)
    elif t<TEC: f=pv(cadre('d_vante',540,1150,1.55+.05*lim(t,TS,TEC)+.10*ez((t-T98)/.12)),VN)
    elif t<TSP: f=pv(tf(im('d_echauf'),1.02+.03*lim(t,TEC,TSP),540,1100,0,0,2.2*math.sin((t-TEC)*7)),VN)
    elif t<TG: f=pv(tf(im('d_sprint'),1.05+.06*lim(t,TSP,TG),540,1100,*sec(t,TSP2,16,.40)),VN)
    elif t<TPF: f=pv(cadre('d_genou',560,1300,1.35+.12*ez((t-TG2)/.10)),VN); f=blanc(f,.6*(1-(t-TG2)/.12)) if 0<=t-TG2<.12 else f
    elif t<TPA: f=(tf(im('d_pont'),1.+.04*lim(t,TPF,TPA)+.05*ez((t-TPP)/.12),500,1200,*sec(t,TPP,16,.25))); f=pv(f,VN)
    elif t<TM: f=pv(cadre('d_pont',820,960,1.9+.08*lim(t,TPA,TM)),VN)
    elif t<TB: f=pv(tf(im('d_fin'),1.+.05*lim(t,TM,TB),540,1050),VN)
    elif t<TX: f=appli(t)
    elif t<TNO: f=pv(cadre('d_fin',380,860,1.5+.05*lim(t,TX,TNO)),VN)
    elif t<TZ: f=pv(cadre('d_fin',380,800,2.1+.20*ez((t-TP)/.10)),VN)
    else: return finit(couverture(im('d_fin'),t,TZ,COUV),t,[])
    return finit(f,t,ST)
def son(sortie):
    B=Bande(FIN); p=B.pose; bo=B.boom; p(grille(1.2),.05,-22); p(toc(),TPR,-13); p(wh(),TA-.08,-20); p(toc(.6),TFZ,-16); p(wh(),T4-.10,-20); [p(tic(),T4+.12*i,-17) for i in range(int((TW-T4)/.12))]; p(bo,TW,-10.); p(wh(),TS-.10,-20); p(tinte(2500,.5),T98,-17); p(wh(.4,300,3000),TEC+.1,-19); p(wh(.4,300,3000),TEC+.75,-19); p(sifflet(.45),TSP-.02,-19); [p(toc(.8),TSP+.12+.20*i,-16) for i in range(4)]; p(B.court(bo,1.1),TG2,-8.5); p(ouie(B),TG2+.42 if TPF-TG2>.35 else TG2+.2,-15)
    p(wh(),TPF-.08,-20); p(toc(1.),TPP,-13); p(B.snipe,TPP-.06,-13); p(B.court(B.rires,1.2,.5),TPA+.1,-21); p(wh(),TM-.10,-20); p(wh(.26,400,4600),TB,-21); p(B.tap,TD-.12,-14); p(B.succes,TD+.02,-17); p(wh(),TX-.10,-18); p(B.court(B.buzz,.5,.2),TNO,-18); p(B.court(bo,1.),TP+.05,-10); p(wh(),TZ-.12,-18); p(bo,TZ,-8.5)
    mixe(sortie,V,B,(('pro',3.),('footzone',2.),('quatre',2.5),('wallah',3.),('quatre-vingt-dix-huit',2.5),('sprint',3.),('genou',3.),('pont',3.),('pardon',2.5),('respect',2.),('débutant',2.5),('non',2.),('pas',2.),('point',2.5),('app',3.)),[('musique-synth-afrotrap',16.,0.,TG-.02,0.),('musique-synth-afrotrap',22.,TPF,FIN,0.)],FIN,coupes=((TZ-.06,FIN+1,.72),(TNO-.05,TP,.6)))
sort(image2,FIN,son)
