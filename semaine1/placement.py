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
PLACES['r_cost']=pres([('f_kevin',5.6,41.5,.0),('f_ancien',2.7,42.5,.0),('f_nassim',7.9,43.,.2),('f_mathis',-3.0,42.,.2),('f_wei',-5.6,43.,.0)])          # les clients du snack sont derrière le grillage
PLACES['r_snack']=pres([('f_kevin',4.4,41.5,.0),('f_ancien',1.4,42.5,.0),('f_nassim',7.4,43.,.2),('f_mathis',-1.6,43.5,.2),('f_ravi',-8.6,34.,.4),('f_hugo',-6.2,34.5,.4)])
PLACES['r_misere']=pres([('f_yanis',-6.6,44.,.0),('f_ravi',-3.6,48.,.1),('f_hugo',-1.2,49.,.1),('f_jordan',2.6,46.,.0),('f_ibrahim',6.0,47.,.4),('f_mathis',9.4,45.,.2),('f_wei',-10.4,52.,.3),('f_sofiane',-8.0,55.,.0),('f_nassim',4.4,56.,.2),('f_ines',12.6,54.,.4),('f_ancien',.6,60.,.0),('f_kevin',-5.0,60.,.0),('f_aminata',9.0,60.,.1)])
# --- La daronne (dans la scène : Nassim, la daronne)
_ech={'f_nassim':'f_karim','f_aminata':'f_moussa'}; N1_=[(_ech.get(q[0],q[0]),)+tuple(q[1:]) for q in R1_]
PLACES['n_stop']=vue(.0,-17.5,N1_,course(-3.,37.)); PLACES['n_panique']=vue(-.3,-18.5,N1_,course(6.,37.)); PLACES['n_entend']=vue(1.7,-17.5,N1_,course(-1.,37.,'h'))
PLACES['n_trouve']=vue(-.1,-24.5,N1_); PLACES['n_fin']=vue(.0,-21.5,N1_)          # la daronne est là : plus personne ne court, tout le monde regarde
PLACES['n_joue']=pres([('f_yanis',4.6,38.,.0),('f_ravi',8.4,40.,.2),('f_jordan',-8.6,37.,.0),('f_hugo',1.4,52.,.3),('f_ibrahim',6.8,56.,.4),('f_mathis',11.6,54.,.1),('f_wei',-12.,56.,.3),('f_kevin',-5.4,60.,.0),('f_karim',14.6,60.,.2),('f_ancien',-9.4,62.,.0)])
# --- Le daron (dans la scène : le daron, son fils)
PLACES['e_vante']=vue(.35,-19.,R1_,course(-2.,37.)); PLACES['e_sur']=vue(.3,-15.5,R1_); PLACES['e_genou']=vue(.1,-17.5,R1_); PLACES['e_survet']=vue(.1,-21.,R1_); PLACES['e_echauf']=vue(.1,-23.5,R1_)          # il s'échauffe : tout le monde regarde
PLACES['e_sprint']=vue(1.2,-25.,R1_); PLACES['e_pont']=vue(1.2,-25.,R1_); PLACES['e_respect']=vue(1.2,-25.,R1_); PLACES['e_fin']=vue(.1,-24.,R1_)
# --- Le tribunal du city (dans la scène : l'arbitre, Karim, Moussa, Enzo) : le match est arrêté, tout le monde regarde
def tour(L,D): return [dict(c=c,u=x,d=y+D,t=q[0] if q else 0.) for c,x,y,*q in L]
PLACES.update(t_card=tour(R1_,24.),t_dispute=tour(R1_,26.5),t_paix=tour(R1_,26.5),t_fin=tour(R1_,24.5),t_enzo=tour(R1_,17.5))
_tp={'f_sofiane':(-7.55,61.),'f_hugo':(-3.35,50.2),'f_ravi':(-8.0,49.2)}; PLACES['t_part']=[dict(q,u=_tp[q['c']][0],d=_tp[q['c']][1]) if q['c'] in _tp else dict(q,d=q['d']+27.2-24.5) for q in PLACES['t_fin']]          # la fin : ceux du premier rang tiennent la banderole
# --- Le concours (dans la scène : daron, gérant, Ibrahim, petit frère, Nassim, Mehdi)
_ech={'f_ibrahim':'f_karim','f_nassim':'f_moussa','f_mehdi':'f_theo'}; C1_=[(_ech.get(q[0],q[0]),)+tuple(q[1:]) for q in R1_]
PLACES.update({p:tour(C1_,32.) for p in('c_match','c_ramene','c_clique')})
# la fin du concours : des gars de l'autre côté du grillage, dans la rue, s'arrêtent pour regarder le maillot (jamais un perso qui est déjà devant)
PLACES['c_cintre']=pres([('f_yanis',-2.55,41.5,.3),('f_theo',2.75,41.,.1),('f_ravi',-6.6,43.,.4),('f_hugo',6.1,43.5,.2),('f_wei',-.55,44.5,.3),('f_jordan',4.4,46.,.0),('f_ancien',-4.6,46.5,.0),('f_mathis',1.0,48.,.5)])
# --- Le bus du recruteur : deux passagers restés dans le bus le regardent descendre (z : hauteur du plancher)
def bus(L,sol): return [dict(c=c,u=u,d=d,t=t,z=sol) for c,u,d,t in L]
PLACES['b_bus']=bus([('f_mehdi',-2.5,33.,.3),('f_theo',2.15,34.,.0)],2.7); PLACES['b_cherche']=bus([('f_mehdi',-2.7,33.,1.2),('f_theo',2.5,34.5,.9)],2.7)
# Temps du plan repris autrement : au tout début du bus, son pied passait à travers la marche ; on part du pied déjà au-dessus, au ralenti, et on retrouve le temps normal à 1,2 s
TEMPS={'b_bus':lambda t:.42+t*.65 if t<1.2 else t}
# --- Gros plans où ils parlent (31/12, gestes_parle.py) : les mêmes gens, aux mêmes endroits
PLACES.update(d_vante=vue(.40,-10.6,R1_),d_98=vue(.3,-10.2,R1_),d_genou=vue(.45,-11.2,R1_),p_jambes=vue(.18,-11.8,R1_),d_non=vue(.0,-12.2,R1_))
PLACES.update(a_vu=tour(R1_,12.6),k_score=tour(R1_,11.),m_score=tour(R1_,11.8),z_enzo=tour(R1_,11.6),f_faute=tour(R1_,11.6),a_leve=tour(R1_,12.4),f_pen=tour(R1_,11.6))
PLACES.update({'u_'+q:PLACES['t_'+q] for q in('card','dispute','enzo','fin')})          # mêmes plans, bouches fermées

