# « 1 degré », image 5 : le tram inventé. Atelier à part : python3 anim.py DOSSIER bus, avec ce fichier dans « plus »
import sys; sys.path.insert(0,ICI_S+'/../blinde7'); import tram as TM; importlib.reload(TM)
if 'TRAM_' not in globals(): TM.quai_du_tram(); TRAM_=1
if 'E0T' not in globals(): E0T=(s.r1.data.energy,s.r2.data.energy)
LUD=(-.85,.60,.40)
GLACE=dict(bi=.07,bo=.0,ba=-.12,lu=.30,ll=.22,mw=.17,mo=.0,cl=-.05,cr=-.05,nas=.15)          # trente minutes de tram, et il le sait
HUGT=dict(handr=(-.40,-.98,-1.72),handl=(.44,-1.30,-.98),elbr=(1,.15,-.50),elbl=(-1,.15,-.50),handdr=(-1,-.05,.16),handdl=(1,-.05,.18),mainl='relax',mainr='relax')
def b_tram():
    """Théo sur le quai, bras croisés serrés, gelé : « Toi, t'as fait trente minutes de tram »"""
    p=P_('theo'); X0,Y0=16.2,5.6; P=dict(DEB,yaw=.62,hip=(0,.05,-.10),chest=(.10,.0,-.02),head=(.06,.03,-.02),epaules=.30,regard=(.1,-.05),**{k:v for k,v in HUGT.items()}); met('theo',P,GLACE,X0,Y0,TM.TR)
    s.r1.data.energy=E0T[0]*.25; s.r2.data.energy=E0T[1]*.30          # moins de vert et de rose sur sa peau
    s.lights((X0,Y0-1,8),(-.35,.95),1.0)
    return dict(ombres_sol=[(float(p.world['a',q][0])+.25,float(p.world['a',q][1])-.35,1.15,.75,-.9) for q in(-1,1)],cam=(35.5,-13.0,6.2),to=(11.6,14.5,9.6),lens=29,trait=.40,trames=.6,bouge=['theo'],scene='nuit',lumiere=LUD)
