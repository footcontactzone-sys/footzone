"""TOUCHES DE BALLE : le ballon ne change de route que quand un pied le touche vraiment. Validées le 22/12.
Une touche = dict(t, pied, dir=(avant, gauche), g=ligne du ballon ou None, frein). frein 0 = file droit, 1 = s'arrête à la touche suivante."""
import numpy as np
def ballon(acteur,touches,avant=6.2,apres=13.5):
    """cale chaque touche sur la surface réelle de la chaussure (marche avec tous les persos) -> (Ballon, rapport)"""
    from mouvement import Ballon,points_pied,ballon_au_contact
    O=acteur.O; T=[]; rap=[]
    for q in touches:
        P=acteur.P(q['t']); V=points_pied(acteur.ch,q['pied'],P); an=acteur.ch.world['a',q['pied']]; d=(q['dir'][1],-q['dir'][0])                 # terrain (f,g) -> monde (x=g, y=-f)
        p0=(O[0]+q['g'],an[1]) if q.get('g') is not None else (an[0],an[1]-.55*np.sign(q['dir'][0] or 1)); b,ok=ballon_au_contact(V,p0,d); rap.append((q['t'],ok,b.round(2))); T.append((float(q['t']),b,q.get('frein',.12)))
    u=lambda q:np.array([q['dir'][1],-q['dir'][0],0.])/np.hypot(*q['dir']); return Ballon([(T[0][0]-4,T[0][1]-u(touches[0])*avant,.12)]+T+[(T[-1][0]+6,T[-1][1]+u(touches[-1])*apres,0)]),rap
