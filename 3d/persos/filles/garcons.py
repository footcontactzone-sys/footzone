"""Nouveaux yeux des 6 garçons (choix de Kilyan, 22/12, 20 h 02). Anciens yeux : ../v2/ (fiches sans « yeux_f »), gardés tels quels.
Un regard différent pour chacun ; mêmes traits, mêmes sourcils, ni cils ni pointe."""
from visage import *; import expressions,persos as P0
YEUX=dict(
    mehdi=dict(ex=.372,el=.374,hu=.094,hb=.072,tilt=.034),                    # amande ouverte, regard franc
    rayan=dict(ex=.372,el=.366,hu=.076,hb=.068,tilt=.018,irz=.004),           # paupière lourde, regard dur
    ancien=dict(ex=.374,el=.388,hu=.082,hb=.058,tilt=-.022,ir=.100),          # allongé, coin qui descend : calme, un peu fatigué
    yanis=dict(ex=.368,el=.372,hu=.088,hb=.056,tilt=.082,ir=.098),            # étiré vers le haut : malin
    karim=dict(ex=.352,el=.350,hu=.098,hb=.084,tilt=.004,ir=.108),            # plus rond et rapproché
    theo=dict(ex=.358,el=.352,hu=.110,hb=.080,tilt=-.012,ir=.102))            # grand ouvert, un peu inquiet
def regard(y,e):
    """ouverture de l'oeil selon l'expression"""
    q=dict(dict(hu=.092,hb=.074,tilt=.03),**y); g=lambda **k:dict(y,**k)
    if e in('colere','concentration'): return g(hu=q['hu']*.92,hb=q['hb']*.86,fron=.52,tilt=q['tilt']+.018)
    if e=='surprise': return g(hu=q['hu']*1.32,hb=q['hb']*1.22,irz=-.004)
    if e in('joie','sourire'): return g(hu=q['hu']*.92,hb=q['hb']*.70)
    if e=='malin': return g(hu=q['hu']*.84,hb=q['hb']*.92)
    if e=='stress': return g(hu=q['hu']*1.16,hb=q['hb']*1.05)
    return dict(y)
def de_profil(y):
    """correction de dessin de profil (comme en animation) : oeil plus tourné, iris bien lisible"""
    return dict(y,er=.305,rx=.104,ix=.022,tempe=.075)
ENERVE=dict(expressions.E['colere'],moue=0.,cl=-.055,cr=-.045,mw=.205); SURPRIS=dict(expressions.E['surprise'],mw=.165,mo=.20,ol=1.12)
def config(cle): return dict(dict(mehdi=P0.MEHDI,rayan=P0.RAYAN)[cle]) if cle in('mehdi','rayan') else fiche(cle)
def perso(cle,e='neutre',id=1,neuf=True,profil=False):
    c=config(cle); y=regard(YEUX[cle],e); c=dict(c,yeux_f=de_profil(y) if profil else y) if neuf else c; return Perso(c,id) if 'cle' in c else B.Char(dict(c,id=id))
def encre(cle): return {'mehdi':.085,'rayan':.026}.get(cle) or seuil(config(cle))
