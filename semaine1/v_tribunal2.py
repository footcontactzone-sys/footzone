"""« Le tribunal du city », version où les persos parlent (31/12) : l'arbitre, Enzo, Karim et Moussa ont leur voix, Mehdi raconte le reste. Voix : voix/semaine1-tribunal2.mp3 (dialogue déjà monté)."""
from moteur import *
from couleurs_persos import dit,COUL
V=Voix('tribunal2'); T=V.total(); w=lambda m,k=0:V(m,k)-.05; TM=V('mais')-.06; TD=V('scandale')-.06; TIL=V('il')-.06; TC=V('dans')-.30; TW=V('wallah')-.02; TS=V('sans')-.08; TT=V('tribunal')-.05; C1=8.05; TY=9.20; TY2=V("d'arbitre")-.05; TE=V('enzo')-.08; TE2=V('seul')-.10; C2=11.55; TVI=V('la',1)-.05; TAV=V('je')-.08; C3=15.60; TSC=V('le',1)-.08; C4=16.28; T54=V('cinq-quatre')-.05; C5=17.55; T72=V('sept-deux')-.05
TB=V('footzone',1)-.06; TA=V('après')-.05; TME=V('score',1)-.05; TCO=V('autres')-.15; TCF=V('confirment')-.05; TAF=V('affaire')-.08; TAC=V('classée')-.05; TX=V('envoie')-.06; C6=26.05; TF2=V('faute')-.03; C7=27.20; TZ=V('footzone',2)-.06; C8=30.35; C9=31.78; FIN=32.75
T1=None; I=json.load(open(ICI1+'/cap/a_score.json'))
EXS_=Calque([([('Exemple',BL)],46)],1862,ombre=.8)
def appli(t):
    global T1
    T1=T1 or Tel('a_dispute',-160 if t<TCO else -330)
    if t<TCO and T1.yt!=60: T1=Tel('a_dispute',60)
    if t>=TCO and T1.yt!=-330: T1=Tel('a_dispute',-330)
    if t<TCO: f=T1.frame('a_res0' if t<TME else 'a_res1' if t<TME+.16 else 'a_res2'); T1.ligne(f,I['score'],ez((t-TME)/.10))
    else: k=0 if t<TCF else 1 if t<TCF+.22 else 2; f=T1.frame('a_conf%d'%k); c=I['card']; T1.ligne(f,[c[0]+8,c[1]+103,300,22],1.,4)
    if t<TCO: f=cv2.warpAffine(f,np.float32([[.94,0,540*.06],[0,.94,440*.06]]),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)          # le téléphone tient en entier : « Exemple » est dessous, pas dessus
    BD_.pose(f); (EXS_ if t<TCO else EX_).pose(f); return monte_ecran(f,t-TB)
SC1=Calque([([('5 – 4',BL)],260)],1500,ombre=.95,maxi=620); SC2=Calque([([('7 – 2',BL)],190)],760,cx=905,ombre=.95,maxi=310); CL=tampon('AFFAIRE CLASSÉE',1230,(22,163,74),190,-7.); TR_=tampon('TRIBUNAL',1240,(214,38,54),250,-8.)
def video(f,t):
    """la vidéo : l'écran de contrôle"""
    q=f.copy(); g=np.float32(q)*.86; g[::4]*=.72; f=np.uint8(g); cv2.rectangle(f,(70,640),(1010,1620),(255,255,255),10,cv2.LINE_AA)
    if int(t*5)%2==0: cv2.circle(f,(140,712),24,(54,38,230),-1,cv2.LINE_AA)
    REV.pose(f); return f
