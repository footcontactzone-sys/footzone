"""BUS DE VILLE inventé (aucun réseau réel), à l'arrêt devant le city, porte avant ouverte. Construit le long de x, il roule vers +x, portes côté trottoir (-y).
    from bus import rue_du_bus ; rue_du_bus(s)      trottoir, route, bus, poteau d'arrêt. PORTE = (x, y, z) du bas de la porte"""
from outils import *
X0,X1,YA,YB=-52.,14.,20.,34.4; ZB,ZF,ZT=1.5,7.9,17.4; D0,D1=3.2,10.6; TR=.9; SOL=2.7; PORTE=((D0+D1)/2,YA,SOL); HP=12.9; CO,CR='#f59a23','#f4ead6'
def affiche(nom,txt,w,h,fond=(14,16,26),col=(255,176,40)):
    im=Image.new('RGB',(w,h),fond); d=ImageDraw.Draw(im); t=int(h*.74); f=ImageFont.truetype(ANT,t)
    while d.textlength(txt,font=f)>w*.92: t-=2; f=ImageFont.truetype(ANT,t)
    d.text((w/2,h*.51),txt,font=f,fill=col,anchor='mm'); a=np.array(im); return texmat(nom,a,a,2.2)
def roue(x,y0,y1,r=2.75):
    t=np.linspace(0,2*np.pi,33)[:-1]; c=lambda q:[(x+q*np.cos(a),TR*0+r+q*np.sin(a)) for a in t]; extrude('pneu',c(r),y0,y1,B.mat('pneu','#10131f',rough=.8),126); extrude('jante',c(r*.62),y0-.08,y0,B.mat('jante','#9aa6bd',rough=.3),127); extrude('moyeu',c(r*.22),y0-.16,y0-.08,B.mat('moyeu','#4a5270',rough=.4),126)
def bus():
    co,cr,vi,no=B.mat('buso',CO,rough=.4,spec=.5),B.mat('busc',CR,rough=.4,spec=.5),B.mat('busv','#2a3a66',rough=.15,spec=.8),B.mat('busn','#1a1f33',rough=.6); b=lambda n,x0,x1,y0,y1,z0,z1,m,i:boxo(n,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),m,i)
    F=(-3.6,-35.); L=2.75
    for x0,x1 in((X0,-28),(-21,D0),(D1,X1)): b('caisse',x0,x1,YA,YA+.5,ZB,ZF,co,120); b('bandeau',x0,x1,YA-.05,YA+.02,ZF-.75,ZF-.35,cr,121)
    b('caisse',X0,X1,YB-.5,YB,ZB,ZT,co,120); b('haut',X0,X1-.5,YA,YB,14.6,ZT,cr,121); b('toitb',X0+.6,X1-1,YA+.8,YB-.8,ZT,ZT+.7,cr,121); b('caisse',X0,X0+.5,YA,YB,ZB,ZT,co,120)
    b('plancher',X0,X1,YA+.2,YB,ZB,SOL,no,124); b('marche',D0,D1,YA-.06,YA+.35,SOL-.45,SOL,B.mat('nez','#ffd84a',rough=.5),125)
    li=B.mat('busi','#e7a860',rough=.8,emit=.55); b('fondi',X0+1,X1-1,YB-1,YB-.6,SOL,14.6,li,122); b('plaf',X0+1,X1-1,YA+.6,YB-1,14.2,14.5,B.mat('busl','#ffe6b0',emit=1.6),123)
    b('siege',D0-9,D0-5.6,YB-5,YB-1.4,SOL,7.6,B.mat('siege','#7b3fa0',rough=.8),125); b('dossier',D0-9.6,D0-8.7,YB-5,YB-1.4,7.6,10.8,B.mat('siege','#7b3fa0',rough=.8),125)
    for x in(D0+.9,D1-.5): tube([([(x,YA+1.4,SOL),(x,YA+1.4,14.1)],.17)],1,B.mat('barre','#ffd21f',rough=.35),'barre',126,2)
    b('dessusp',D0-.05,D1+.05,YA+.02,YA+.5,HP+.2,14.75,cr,121)
    xs=[X0+.8,-44,-36,-28.4]; V=[(xs[i]+.25,xs[i+1]-.25) for i in range(3)]+[(-20.6,-13.2),(-12.8,-5.2),(-4.8,D0-.6)]
    for x0,x1 in V: b('vitreb',x0,x1,YA+.05,YA+.15,ZF+.25,14.2,B.mat('busf','#8a7fb8',rough=.2,spec=.7,emit=.25),123)
    for x in[X0+.4,-44,-36,-28.2,-20.9,-13,-5,D0-.3,D1+.25,X1-.35]: b('montant',x-.30,x+.30,YA,YA+.4,ZF,14.6,no,124)
    b('montant',D1+.5,X1-.6,YA+.05,YA+.15,ZF+.25,14.2,vi,123); b('montant',D0-.2,D1+.2,YA-.02,YA+.4,HP-.1,HP+.35,no,124)
    b('portem',-28,-21,YA+.02,YA+.3,SOL,14.4,vi,123); [b('montant',x-.18,x+.18,YA-.04,YA+.3,ZB,14.6,no,124) for x in(-28,-24.5,-21)]
    for x,s_ in((D0,-1),(D1,1)):                                                     # porte ouverte : un battant de chaque côté, replié vers l'extérieur
        b('battant',x-.12+.25*s_,x+.12+.25*s_,YA-2.6,YA,SOL,HP-.1,vi,123); xx=x+.25*s_; tube([([(xx,YA-2.6,SOL),(xx,YA-2.6,HP-.1),(xx,YA,HP-.1),(xx,YA,SOL),(xx,YA-2.6,SOL)],.20)],1,no,'battc',124,2)
    # avant : pare-brise, girouette, phares, pare-chocs
    b('avant',X1-.5,X1,YA,YB,ZB,ZF-.4,co,120); b('parebrise',X1-.45,X1-.1,YA+.55,YB-.55,ZF-.4,14.5,vi,123); [b('montant',X1-.5,X1+.02,y-.35,y+.35,ZF-.4,14.7,no,124) for y in(YA+.35,YB-.35)]; b('avanth',X1-.5,X1,YA,YB,14.5,ZT,no,124); b('bandeau',X1-.05,X1+.06,YA,YB,ZF-1.1,ZF-.7,cr,121)
    q=X1+.08; quad('girouette',[(q,YA+1.2,14.9),(q,YB-1.2,14.9),(q,YB-1.2,17.1),(q,YA+1.2,17.1)],affiche('gir','12  LE CITY',900,140),122); quad('girouette2',[(D0-.1,YA-.14,13.35),(D1+.1,YA-.14,13.35),(D1+.1,YA-.14,15.25),(D0-.1,YA-.14,15.25)],affiche('gir2','12 LE CITY',480,144),122)
    b('parechoc',X1-.4,X1+.35,YA-.05,YB+.05,ZB-.2,ZB+1.1,no,124)
    for y in(YA+2.1,YB-2.1): b('phare',X1,X1+.22,y-1.1,y+1.1,4.2,5.2,B.mat('phareb','#fff0c0',emit=2.6),122)
    for y in(YA+2.,YA+7.4): tube([([(X1+.05,y+1.6,8.0),(X1+.12,y+3.6,12.2)],.09)],1,no,'essuie',124,2)
    tube([([(X1-.2,YA+.2,13.6),(X1+1.5,YA-.7,13.4),(X1+1.5,YA-.7,12.6)],.13)],1,no,'retro',124,2); b('retro',X1+1.2,X1+1.6,YA-1.5,YA-.1,10.2,12.8,no,124)
    for x in F: b('passage',x-3.4,x+3.4,YA-.02,YA+.4,ZB,6.0,no,124); roue(x,YA-.12,YA+1.8)
