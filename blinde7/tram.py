"""TRAM inventé (aucun réseau réel, aucun logo), de nuit, à quai. Construit le long de x, l'avant vers +x, portes côté quai (-y).
   from tram import quai_du_tram ; quai_du_tram()      à appeler dans un atelier « bus » : le bus est retiré, la rue et les immeubles restent"""
from outils import *; import math
X0,X1,YA,YB=-64.,15.5,20.,31.5; ZB,ZF,ZV,ZT=.75,5.6,12.3,15.2; PORTES=((-4.6,2.6),(-24.,-16.8)); SOL=1.25; QY=18.6
CO,CO2,CR='#5b2fd0','#3a1c93','#f3efe6'
def affiche(nom,txt,w,h,fond=(12,12,22),col=(255,186,48),emit=2.4):
    im=Image.new('RGB',(w,h),fond); d=ImageDraw.Draw(im); t=int(h*.72); f=ImageFont.truetype(ANT,t)
    while d.textlength(txt,font=f)>w*.90: t-=2; f=ImageFont.truetype(ANT,t)
    d.text((w/2,h*.51),txt,font=f,fill=col,anchor='mm'); a=np.array(im); return texmat(nom,a,a,emit)
def quai_du_tram():
    suppr('caisse','bandeau','haut','toitb','plancher','marche','fondi','plaf','siege','dossier','barre','dessusp','vitreb','montant','portem','battant','battc','avant','parebrise','avanth','girouette','girouette2','parechoc','phare','essuie','retro','passage','pneu','jante','moyeu','poteaua','panneau','panneauf','plan','ligne','bordure','trottoir')
    b=lambda n,x0,x1,y0,y1,z0,z1,m,i:boxo(n,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),m,i)
    co,cs,cr=B.mat('tro',CO,rough=.35,spec=.5),B.mat('trs',CO2,rough=.5),B.mat('trc',CR,rough=.35,spec=.5); vi,no=B.mat('trv','#1f2b55',rough=.12,spec=.8),B.mat('trn','#171a2c',rough=.6); ch=B.mat('trin','#e9b26a',rough=.8,emit=.42)
    # le corps : bas violet, ceinture de vitres éclairées, haut crème
    bords=[X0]+[v for p in sorted(PORTES) for v in p]+[X1-3.4]; morceaux=list(zip(bords[::2],bords[1::2]))
    for x0,x1 in morceaux: b('tcaisse',x0,x1,YA,YA+.4,ZB,ZF,co,120); b('tjupe',x0,x1,YA-.04,YA+.3,ZB,ZB+.9,cs,121); b('tlisere',x0,x1,YA-.05,YA+.02,ZF-.55,ZF-.20,cr,121)
    b('tdos',X0,X1-3.4,YB-.4,YB,ZB,ZT,ch,122); b('thaut',X0,X1-3.4,YA,YB,ZV,ZT,cr,121); b('tliseh',X0,X1-3.4,YA-.05,YA+.02,ZV+.25,ZV+.55,co,120); b('tplancher',X0,X1-2,YA+.1,YB,ZB,SOL,no,124); b('tplaf',X0+1,X1-4,YA+.6,YB-.6,ZV-.25,ZV-.05,B.mat('trl','#fff1cf',emit=2.0),123)
    for x0,x1 in morceaux:
        n=max(1,int(round((x1-x0)/7.2))); xs=np.linspace(x0,x1,n+1)
        for a,c in zip(xs[:-1],xs[1:]): b('tmont',a-.16,a+.16,YA,YA+.35,ZF,ZV,no,124)
        b('tmont',x1-.16,x1+.16,YA,YA+.35,ZF,ZV,no,124); b('tmont',x0,x1,YA,YA+.35,ZF,ZF+.22,no,124)
    for x in np.arange(X0+4,X1-8,7.2): b('tfen',x,x+5.8,YB-.55,YB-.42,ZF+.4,ZV-.9,B.mat('trfe','#27306b',rough=.3,emit=.25),123); b('tbas',x-.7,x-.3,YB-.6,YB-.4,SOL,ZV,B.mat('trba','#c98d4b',rough=.8,emit=.25),124)          # de l'autre côté : des vitres sur la nuit
    si=B.mat('trsi','#21b7a8',rough=.8)
    for x in np.arange(X0+5,X1-7,5.2):
        if any(p0-1.6<x<p1+1.6 for p0,p1 in PORTES): continue
        b('tsiege',x-1.1,x+1.1,YA+5.2,YA+9.6,SOL,4.7,si,125); b('tdossier',x-1.3,x-.8,YA+5.2,YA+9.6,4.7,8.1,si,125)
    jn=B.mat('trj','#ffd21f',rough=.35)
    for x in np.arange(X0+4,X1-6,7.): tube([([(x,YA+3.2,SOL),(x,YA+3.2,ZV)],.13)],1,jn,'tbarre',126,2)
    # portes ouvertes : les deux battants glissent le long de la caisse
    for p0,p1 in PORTES:
        b('tseuil',p0,p1,YA-.15,YA+.4,SOL-.28,SOL+.02,jn,125); b('tdessus',p0-.1,p1+.1,YA+.0,YA+.4,ZV-.35,ZV+.05,no,124); e=(p1-p0)/2
        for s_,x in((-1,p0),(1,p1)):
            x0,x1=sorted((x,x+s_*e*.92)); b('tbatt',x0,x1,YA-.34,YA-.14,SOL,ZV-.3,no,124); b('tbattv',x0+.35,x1-.35,YA-.40,YA-.33,ZF-.6,ZV-.9,B.mat('trvp','#54619c',rough=.15,spec=.8,emit=.35),123)
    # l'avant : nez penché, grand pare-brise, phares, destination
    P=[(X1-3.4,ZB),(X1-.3,ZB),(X1,ZB+1.6),(X1-.15,ZF+.2),(X1-1.1,ZV-.2),(X1-2.0,ZT-.4),(X1-3.4,ZT)]; extrude('tnez',P,YA,YB,co,120)
    f=lambda z:float(np.interp(z,[ZB+1.6,ZF+.2,ZV-.2,ZT-.4],[X1,X1-.15,X1-1.1,X1-2.0]))
    def pan(nom,y0,y1,z0,z1,m,i,d=.06): quad(nom,[(f(z0)+d,y0,z0),(f(z0)+d,y1,z0),(f(z1)+d,y1,z1),(f(z1)+d,y0,z1)],m,i)
    pan('tpb',YA+.7,YB-.7,ZF+.2,ZV-.3,vi,123); pan('tpbh',YA+.4,YB-.4,ZV-.2,ZT-.45,no,124); pan('tgir',YA+.9,YB-.9,ZV+.05,ZT-.75,affiche('tgirt','LE CITY  30 MIN',900,190),122,.12); pan('tband',YA+.1,YB-.1,ZF-.65,ZF-.25,cr,121,.07); pan('tpc',YA+.3,YB-.3,ZB+1.62,ZB+2.3,cs,121,.07)
    for y in(YA+1.9,YB-1.9): pan('tphare',y-1.0,y+1.0,3.0,3.75,B.mat('trph','#fff3cc',emit=5.),122,.10)
    quad('tvlat',[(X1-3.2,YA-.05,ZF+.5),(X1-.75,YA-.05,ZF+.5),(X1-1.55,YA-.05,ZV-.5),(X1-3.2,YA-.05,ZV-.5)],vi,123)
    quad('tgir2',[(4.1,YA-.10,ZV+.72),(11.2,YA-.10,ZV+.72),(11.2,YA-.10,ZT-.35),(4.1,YA-.10,ZT-.35)],affiche('tgirt2','LE CITY  30 MIN',760,190),122)
    # articulation, toit, pantographe, câble
    b('tsouf',-11.6,-10.0,YA-.08,YB,ZB+.2,ZT-.1,no,124); b('tclim',-9,1.,YA+1.6,YB-1.6,ZT,ZT+.9,B.mat('trt','#c9c4d6',rough=.6),121); b('tclim',-34,-20,YA+1.6,YB-1.6,ZT,ZT+.9,B.mat('trt','#c9c4d6',rough=.6),121)
    ym=(YA+YB)/2; zc=ZT+6.2; tube([([(6.,ym-1.6,ZT),(9.4,ym-1.6,ZT+3.2),(6.6,ym-1.6,zc-.15)],.13),([(6.,ym+1.6,ZT),(9.4,ym+1.6,ZT+3.2),(6.6,ym+1.6,zc-.15)],.13),([(6.6,ym-2.6,zc-.1),(6.6,ym+2.6,zc-.1)],.16),([(9.4,ym-1.6,ZT+3.2),(9.4,ym+1.6,ZT+3.2)],.10)],1,no,'tpanto',124,2); tube([([(-90,ym,zc+.1),(70,ym,zc+.1)],.07)],1,no,'tcable',124,2)
    # quai : dalles, bande jaune à plots, rails ; abri avec l'affichage
    N=1024; r=np.random.default_rng(5); t=np.zeros((256,N,3),np.float32)+(112,108,142); t+=5*cv2.resize(r.normal(0,1,(64,256)).astype(np.float32),(N,256))[...,None]
    for x in range(0,N,64): cv2.line(t,(x,0),(x,256),(84,80,112),2)
    for y in range(0,256,64): cv2.line(t,(0,y),(N,y),(84,80,112),2)
    b('quaib',-100,100,-62,QY,-.1,.86,B.mat('quaib','#8d89a6',rough=.9),92); quad('quai',[(-80,-60,.90),(80,-60,.90),(80,QY,.90),(-80,QY,.90)],texmat('quai',np.uint8(np.clip(t,0,255)),rough=.85),91)
    b('quaij',-100,100,QY-2.6,QY-1.3,.86,.95,B.mat('quaij','#ffcf33',rough=.8),92); ra=B.mat('rail','#aeb6cc',rough=.25,spec=.9)
    for y in(ym-3.6,ym+3.6): b('trail',-100,100,y-.16,y+.16,0,.16,ra,92)
TR=.90