REV=Calque([([('RALENTI',BL)],62)],736,cx=290,ombre=.6)
TIT=haut(('LA LIGUE 1','',170),('ELLE REPREND ',"AUJOURD'HUI,",150),y=392,e=1.06); D_=lambda c:(lambda *a,**k:dit(c,*a,**k)); EN,AR,KA,MO=[D_(c) for c in('enzo','arbitre','karim','moussa')]
ST=[(0.,TM,TIT),(TM,TIL,haut(('MAIS LE VRAI SCANDALE','',116),('',"D'ARBITRAGE,",170),y=356,e=1.06)),(TIL,TW,haut(('IL EST DANS ','TON CITY,',150))),(TW,TS,haut(('','WALLAH.',200),y=430)),(TS,w('chaque'),haut(('SANS ','FOOTZONE,',160))),(w('chaque'),C1,haut(('CHAQUE MATCH, ÇA FINIT','',104),('','AU TRIBUNAL.',170),y=350,e=1.06)),(C1,TY,AR(("J'AI RIEN VU, MOI.",170),y=420)),(TY,TE,haut(("Y'A PAS ","D'ARBITRE.",160))),(TE,C2,haut(('ENZO, IL TOMBE ','TOUT SEUL.',130))),
 (C2,V("y'a",1)-.05,EN(('PENALTY,',210),y=436)),(V("y'a",1)-.05,TVI,EN(("Y'A PENALTY.",200),y=424)),(TVI,TAV,EN(('LA VIDÉO.',200),y=440)),(TAV,C3,EN(('JE VEUX',140),('MON AVOCAT.',175),y=378,e=1.06)),(C3,C4,haut(('LE ','SCORE ?',190),y=420)),(C4,C5,KA(('CINQ-QUATRE',160),('POUR NOUS.',130),y=378,e=1.06)),(C5,T72,MO(('NON.',230),y=436)),(T72,TB,MO(('SEPT-DEUX',160),('POUR NOUS, FRÈRE.',125),y=378,e=1.08)),
 (TB,TA,haut(('FOOTZONE, ',"C'EST UNE APPLI GRATUITE.",124),y=366)),(TA,TME,haut(('APRÈS LE MATCH, ','TU METS',124),y=366)),(TME,TCO,haut(('','LE SCORE,',130),y=368)),(TCO,TCF,haut(('ET LES ','AUTRES JOUEURS,',124),y=366)),(TCF,TAF,haut(('ILS ','CONFIRMENT.',130),y=368)),(TAF,TX,haut(('AFFAIRE ','CLASSÉE.',170),y=410)),(TX,C6,haut(('ENVOIE ÇA À CELUI','',112),('QUI DIT ','TOUJOURS :',150),y=356,e=1.06)),(C6,C7,EN(("Y'AVAIT FAUTE.",190),y=420)),(C7,w('relève-toi'),AR(('ALLEZ,',210),y=436)),(w('relève-toi'),TZ,AR(('RELÈVE-TOI.',185),y=440))]
