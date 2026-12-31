"""« Le daron », version où les persos parlent (31/12) : le daron et le petit frère ont leur voix, Mehdi raconte le reste. Voix : voix/semaine1-daron2.mp3 (dialogue déjà monté)."""
from moteur import *
from couleurs_persos import dit
V=Voix('daron2'); T=V.total(); C1=1.72; C2=4.30; T4=V('tenu')-.22; TW=V('wallah')-.02; TS=V('sorti')-.22; C3=8.36; C4=10.08; TEC=V('trente')-.50; TSP=V('premier')-.08; TSP2=V('sprint')-.04; C5=12.87; C6=15.52; TPF=V('petit')-.20; TPP=V('petit',1)-.10; TPA=V('pardon')-.55; C7=18.55; C8=20.22; TV=V('venu')-.35; TB=V('footzone',1)-.06; TC=V('crées')-.18; TN=V('choisis')-.20; TD=V('débutant')-.06; TH=V('honte')-.45; TX=V('envoie')-.06; C9=29.60; TZ=V('footzone',2)-.06; C10=32.36; C11=34.16; TPR=V('pro')-.03; TG2=V('genou')-.04; TNO=V('non')-.05; FIN=35.125
T1=None; I=json.load(open(ICI1+'/cap/d_match.json'))
def appli(t):
    global T1
    T1=T1 or Tel('d_vante'); f=T1.frame('d_nouveau' if t<TD-.02 else 'd_niveau'); T1.doigt(f,I['niveau'],(t-TD+.28)/.32); T1.ligne(f,I['niveau'],ez((t-TN)/.12)); T1.habille(f); return monte_ecran(f,t-TB)
def chrono(f,t):
    """les quatre minutes, sur une vraie horloge"""
    return horloge(f,17.+4/60*ez(lim(t,T4,TW))+.0,846,752,182,1.+.10*max(0,1-abs(t-TW)/.12))
def trait(f,t):
    """la balle file entre les jambes : deux traits de vitesse"""
    u=lim(t,TPP,TPP+.25)
    for x,y,l in((470,1580,150),(500,1625,110)): cv2.line(f,(int(x-l*u),int(y+l*.55*u)),(x,y),(255,255,255),9,cv2.LINE_AA) if u>0 else None
    return f
TIT=haut(('TON DARON','',170),('','IL A DIT :',190),y=390,e=1.06); D_=lambda *a,**k:dit('daron',*a,**k); w=lambda m,k=0:V(m,k)-.05
ST=[(0.,C1,TIT),(C1,w("j'ai"),D_(('À MON ÉPOQUE,',170),y=440)),(w("j'ai"),C2,D_(("J'AI FAILLI",150),('SIGNER PRO.',190),y=384,e=1.08)),(C2,T4,haut(("ALORS TU L'AS MIS",'',110),('SUR ','FOOTZONE.',160),y=356,e=1.04)),(T4,TW,haut(('IL A TENU','',110),('','QUATRE MINUTES,',170),y=356,e=1.06)),(TW,TS,haut(('','WALLAH.',200),y=430)),(TS,C3,haut(('IL A SORTI ','LE SURVÊT',150))),(C3,w('monsieur'),D_(('DE QUATRE-VINGT-DIX-HUIT,',130))),(w('monsieur'),C4,D_(('MONSIEUR.',200),y=428)),(C4,TSP,haut(('IL A FAIT TRENTE MINUTES','',100),('',"D'ÉCHAUFFEMENT.",150),y=346,e=1.08)),(TSP,C5,haut(('PREMIER ','SPRINT.',180),y=420)),
 (C5,w('aïe',1),D_(('AÏE,',230),y=480)),(w('aïe',1),w('aïe',2),D_(('AÏE, AÏE,',210),y=476)),(w('aïe',2),w('genou')-.18,D_(('AÏE, AÏE, AÏE.',180),y=466)),(w('genou')-.18,C6,D_(('LE GENOU.',210),y=436)),(C6,TPP,haut(('ET LE PETIT FRÈRE,','',130),y=390)),(TPP,TPA,haut(('IL LUI MET ','UN PETIT PONT,',140))),(TPA,C7,haut(('IL DIT MÊME PAS ','PARDON.',140))),(C7,w('papa'),dit('petit_frere',('FALLAIT FERMER',130),('LES JAMBES,',180),y=366,e=1.06)),(w('papa'),C8,dit('petit_frere',('PAPA.',230),y=456)),(C8,TV,haut(('MAIS SAH, ','RESPECT,',160))),(TV,TB,haut(('LUI AU MOINS, ','IL EST VENU.',140))),
 (TB,TC,haut(('FOOTZONE, ',"C'EST UNE APPLI GRATUITE.",124),y=366)),(TC,TN,haut(('TU CRÉES ','LE MATCH,',124),y=366)),(TN,TD,haut(('ET TU CHOISIS ','LE NIVEAU.',124),y=366)),(TD,TH,haut(('','DÉBUTANT,',130),y=368)),(TH,TX,haut(("Y'A PAS DE HONTE, ",'FRÈRE.',124),y=366)),(TX,C9,haut(('ENVOIE ÇA ','À TON DARON.',140))),(C9,w("l'envoie"),D_(('NON, NON, NON.',190),y=420)),(w("l'envoie"),TZ,D_(("L'ENVOIE PAS.",190),y=428))]