# --- 1/01 : le public réagit au petit pont (demande de Kilyan, 15 h 18). Le ballon passe entre les jambes à 1,14 s du plan e_pont : chacun part au bon moment (mains sur la tête, bras levés, poing, il montre du doigt, il crie)
PONT=dict(f_theo=.72,f_yanis=.86,f_hugo=.58,f_ravi=-.45,f_jordan=.55,f_ibrahim=.45,f_mathis=-.72,f_wei=.18,f_sofiane=-.45,f_nassim=.72,f_ancien=.62,f_ines=.50,f_aminata=.74,f_mehdi=.78,f_kevin=.60,f_moussa=.62,f_karim=.84)
def reagit(L,avance=0.): return [dict({k:v for k,v in g.items() if k!='t'},des=PONT[g['c']]-avance) for g in L]
RP_=R1_+[('f_theo',2.3,25.,.0),('f_moussa',-2.2,27.5,.0)]          # deux de plus, pour remplir le milieu
PLACES['e_pont']=reagit(vue(1.2,-25.,RP_)); PJ_=dict(f_theo=-1.0,f_yanis=-.80,f_hugo=-1.05,f_ibrahim=-.80,f_moussa=-.75,f_nassim=-.85,f_mehdi=-.75,f_aminata=-.70); PLACES['p_jambes']=[dict(g,des=PJ_.get(g['c'],-1.0)) for g in reagit(vue(.18,-11.8,RP_))]; PLACES['e_respect']=reagit(vue(-.2,-22.5,RP_),-.04)          # juste après, ils en rigolent encore ; puis ils réagissent au check du poing
# --- le banc, gros plan : des joueurs arrêtés derrière le grillage (entre le grillage et le mur) regardent le daron. Jamais Karim ni le petit frère, déjà dans la scène. Le plan large du banc (e_banc) reste sans public : la bâche FootZone cacherait leurs têtes
PLACES['d_banc']=vue(16.6,39.6,[('f_jordan',12.75,62.1,.2),('f_ancien',15.75,62.3,.3),('f_ibrahim',18.05,62.1,.6),('f_mathis',21.2,62.4,2.6),('f_theo',9.9,62.3,.0)])
[g.update(z=-1.55) for g in PLACES['d_banc']]          # le trottoir est plus bas : leurs visages restent sous le titre

# --- 1/01 16 h 28 : le tribunal en encre et points. Le public réagit à ce qui se passe, sur tous les plans du terrain (demande de Kilyan). m : moment fort du plan (secondes), m2 : deuxième moment, pour la moitié d'entre eux
PONT.update(f_bilal=.60); T1_=R1_+[('f_theo',2.7,26.5,.0),('f_bilal',-2.5,28.5,.0)]; DEUX=('f_ravi','f_yanis','f_theo','f_mathis','f_nassim','f_ines','f_kevin','f_wei')
def moments(L,m,m2=None): return [dict({k:v for k,v in g.items() if k!='t'},des=PONT[g['c']]-1.14+(m2 if m2 is not None and g['c'] in DEUX else m)) for g in L]
TRIB=dict(a_vu=(12.6,.35),k_score=(11.,.50),m_score=(11.8,.85),z_enzo=(11.6,.40,3.35),f_faute=(11.6,.70),a_leve=(12.4,.60),f_pen=(11.6,.65),u_card=(24.,1.45),u_dispute=(26.5,.45,2.20),u_enzo=(17.5,.85),u_fin=(24.5,.45),t_paix=(26.5,.35))
PLACES.update({p:moments(tour(T1_,q[0]),*q[1:]) for p,q in TRIB.items()}); PLACES['t_vide']=moments(tour(T1_,24.),.15); PLACES['t_part']=[g if g['c'] in _tp else dict(moments([g],.35)[0]) for g in PLACES['t_part']]