FINALE=[(C8,C9,EN(('ET MON PENALTY ?',180),y=420))]
COUV=haut(("« Y'AVAIT ",'FAUTE ! »',122),y=262); VFIN=voile(230,430,.38)
gp=lambda n,t,t0,t1,z=.045,bas=0.,k=1.:tf(an(n,t-t0),k*(1.+z*ez((t-t0)/(t1-t0))),540,0 if bas else 900,0.,bas)          # bas : on descend l'image, la tête ne touche pas le texte
def image2(t):
    if t<TC: f=pv(tf(an('u_card',t),1.+.06*ez((t-TD)/.12),560,900,*sec(t,TD,14,.22)),VN); f=flash(f,t,TD,.4,.12)
    elif t<C1: f=pv(tf(an('u_dispute',t-TC),1.+.04*ez((t-TW)/.12),540,1000,*(sec(t,TW,20,.28) if t<TT else sec(t,TT,22,.28))),VN); (TR_.pose(f,1.,1.+.5*(1-min(1,(t-TT)/.09))**2) if t>=TT else None)
    elif t<TY: f=pv(gp('a_vu',t,C1,TY,.04,30,1.04),VN)
    elif t<TE: f=pv(tf(an('u_card',3.4) if t<TY2 else an('t_vide',t-TY2),1.,540,1050),VN); f=flash(f,t,TY2,.7,.18)
    elif t<C2: f=pv(tf(an('u_enzo',t-TE),1.,430,930,*sec(t,TE2,14,.25)),VN)
    elif t<C3: f=gp('z_enzo',t,C2,C3,.06); f=pv(video(f,t) if TVI<=t<TAV-.05 else f,VN)
    elif t<C4: f=pv(tf(an('u_dispute',t-TSC+.95),1.02,540,1100),VN)
    elif t<C5: f=pv(gp('k_score',t,C4,C5,.04,30,1.06),VN); (pop(SC1,f,t-T54,1.4) if t>=T54 else None)
    elif t<TB: f=pv(gp('m_score',t,C5,TB,.03,80,1.10),VN); (pop(SC2,f,t-T72,1.4) if t>=T72 else None)
    elif t<TAF: f=appli(t)
    elif t<TX: f=pv(tf(an('t_paix',t-TAF),1.,540,1100,*sec(t,TAC,20,.28)),VN); (CL.pose(f,1.,1.+.5*(1-min(1,(t-TAC)/.09))**2) if t>=TAC else None)
    elif t<C6: f=pv(an('u_fin',t-TX),VN)
    elif t<C7: f=pv(tf(gp('f_faute',t,C6,C7),1.,540,1000,*sec(t,TF2,14,.25)),VN)
    elif t<TZ: f=pv(gp('a_leve',t,C7,TZ,.04,50,1.05),VN)
    elif t<C8: return fin_scene('t_part',t,TZ,COUV,VFIN)
    elif t<C9: return finit(pv(gp('f_pen',t,C8,C9),VN),t,FINALE)
    else: f=pv(an('t_part',min(1.95,t-C9+1.25)),VFIN); pop(COUV,f,t-C9+.02,1.2); return f          # l'arbitre s'éloigne, Enzo réclame encore ; dernière image = couverture
    return finit(f,t,ST)
def son(sortie):
    B=Bande(FIN); p=B.pose; bo=B.boom; p(sifflet(),.0,-18); p(toc(),TD,-13); p(wh(),TC-.08,-20); p(bo,TW,-10.5); p(wh(),TS-.08,-20); p(marteau(),TT,-9.); p(marteau(),TT+.20,-12); p(B.snipe,TY2-.10,-12); p(wh(),TE-.08,-19); p(toc(1.),TE2,-11); p(sifflet(.35),V('penalty')-.02,-22); p(tinte(1500,.4),TVI,-20); p(B.court(bo,1.1),V('avocat')+.36,-11); p(wh(),TSC-.08,-20); p(toc(),T54,-14); p(toc(),T72,-13)
    p(wh(.26,400,4600),TB,-21); p(B.tap,TME-.02,-14); p(B.tap,TME+.14,-15); p(B.poc,TCF,-14); p(B.succes,TCF+.22,-15); p(marteau(),TAC,-8.); p(wh(),TX-.10,-18); p(sifflet(.30),C7-.10,-22); p(wh(),TZ-.12,-18); p(bo,TZ,-8.5); p(wh(.18),C8-.06,-22); p(sifflet(.55),C9,-17); p(B.court(bo,.9),C9,-12)
    mixe(sortie,V,B,(('scandale',2.5),('wallah',2.5),('tribunal',2.5),('seul',2.),('avocat',1.5),('confirment',1.5),('classée',2.5),('faute',1.5),('point',2.),('app',2.5)),[('musique-synth-drill',16.,0.,TT-.02,0.),('musique-synth-drill',22.,TY,TAV-.02,0.),('musique-synth-drill',16.,TSC,FIN,0.)],FIN,coupes=((C1-.02,TY,.5),(TZ-.06,FIN+1,.72)))
sort(image2,FIN,son)