FINALE=[(C10,V('moi')-.05,D_(("J'AI FAILLI",150),('SIGNER PRO,',190),y=384,e=1.08)),(V('moi')-.05,C11,D_(('MOI.',230),y=456))]
COUV=haut(("« J'AI FAILLI",'',104),('','SIGNER PRO »',140),y=272,e=1.12); VFIN=voile(330,540,.36)
gp=lambda n,t,t0,t1,z=.045:tf(an(n,t-t0),1.+z*ez((t-t0)/(t1-t0)),540,900)          # gros plan : très léger rapprochement
def image2(t):
    if t<C1: f=pv(tf(an('e_vante',t),1.+.04*ez(t/C1),540,1000),VN)
    elif t<C2: f=pv(tf(gp('d_vante',t,C1,C2),1.,540,1000,*sec(t,TPR,10,.20)),VN)
    elif t<T4: f=pv(an('e_sur',t-C2),VN)
    elif t<TS: f=pv(tf(an('e_genou',t-T4+.80),1.02,430,1050,*sec(t,TW,20,.28)),VN); f=chrono(f,t)
    elif t<C3: f=pv(an('e_survet',t-TS),VN)
    elif t<C4: f=pv(gp('d_98',t,C3,C4),VN)
    elif t<TSP: f=pv(an('e_echauf',t-TEC),VN)
    elif t<C5: f=pv(tf(an('e_sprint',t-TSP),1.03,540,1100,*sec(t,TSP2,12,.40)),VN)
    elif t<C6: f=pv(tf(gp('d_genou',t,C5,C6,.06),1.,540,1000,*sec(t,TG2,18,.28)),VN); f=blanc(f,.5*(1-(t-TG2)/.12)) if 0<=t-TG2<.12 else f
    elif t<C7: f=pv(tf(an('e_pont',t-TPF),1.,540,1200,*sec(t,TPP,14,.25)),VN)
    elif t<C8: f=pv(gp('p_jambes',t,C7,C8),VN)
    elif t<TB: f=pv(an('e_respect',t-C8),VN)
    elif t<TX: f=appli(t)
    elif t<C9: f=pv(an('e_fin',t-TX),VN)
    elif t<TZ: f=pv(tf(gp('d_non',t,C9,TZ),1.,540,1000,*sec(t,TNO,12,.22)),VN)
    elif t<C10: return fin_scene('e_banc',t,TZ,COUV,VFIN)
    elif t<C11: return finit(pv(gp('d_banc',t,C10,C11),VN),t,FINALE)
    else: f=pv(tf(an('e_banc',min(1.9,t-C11+1.18)),1.),VFIN); pop(COUV,f,t-C11+.02,1.2); return f          # Karim explose de rire ; dernière image = couverture
    return finit(f,t,ST)
def son(sortie):
    B=Bande(FIN); p=B.pose; bo=B.boom; p(grille(1.2),.05,-22); p(toc(.7),TPR,-16); p(wh(),C2-.08,-20); p(toc(.6),V('footzone')-.03,-16); p(wh(),T4-.10,-20); [p(tic(),T4+.12*i,-17) for i in range(int((TW-T4)/.12))]; p(bo,TW,-10.); p(wh(),TS-.10,-20); p(tinte(2500,.5),V('monsieur')-.03,-18); p(wh(.4,300,3000),TEC+.1,-19); p(wh(.4,300,3000),TEC+.75,-19); p(sifflet(.45),TSP-.02,-19); [p(toc(.8),TSP+.12+.20*i,-16) for i in range(4)]; p(B.court(bo,1.1),TG2+.30,-9.5)
    p(wh(),TPF-.08,-20); p(toc(1.),TPP,-13); p(B.snipe,TPP-.06,-13); p(B.court(B.rires,1.2,.5),C8-.10,-22); p(wh(),C8-.05,-21); p(wh(.26,400,4600),TB,-21); p(B.tap,TD-.12,-14); p(B.succes,TD+.02,-17); p(wh(),TX-.10,-18); p(B.court(B.buzz,.5,.2),TNO-.12,-21); p(wh(),TZ-.12,-18); p(bo,TZ,-8.5); p(wh(.18),C10-.06,-22); p(B.court(B.rires,.95,.30),C11-.04,-15); p(B.court(bo,.9),C11,-11)
    mixe(sortie,V,B,(('quatre',2.),('wallah',2.5),('sprint',2.5),('pont',2.5),('pardon',2.),('respect',1.5),('débutant',2.),('point',2.),('app',2.5)),[('musique-synth-afrotrap',16.,0.,C5-.02,0.),('musique-synth-afrotrap',22.,C6,FIN,0.)],FIN,coupes=((TZ-.06,FIN+1,.72),(C9-.05,TZ-.1,.6),(C7-.02,C8,.35)))
sort(image2,FIN,son)
