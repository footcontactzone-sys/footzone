"""Vidéo 1, mardi 29/12 : « Le faux recruteur ». Voir moteur.py. Images : ../3d/scenes/images/recruteur1_*.jpg (validées) + rendus/r_fin.jpg (couverture)."""
from moteur import *
V=Voix('recruteur'); T=V.total(); BUS,SNA,CAR,FINI='recruteur1_bus','recruteur1_main','recruteur1_carnet','r_fin'
TW=V('wallah')-.02; TB=V('cherche')-.22; TB2=V('connaît')-.30; TBF=V('footzone')-.03; TC=V('costume')-.06; TC2=V('lunettes')-.05; TC3=V('nuit')-.45; TS=V('bureau')-.18; TS2=V('snack')-.12; TP=V('là')-.05; TP2=V('misère')-.10; TN=V('lui')-.18; TN2=V('carnet')-.10; TG=V('salade')-.10; TG2=V('tomate'); TG3=V('oignon'); TL=V('laisse')-.05; TA=V('sur')-.04; TM=V('chaque')-.04; TJ=V('joues'); TK=V('compte'); TCL=V('classement'); TE=V('envoie')-.05; TR=V('real')-.03; TZ=V('footzone',2)-.06; FIN=round((T+.62)*24)/24
# --- la page du carnet : la liste des « joueurs repérés »
def page(k):
    """k : nombre de mots écrits (0 à 3, avec une fraction pour le mot en cours)"""
    n,m=1500,1900; im_=Image.new('RGB',(n,m),(250,247,236)); d=ImageDraw.Draw(im_)
    for y in range(330,m,150): d.line((0,y,n,y),fill=(168,196,226),width=5)
    d.line((210,0,210,m),fill=(236,128,128),width=6); d.text((800,215),'JOUEURS REPÉRÉS',font=ImageFont.truetype(MARK,138),fill=(31,41,80),anchor='mm'); d.line((290,300,1310,288),fill=(31,41,80),width=9)
    for i,(t,c) in enumerate((('Salade',(34,150,70)),('Tomate',(214,48,48)),('Oignon',(140,70,160)))):
        u=min(1.,max(0.,k-i))
        if u<=0: continue
        y=560+i*390; L=Image.new('L',(n,m),0); q=ImageDraw.Draw(L); fo=ImageFont.truetype(MARK,228); q.text((330,y),'%d. %s'%(i+1,t),font=fo,fill=255,anchor='lm'); lg=q.textlength('%d. %s'%(i+1,t),font=fo); a=np.array(L); a[:,int(330+lg*u)+4:]=0; im_.paste(Image.new('RGB',(n,m),(28,38,92)),(0,0),Image.fromarray(a))
        if u>=1: d.line((330,y+112,330+lg,y+100),fill=(28,38,92),width=12)
    a=np.float32(im_)[...,::-1]; rg_=np.random.default_rng(3); g=cv2.resize(cv2.GaussianBlur(rg_.normal(0,1,(m//10,n//10)).astype(np.float32),(0,0),3),(n,m)); a+=g[...,None]*9; return np.clip(a,0,255).astype(np.uint8)
def _fond(): f=cadre(CAR,250,1130,1.9); f=cv2.GaussianBlur(f,(0,0),16); return np.uint8(f*.70)
FO=None; PG={}
def carnet(k,z=1.,dx=0.,dy=0.):
    """la page en gros plan, un peu penchée, spirale en haut, ombre dessous, stylo rouge qui écrit"""
    global FO
    FO=_fond() if FO is None else FO; f=FO.copy(); q=round(k*14)/14
    if q not in PG: PG[q]=page(q)
    P=PG[q]; m,n=P.shape[:2]; c=np.float32([[90,560],[985,500],[1050,1730],[60,1800]]); c=(c-(540,1150))*z+(540+dx,1150+dy); M=cv2.getPerspectiveTransform(np.float32([[0,0],[n,0],[n,m],[0,m]]),c.astype(np.float32)); o=np.zeros((H,W),np.float32); cv2.fillPoly(o,[np.int32(c+(16,34))],1.); o=cv2.GaussianBlur(o,(0,0),26)[...,None]*.6; f=np.float32(f)*(1-o)
    cv=np.zeros((H,W,3),np.uint8); b=(c-c.mean(0))*1.035+c.mean(0); cv2.fillPoly(cv,[np.int32(b)],(122,72,44),cv2.LINE_AA); a=np.zeros((H,W),np.uint8); cv2.fillPoly(a,[np.int32(b)],255,cv2.LINE_AA); a=np.float32(a)[...,None]/255; f=f*(1-a)+cv*a
    w=cv2.warpPerspective(P,M,(W,H),flags=cv2.INTER_AREA); a=cv2.warpPerspective(np.full((m,n),255,np.uint8),M,(W,H),flags=cv2.INTER_LINEAR); a=np.float32(a)[...,None]/255; f=np.uint8(np.clip(f*(1-a)+w*a,0,255)); cv2.polylines(f,[np.int32(b)],True,(38,18,10),7,cv2.LINE_AA)
    pt=lambda x,y:tuple(int(v) for v in (lambda r:(r[0]/r[2],r[1]/r[2]))(M@np.array([x,y,1.])))
    for i in range(13): x=80+i*(n-160)/12; p0,p1=pt(x,34),pt(x,-70); cv2.line(f,p0,p1,(60,40,30),15,cv2.LINE_AA); cv2.line(f,p0,p1,(214,206,200),9,cv2.LINE_AA)
    i=min(2,int(k)); u=k-int(k) if k<3 else 1.; fo=ImageFont.truetype(MARK,228); lg=fo.getlength('%d. %s'%(i+1,('Salade','Tomate','Oignon')[i])); x=330+lg*u; y=560+i*390+30*math.sin(u*40); p=np.array(pt(x,y),float); v=np.array([.62,-.785]); t=np.array([.785,.62])          # stylo
    for r,a0,b0,col in((21,46,520,(36,30,30)),(15,50,514,(48,62,226))): cv2.line(f,tuple(np.int32(p+v*a0)),tuple(np.int32(p+v*b0)),col,r*2,cv2.LINE_AA)
    cv2.fillPoly(f,[np.int32([p,p+v*62+t*20,p+v*62-t*20])],(36,30,30),cv2.LINE_AA); cv2.fillPoly(f,[np.int32([p+v*12,p+v*56+t*12,p+v*56-t*12])],(190,214,240),cv2.LINE_AA); cv2.line(f,tuple(np.int32(p+v*430+t*24)),tuple(np.int32(p+v*516+t*24)),(210,210,214),8,cv2.LINE_AA); return f
TELE=None; CLB=json.load(open(ICI1+'/cap/r_classement.json'))
def appli(t):
    global TELE
    TELE=TELE or Tel(CAR,-70); D=[TM+.10,V('match'),TJ,TK]; k=sum(t>=x for x in D[1:]) if t>=TM else 0; k=min(k,3); a=k; u=(t-D[k])/.16 if k else 1.
    f=TELE.frame('r_cl%d'%(k-1),'r_cl%d'%k,ez(u)) if k and u<1 else TELE.frame('r_cl%d'%k); TELE.ligne(f,CLB['cl%d'%k],1. if t>=TM else ez((t-TA-.45)/.2),4); BD_.pose(f); EXB_.pose(f); return monte_ecran(f,t-TA)
TIT=haut(("Y'A UN RECRUTEUR",'',140),('QUI DÉBARQUE ','AU CITY,',140),y=386,e=1.12); TVB=V('et')-.06
ST=[(0.,TVB,TIT),(TVB,TW,haut(('ET IL EST VENU','',130),('','EN BUS,',190),y=372,e=1.06)),(TW,TB,haut(('','WALLAH.',200),y=430)),(TB,TB2,haut(('IL CHERCHE LE PROCHAIN','',104),('',"BALLON D'OR",170),y=350,e=1.06)),(TB2,TC,haut(('ET IL CONNAÎT MÊME PAS','',112),('','FOOTZONE, MISKINE',140),y=360,e=1.06)),
 (TC,TC2,haut(('COSTUME ','TROP GRAND',150))),(TC2,TC3,haut(('LUNETTES ','NOIRES',150))),(TC3,TS,haut(('IL FAIT ','NUIT',180),y=410)),(TS,TS2,haut(('SON BUREAU ?','',170),y=410)),(TS2,TP,haut(('','LE SNACK.',210),y=440)),
 (TP,TP2,haut(('LÀ, ','LE PETIT FRÈRE,',140))),(TP2,TN,haut(('IL MET ','LA MISÈRE',150),('À TROIS GRANDS','',120),y=370,e=1.06)),(TN,TN2,haut(('ET LUI, ','IL NOTE TOUT',140))),(TN2,TG,haut(('DANS ','SON CARNET',150))),
 (TG,TG2,haut(('','SALADE.',200),y=420)),(TG2,TG3,haut(('','TOMATE.',200),y=420)),(TG3,TL,haut(('','OIGNON.',200),y=420)),(TL,TA,haut(('LAISSE TOMBER, ','FRÈRE.',130))),
 (TA,V('une')-.03,haut(('SUR ','FOOTZONE,',124),y=366)),(V('une')-.03,TM,haut(('UNE ','APPLI GRATUITE,',124),y=366)),(TM,TK,haut(('CHAQUE MATCH ','QUE TU JOUES',124),y=366)),(TK,TCL,haut(('IL COMPTE ','DANS LE',124),y=366)),(TCL,TE,haut(('CLASSEMENT ','DE TA VILLE.',124),y=366)),
 (TE,V('attend')-.05,haut(('ENVOIE ÇA À ','CELUI QUI',130))),(V('attend')-.05,TZ,haut(('ATTEND ENCORE','',120),('',"L'APPEL DU REAL.",140),y=360,e=1.06))]
COUV=haut(('IL CHERCHE LE NOUVEAU','',118),('',"BALLON D'OR",190),y=360,e=1.12)
VH=voile(330,560,.86)
def baisse(f,d):
    """descend l'image de d pixels : l'enseigne se lit sous le texte"""
    return cv2.warpAffine(f,np.float32([[1,0,0],[0,1,d]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def image2(t):
    L=lambda a,b:min(1.,max(0.,(t-a)/(b-a)))
    if t<TW: f=pv(tf(im(BUS),1.+.05*L(0,TW),540,1050),VN)
    elif t<TB: f=pv(baisse(tf(im(BUS),1.02+.08*ez((t-TW)/.12),560,300,*sec(t,TW,18,.28)),340),VH)
    elif t<TB2: f=pv(cadre(BUS,520,760,1.55+.06*L(TB,TB2)),VN)
    elif t<TC: f=pv(cadre(BUS,520,690,2.25+.10*L(TB2,TC)),VN)
    elif t<TC2: f=pv(tf(im(SNA),1.02+.05*L(TC,TC2),420,1150),VN)
    elif t<TC3: f=pv(cadre(SNA,420,640,2.5+.08*L(TC2,TC3)),VN)
    elif t<TS: f=pv(tf(np.uint8(im(SNA)*.62),1.+.04*L(TC3,TS),540,960),VN)
    elif t<TS2: f=pv(tf(im(SNA),1.04+.03*L(TS,TS2),700,820),VN)
    elif t<TP: f=pv(baisse(tf(im(SNA),1.02+.10*ez((t-TS2)/.12),560,240,*sec(t,TS2,20,.28)),380),VH)
    elif t<TP2: f=pv(cadre(CAR,690,1010,1.75+.06*L(TP,TP2)),VN)
    elif t<TN: f=pv(cadre(CAR,720,880,1.42+.05*L(TP2,TN)),VN); f=flash(f,t,TP2+.02,.5,.14)
    elif t<TN2: f=pv(tf(im(CAR),1.+.05*L(TN,TN2),260,1000),VN)
    elif t<TG: f=pv(cadre(CAR,300,1080,2.1+.10*L(TN2,TG)),VN)
    elif t<TL: k=np.interp(t,[TG,TG+.42,TG2,TG2+.42,TG3,TG3+.42],[0,1,1,2,2,3]); f=pv(carnet(k,1.+.03*L(TG,TL),*sec(t,TG3+.40,14,.25)),VN)
    elif t<TA: f=pv(cadre(FINI,790,900,2.0+.06*L(TL,TA)),VN)
    elif t<TE: f=appli(t)
    elif t<TZ: f=pv(tf(im(FINI),1.+.045*L(TE,TZ)+.05*ez((t-TR)/.12),540,1000,*sec(t,TR,16,.25)),VN)
    else: return finit(couverture(cadre(FINI,400,900,1.12),t,TZ,COUV),t,[])
    return finit(f,t,ST)
def son(sortie):
    B=Bande(FIN); p=B.pose; bo,sn=B.boom,B.snipe
    p(porte_bus(),.02,-15); p(toc(),V('bus')-.02,-14); p(bo,TW,-10.5); p(wh(),TB-.10,-20); p(toc(.6),V('footzone'),-16); p(wh(),TC-.10,-20); p(toc(.7),TC2,-16); p(tinte(2900,.4),TC2+.10,-22); p(bp(rgs.normal(0,1,int(.9*SR)),3800,4900)*(np.clip(np.sin(2*pi*30*TT(.9)),0,1)**2)*.25,TC3+.05,-20)
    p(wh(),TS-.08,-20); p(B.court(bo,1.1),TS2,-9.5); p(wh(.24,400,4200),TP-.10,-18); p(sn,TP2-.08,-11); p(B.court(B.rires,1.1,.5),TP2+.35,-22); p(wh(),TN-.08,-20)
    for x in(TG,TG2,TG3): p(stylo(.42),x,-13)
    p(B.court(bo,1.2),TG3+.40,-8.5); e_=np.interp(np.arange(len(B.ahhh))/SR,[0,.60,.88],[1,1,0]); p(toc(1.),TL,-14); p(wh(.26,400,4600),TA,-21); p(B.tap,TA+.40,-15)
    for i,x in enumerate((V('match'),TJ,TK)): r=1+.12*i; q=np.arange(0,len(B.poc)-1,r); p(np.interp(q,np.arange(len(B.poc)),B.poc),x,-14)
    p(B.succes,TK+.04,-15); p(wh(.24,500,5200),TE-.10,-18); p(B.court(B.buzz,.55,.2),TR+.32,-19); p(wh(),TZ-.12,-18); p(bo,TZ,-8.5)
    mixe(sortie,V,B,(('bus',2.5),('wallah',3.),('footzone',2.),('snack',3.),('misère',3.),('salade',2.5),('tomate',2.5),('oignon',3.),('gratuite',2.),('ville',2.),('real',3.),('point',2.5),('app',3.)),[('musique-drill',22.,0.,TS2-.02,0.),('musique-drill',16.,TS2+.55,TG-.02,0.),('musique-drill',16.,TL,FIN,0.)],FIN,coupes=((TZ-.06,FIN+1,.72),))
sort(image2,FIN,son)
