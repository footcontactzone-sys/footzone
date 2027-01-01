# ESSAIS « il parle » (30 et 31/12), en gros plan, un seul perso. Lancé par semaine1/anim.py avec {"plan":"p_parle","tout24":1,"plus":["…/3d/scenes/parle_essai.py"]}
import parle,gros_plan as GP
FV_=J.get('voix','/tmp/parle_voix.json'); PV=json.load(open(FV_)) if os.path.exists(FV_) else {}          # son, texte ou mots, qui parle
VX=parle.Voix(PV['son'],texte=PV.get('texte'),mots=PV.get('mots'),a=PV.get('a',0.),b=PV.get('b'),debut=PV.get('debut',.25)); print('VOIX',VX.controle(),flush=True); QUI_=PV.get('qui','mehdi')
mel=__import__('persos').melange
def jeu(e0,*L):
    """visage de base qui change au fil de la phrase : (t0, t1, réglages)…"""
    e=dict(e0)
    for a,b,n in L: e=mel(e,dict(e0,**n),float(parle.ss(a,b,T_)))
    return e
def p_parle():
    """l'attaquant (Yanis, le Solo) se vante : « Filmez-moi (sourcils et menton qui montent), filmez-moi (plus fort, la tête avance), c'est dedans (sourire en coin, un sourcil levé, il le garde) »"""
    enseigne(0) if 'enseigne' in globals() else None
    p=P_(QUI_,**GP.reglages(QUI_)); p.gros_plan=1; GP.mat_(p); k=K_(p)[0]
    b=jeu(dict(mw=.21,cl=.020,cr=.040,bl=.02,br=.04,lu=.12,ll=.08),
        (.36,.60,dict(bl=.055,br=.065,bi=.065,bo=.045,lu=-.05,ll=-.01,es=1.10,mw=.215)),
        (.92,1.10,dict(bl=.05,br=.06,lu=.05,ll=.05,es=1.03)),
        (1.10,1.30,dict(bl=.070,br=.080,bi=.085,bo=.060,lu=-.08,ll=-.02,es=1.15,mw=.225,cl=.03,cr=.05)),
        (1.66,1.98,dict(bl=-.045,br=.135,bi=.0,bo=.02,lu=.17,lur=-.10,ll=.16,mw=.255,mx=.030,cl=.012,cr=.125,grin=.35)))
    d=VX.parle(T_,b,14,fort=((.50,1.0,1.30),(1.16,1.64,1.36),(1.84,2.28,1.32)),tient=1)
    H_=tj((.01,-.16,.05),(.34,.66,(-.15,-.14,.02)),(.94,1.12,(-.05,-.15,.03)),(1.10,1.34,(-.12,-.10,.0)),(1.66,2.02,(-.09,-.15,.13)),(2.25,2.7,(-.12,-.13,.11))); C_=tj((.02,0,0),(.34,.66,(-.02,0,0)),(1.06,1.34,(.13,.02,0)),(1.66,2.05,(.03,-.03,.03)))
    P=parle.pose(dict(yaw=.24,chest=C_,head=H_,footl=(-.55,.05,0,0,-.2),footr=(.55,-.1,0,0,.2)),d); f=P.pop('face'); f['gx']+=-.06
    met3(QUI_,P,f,0.,0.,L=None,R=None,ph=.1); h=9.25*k; lum(0,0,h-1.); return dict(cam=(.25,-15.5,h+.10),to=(.02,0.,h-.14),lens=100,trait=.42,scene='jour',focus=15.5,petit=.4,bouge=[QUI_])
GX=(-25.6,62.6); GD=A(.10,-.995,0)          # le gardien, devant la vitrine du snack ; sens de la caméra
DEV=[]
def devanture():
    """devant le snack : le grillage de ce côté est retiré (la caméra est au milieu), petite enseigne verticale « SNACK » à côté de la vitrine"""
    for o in list(bpy.data.objects):
        if o.name.split('.')[0]=='ens': o.hide_render=True          # la grande enseigne, coupée par le cadre, laisse la place à la petite
    if DEV: return
    DEV.append(1)
    for o in list(bpy.data.objects):
        n=o.name.split('.')[0]; X=[v.co[1] for v in o.data.vertices] if o.type=='MESH' else [q.co[1] for w in o.data.splines for q in w.points] if o.type=='CURVE' else []
        if n in('grille','pot','mat','matp','proj','lampe','lamp','lampadaire','boule','globe') and X and min(X)>44: o.hide_render=True
    im=Image.new('RGB',(150,700),(20,12,30)); dr=ImageDraw.Draw(im); [dr.text((75,78+136*q),c_,font=ImageFont.truetype(D3_S+'/../polices/Anton-Regular.ttf' if os.path.exists(D3_S+'/../polices/Anton-Regular.ttf') else D3_S+'/../../polices/Anton-Regular.ttf',118),fill=(255,190,40),anchor='mm') for q,c_ in enumerate('SNACK')]; a=np.array(im); x0,y0,z0,w_,h_=-24.72,67.2,8.35,.82,3.4
    boxo('bandeau',(-26,72.1,12.15),(26,.3,4.3),B.mat('bandeau','#45265c',rough=.8),120); boxo('snv',(x0,y0+.12,z0+h_/2),(w_+.16,.18,h_+.16),B.mat('snv','#e11d48',rough=.6),120); quad('snvt',[(x0-w_/2,y0,z0),(x0+w_/2,y0,z0),(x0+w_/2,y0,z0+h_),(x0-w_/2,y0,z0+h_)],texmat('snvt',a,a,2.4),121)
