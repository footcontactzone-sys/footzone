"""preuve : la bibliothèque redonne exactement la scène validée, puis essai sur l'autre perso et en miroir"""
from choreo import *; from mouvements import *; from mouvements import course,passement,crochet,feinte_ratee,touches
bpy.ops.wm.read_factory_settings(use_empty=True); M=Char(MEHDI); R=Char(RAYAN); m,r,b,_=prepare(M,R)
pm=enchainer([course.clip(3),passement.clip(),crochet.clip()]); pr=enchainer([feinte_ratee.clip()],f0=61.5,g0=.30,cap=PI); m2,r2=Acteur(M,O,pm),Acteur(R,O,pr); b2,rap=touches.ballon(m2,pm['touches'])
def pts(a,t): ch=a.ch; ch.pose(a.P(float(t)),peau=False); return np.array([np.array(ch.B[k]@Vector(ch.J[j])) for k,j in((('fore',-1),('w',-1)),(('fore',1),('w',1)),('pelvis','pelvis'))]+[ch.world['k',s] for s in(-1,1)]+[ch.world['a',s] for s in(-1,1)]+[np.array(ch.HD@Vector((0,-1,0)))])
D=lambda a,a2,T:max((np.abs(pts(a,t)-pts(a2,t)).max(),t) for t in T)
print('Mehdi écart max (unités, image)',D(m,m2,np.arange(0,36,.5))); print('Rayan écart max',D(r,r2,np.arange(6,36,.5))); print('ballon écart max',max((np.abs(b.pos(t)-b2.pos(t)).max(),t) for t in np.arange(0,36,.5)))

from controle import controle
K=np.arange(0,36,1.); d=lambda p:[q['t'] for q in p['touches']]
print('scène validée'); controle([m2],b2,d(pm),K); controle([r2],b2,d(pm),K[12:])
print('rôles inversés : Rayan attaque, Mehdi défend'); p1=enchainer([course.clip(3),passement.clip(),crochet.clip()],poids=1.55,H0=-.40); p2=enchainer([feinte_ratee.clip()],poids=1.,H0=-.30,f0=61.5,g0=.30,cap=PI); r3,m3=Acteur(R,O,p1),Acteur(M,O,p2); b3,_=touches.ballon(r3,p1['touches']); controle([r3],b3,d(p1),K); controle([m3],b3,d(p1),K[12:])
print('miroir : passement du pied droit, crochet à gauche'); q1=enchainer([course.clip(3,premier=-1),miroir(passement.clip()),miroir(crochet.clip())]); q2=enchainer([miroir(feinte_ratee.clip())],f0=61.5,g0=-.30,cap=PI); m4,r4=Acteur(M,O,q1),Acteur(R,O,q2); b4,_=touches.ballon(m4,q1['touches']); controle([m4],b4,d(q1),K); controle([r4],b4,d(q1),K[12:])
print('course seule, en biais'); q=enchainer([course.clip(6)],cap=.6); m5=Acteur(M,O,q); b5,_=touches.ballon(m5,q['touches']); controle([m5],b5,d(q),np.arange(0,23,1.))
