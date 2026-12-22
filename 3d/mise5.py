"""Mise en scène 4 s (48 images à 12/s, 5 plans) avec les mouvements validés. Temps du mouvement (tm Mehdi, tr Rayan) choisi image par image : ralenti = pas plus petits."""
from choreo import *; from mouvements import *; from mouvements import course,passement,crochet,feinte_ratee,touches
PM_=enchainer([course.clip(3),passement.clip(),crochet.clip()]); PR_=enchainer([feinte_ratee.clip()],f0=61.5,g0=.30,cap=PI)
# retouches demandées le 22/12 (09:53) : buste plus penché et bras de devant lisible (coude plié à 90°, avant-bras relevé)
PM_['bras_avant']=((-.35,-1.30,.74),(.20,-1.0,-1.0),(-.22,.22,.95)); PM_['pistes']=dict(PM_['pistes'],buste=[(0,1.02),(11.5,1.02)]+[q for q in PM_['pistes']['buste'] if q[0]>12],menton=[(0,-.02),(12,-.02)]+[q for q in PM_['pistes']['menton'] if q[0]>12.5])
def acteurs(M,R): m,r=Acteur(M,O,PM_),Acteur(R,O,PR_); b,_=touches.ballon(m,PM_['touches']); return m,r,b
def vue(f,g,z,ang,dist,haut,lens,roulis=0.): return dict(cadre(f,g,z,ang,dist,haut,lens),roulis=roulis)
def px(v,p):
    x,y,z=projeter(v,p); c,s=math.cos(v.get('roulis',0)),math.sin(v.get('roulis',0)); X,Y=(x-.5)*1080,(y-.5)*1920; return 540+X*c+Y*s*v.get('sr',1),960-X*s*v.get('sr',1)+Y*c,z