def p_gardien():
    """le gardien (Sofiane), au snack, la bouche pleine : « J'arrive, frère (il mâche, tranquille)… y'a plus de sauce (il regarde son tacos, déçu) »"""
    import tacos
    enseigne(0); devanture(); neuf='sofiane' not in PP; p=P_('sofiane',**GP.reglages('sofiane',sans=('gants_gardien',))); p.gros_plan=1; k=K_(p)[0]
    if neuf: GP.mat_(p); tacos.dans_la_main(p,1)
    b=jeu(dict(mw=.185,cl=.008,cr=.004,bl=.0,br=.01,bi=.01,lu=.16,ll=.12),
        (.40,.66,dict(bl=.05,br=.075,bi=.045,bo=.03,lu=.07,ll=.08,mw=.195,cl=.02,cr=.012)),
        (1.36,1.60,dict(bl=.02,br=.03,bi=.02,lu=.16,ll=.12)),
        (1.68,1.88,dict(bl=.045,br=.075,bi=.05,bo=.03,lu=.09,ll=.10,cl=.02,cr=.012)),
        (2.30,2.62,dict(bi=.095,bo=-.045,ba=-.2,lu=.20,ls=-.18,ll=.06,gx=.42,gz=-.75,cl=-.020,cr=-.022)),
        (3.28,3.52,dict(bi=.125,bo=-.045,ba=-.2,lu=.10,ls=-.20,ll=.06,gx=-.05,gz=0.,cl=-.038,cr=-.040)))
    d=VX.parle(T_,b,7,fort=((.70,1.28,1.12),(3.38,3.74,1.15)),tient=1,plein=1.); f=d['face']
    calme=1.-float(parle.ss(.0,.05,f['mo'])); m=math.sin(2*math.pi*1.75*T_); f['jaw']+=calme*.16*(.5+.5*m); f['mx']=f.get('mx',0.)+calme*.014*math.cos(2*math.pi*1.75*T_); f['joue']=-(.95+.13*m*calme-.10*(1-calme))          # il mâche dans les silences
    y=.34; H_=tj((.02,-.16,-.04),(.38,.70,(-.05,-.20,-.10)),(1.62,1.86,(-.04,-.21,.05)),(2.28,2.64,(.13,.02,.03)),(3.26,3.56,(.0,-.20,.08))); C_=tj((.05,0,0),(2.28,2.64,(.08,.01,0)),(3.26,3.56,(.04,0,.02)))
    P=parle.pose(dict(yaw=y,chest=C_,head=H_,footl=(-.55,.05,0,0,-.2),footr=(.55,-.1,0,0,.2)),d); f=P.pop('face'); h=9.25*k
    dx,dy,dz=tj((-.04,.0,.22),(.05,.55,(.0,.0,.0)),(2.45,2.80,(-.02,-.10,.10)),(3.28,3.56,(.02,-.12,.03))); vb=.010*math.sin(2*math.pi*.9*T_)
    def tient(p,P):
        P['mainr']='tacos'; W=A(*GX,0)+tourne_(y,.80+dx,-2.02+dy,0.)*k+A(0,0,h-1.98+dz+vb); return bras(p,P,'r',W,MP.oriente(tourne_(y,-1.,-.06,-.22),tourne_(y,-.12,1.,.06)),tourne_(y,.75,.25,-.9))
    met2('sofiane',P,f,*GX,prep=lambda p,P:tient(p,P),ph=.4)
    c=A(*GX,0)+GD*13.+A(0,0,h+.05); lum(GX[0],GX[1],h-1.); return dict(cam=tuple(c),to=(GX[0]+.20,GX[1],h-.46),lens=76,trait=.42,scene='jour',focus=13.,petit=.4,bouge=['sofiane'],halos=[])