def rue_du_bus(s):
    for o in list(bpy.data.objects):
        n=o.name.split('.')[0]
        if n in('but','but2','but3','filet','grille','pot','turf','mat','proj') : o.hide_render=True
    N=1024; r=np.random.default_rng(5); t=np.zeros((256,N,3),np.float32)+(122,114,146); t*=1+.05*cv2.resize(r.normal(0,1,(64,256)).astype(np.float32),(N,256))[...,None]+.05*r.normal(0,1,(256,N,1))
    for x in range(0,N,64): cv2.line(t,(x,0),(x,256),(90,84,116),2)
    for y in range(0,256,64): cv2.line(t,(0,y),(N,y),(90,84,116),2)
    quad('trottoir',[(-80,-60,TR),(80,-60,TR),(80,18.2,TR),(-80,18.2,TR)],texmat('trottoir',np.uint8(np.clip(t,0,255)),rough=.85),91); boxo('bordure',(0,18.7,TR/2),(160,1.,TR+.04),B.mat('bordure','#cfc9d8',rough=.8),92)
    quad('route',[(-120,19,.02),(120,19,.02),(120,58,.02),(-120,58,.02)],B.mat('route','#34375a',rough=.7),91)
    for x in range(-100,110,14): quad('ligne',[(x,44,.05),(x+7,44,.05),(x+7,44.9,.05),(x,44.9,.05)],B.mat('ligne','#e8e4ee',rough=.8),92)
    quad('trott2',[(-120,58,.5),(120,58,.5),(120,70,.5),(-120,70,.5)],B.mat('trott2','#6f6890',rough=.9),91); bus(); lampadaire(30,61); lampadaire(-30,61); lampadaire(58,61)
    x,y=-2.2,15.6; tube([([(x,y,TR),(x,y,15.4)],.17)],1,B.mat('poteaua','#27405a',rough=.4),'poteaua',95,2); a=affiche('arret','ARRÊT  LE CITY',620,150,(22,130,70),(255,255,255)); boxo('panneau',(x,y,13.9),(6.4,.25,1.7),B.mat('panneau','#16824a',rough=.5),96); quad('panneauf',[(x-3.2,y-.14,13.05),(x+3.2,y-.14,13.05),(x+3.2,y-.14,14.75),(x-3.2,y-.14,14.75)],a,96); boxo('plan',(x,y-.05,8.3),(2.6,.2,3.6),B.mat('plan','#f1ecdf',rough=.8),96)
