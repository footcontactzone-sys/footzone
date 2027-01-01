"""Qui est où dans le city, plan par plan (foule.py). Positions en unités de la scène : x vers la droite, y vers le fond (la scène se joue autour de y = 0, le grillage du fond est vers y = 60).
Un perso déjà dans la scène n'est JAMAIS aussi dans le fond. f_ : il regarde et fait un geste ; g_ / h_ : il court vers la droite / la gauche, tous derrière le même ballon."""
def vue(cx,cy,L,course=(),t=0.):
    """les mêmes gens au même endroit, vus depuis la caméra (cx, cy)"""
    return [dict(c=c,u=x-cx,d=y-cy,t=q[0] if q else 0.) for c,x,y,*q in L]+[dict(c=c,u=x-cx,d=y-cy,t=q) for c,x,y,q in course]
def pres(L): return [dict(c=c,u=u,d=d,t=q[0] if q else 0.) for c,u,d,*q in L]
PLACES={}
# --- Le faux recruteur (dans la scène : recruteur, petit frère, Karim, Enzo, Moussa)
R1_=[('f_ravi',-7.6,22.,.2),('f_hugo',-4.9,23.,.2),('f_yanis',7.6,20.,.0),('f_ibrahim',5.0,27.,.5),('f_jordan',-10.6,27.,.0),('f_mathis',10.4,28.,.1),
     ('f_wei',-13.,46.,.3),('f_sofiane',-9.4,47.,.0),('f_nassim',-2.6,49.,.2),('f_ancien',1.4,51.,.0),('f_ines',6.6,48.,.4),('f_kevin',11.,50.,.0),('f_aminata',15.,49.,.1),('f_mehdi',-6.0,52.,.6)]
def course(x0,y=36.,sens='g'):
    s=1 if sens=='g' else -1; return [(sens+'_rayan',x0,y,.0),(sens+'_theo',x0-s*4.2,y+2.2,.21),(sens+'_lucas',x0-s*7.4,y-1.2,.40),(sens+'_bilal',x0-s*11.,y+1.4,.12)]
PLACES['r_laisse']=vue(.4,-17.,R1_,course(2.,37.)); PLACES['r_fin2']=vue(.2,-24.,R1_,course(-15.,37.)); PLACES['r_note']=vue(2.2,-32.,R1_,course(14.,37.,'h'))
PLACES['r_cost']=pres([('f_kevin',5.2,31.,.0),('f_hugo',-3.8,34.,.3),('f_ravi',-6.0,33.5,.3),('f_mathis',8.0,36.,.2),('f_wei',-8.4,30.,.0)])
PLACES['r_snack']=pres([('f_kevin',-5.6,33.,.0),('f_ravi',-9.6,35.,.4),('f_hugo',-7.6,36.,.4),('f_mathis',4.6,29.5,.2),('f_jordan',8.4,30.,.0)])
PLACES['r_misere']=pres([('f_yanis',-6.6,44.,.0),('f_ravi',-3.6,48.,.1),('f_hugo',-1.2,49.,.1),('f_jordan',2.6,46.,.0),('f_ibrahim',6.0,47.,.4),('f_mathis',9.4,45.,.2),('f_wei',-10.4,52.,.3),('f_sofiane',-8.0,55.,.0),('f_nassim',4.4,56.,.2),('f_ines',12.6,54.,.4),('f_ancien',.6,60.,.0),('f_kevin',-5.0,60.,.0),('f_aminata',9.0,60.,.1)])
