"""Mise en scène 4 s (48 images à 12/s, 5 plans) avec les mouvements validés. Temps du mouvement (tm Mehdi, tr Rayan) choisi image par image : ralenti = pas plus petits."""
from choreo import *; from mouvements import *; from mouvements import course,passement,crochet,feinte_ratee,touches
PM_=enchainer([course.clip(3),passement.clip(),crochet.clip()]); PR_=enchainer([feinte_ratee.clip()],f0=61.5,g0=.30,cap=PI)
def acteurs(M,R): m,r=Acteur(M,O,PM_),Acteur(R,O,PR_); b,_=touches.ballon(m,PM_['touches']); return m,r,b
def vue(f,g,z,ang,dist,haut,lens,roulis=0.): return dict(cadre(f,g,z,ang,dist,haut,lens),roulis=roulis)
def px(v,p):
    x,y,z=projeter(v,p); c,s=math.cos(v.get('roulis',0)),math.sin(v.get('roulis',0)); X,Y=(x-.5)*1080,(y-.5)*1920; return 540+X*c+Y*s*v.get('sr',1),960-X*s*v.get('sr',1)+Y*c,z
