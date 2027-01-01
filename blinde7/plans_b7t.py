# « 1 degré », image 5 : le tram inventé. Atelier à part : python3 anim.py DOSSIER bus, avec ce fichier dans « plus »
import sys; sys.path.insert(0,ICI_S+'/../blinde7'); import tram as TM; importlib.reload(TM)
if 'TRAM_' not in globals(): TM.quai_du_tram(); TRAM_=1
def lumiere_froide(k=.30):
    for l,c,e in((s.r1,(.50,.66,1.),4200),(s.r2,(.72,.80,1.),3400)): l.data.color=c; l.data.energy=e*k
LUD=(-.85,.60,.40)
GLACE=dict(bi=.07,bo=.0,ba=-.12,lu=.30,ll=.22,mw=.17,mo=.0,cl=-.05,cr=-.05,nas=.15)          # trente minutes de tram, et il le sait
HUGT=dict(handr=(-.40,-.98,-1.72),handl=(.44,-1.30,-.98),elbr=(1,.15,-.50),elbl=(-1,.15,-.50),handdr=(-1,-.05,.16),handdl=(1,-.05,.18),mainl='relax',mainr='relax')
def b_tram():
    """Théo sur le quai, bras croisés serrés, gelé : « Toi, t'as fait trente minutes de tram »"""
    p=P_('theo'); X0,Y0=16.2,5.6; P=dict(DEB,yaw=.62,hip=(0,.05,-.10),chest=(.10,.0,-.02),head=(.06,.03,-.02),epaules=.30,regard=(.1,-.05),**{k:v for k,v in HUGT.items()}); met('theo',P,GLACE,X0,Y0,TM.TR)
    s.lights((X0,Y0-1,8),(-.35,.95),1.0); lumiere_froide(.25)          # plus de vert ni de rose sur lui
    return dict(ombres_sol=[(float(p.world['a',q][0])+.25,float(p.world['a',q][1])-.35,1.15,.75,-.9) for q in(-1,1)],cam=(35.5,-13.0,6.2),to=(11.6,14.5,9.6),lens=29,trait=.40,trames=.6,bouge=['theo'],scene='nuit',lumiere=LUD)
def frisson(t,f=6.3,ph=0.): return math.sin(2*math.pi*f*t+ph)*(.55+.45*math.sin(2*math.pi*.61*t+ph*1.7))*.72+.28*math.sin(2*math.pi*f*1.37*t+ph*2.3)
def plus(a,b): return tuple(float(x)+float(y) for x,y in zip(a,b))
def a_tram():
    """14,85 à 17,90 s : il grelotte, regarde le panneau « 30 MIN » puis se tourne vers nous : « sauf que t'as touché zéro ballon » ; il baisse la tête. Bouche fermée (voix de Mehdi)"""
    p=P_('theo'); X0,Y0=16.2,5.6; f=frisson(T_,5.9,.4); f2=frisson(T_,5.3,2.1)
    P=dict(DEB,yaw=.62,hip=(.012*f2,.05,-.10),chest=plus(tj((.06,.0,.10),(1.35,1.75,(.10,.0,-.04)),(2.35,2.80,(.16,.0,-.02))),(.008*f,.006*f2,.010*f2)),head=plus(tj((-.06,.04,.52),(1.30,1.70,(.05,.03,-.04)),(2.35,2.80,(.24,.06,.02))),(.010*f,.008*f2,.010*f2)),epaules=.30+.040*f+tj(0.,(2.30,2.55,.10),(2.70,2.98,-.02)),**{k:v for k,v in HUGT.items()})
    fr=.045*math.sin(2*math.pi*1.45*T_); P['handr']=plus(P['handr'],(fr,0.,.012*f)); P['handl']=plus(P['handl'],(-fr,0.,.012*f2)); g=tj((.35,.20),(1.25,1.45,(.05,.0)),(2.35,2.60,(.05,-.40)))
    from persos import melange; e=expr('theo',p,GLACE); u=float(doux((T_-2.20)/.30)); e=melange(e,expr('theo',p,dict(GLACE,bi=.10,cl=-.085,cr=-.085,lu=.34)),u) if u>0 else e; e=dict(e); e['gx']=e.get('gx',0.)+g[0]; e['gz']=e.get('gz',0.)+g[1]; q=JM.clin(T_,(.75,2.15)); e['clin']=max(e.get('clin',0.),q)
    met('theo',P,e,X0,Y0,TM.TR); s.lights((X0,Y0-1,8),(-.35,.95),1.0); lumiere_froide(.25)
    return dict(ombres_sol=[(float(p.world['a',q][0])+.25,float(p.world['a',q][1])-.35,1.15,.75,-.9) for q in(-1,1)],cam=(35.5,-13.0,6.2),to=(11.6,14.5,9.6),lens=29,trait=.40,trames=.6,bouge=['theo'],scene='nuit',lumiere=LUD)
