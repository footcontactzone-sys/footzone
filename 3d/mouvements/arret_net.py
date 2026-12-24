"""ARRÊT NET : il marche ballon sous le bras, s'arrête d'un coup, se fige, puis ses épaules et sa tête tombent (mauvaise nouvelle, déception). 24 images.
clip(ballon=False) : les mains libres."""
from . import marche_ballon as M
def clip(ballon=True,duree=24): return dict(dict(regle=M.tenir,apres=M.ballon) if ballon else {},duree=duree,t0=1.,acteur=M.acteur(stop=9.),
    pistes={'epaules':[(7,0.),(9,.10),(14,.10),(20,-.42)],'+chest':[(7,(0,0,0)),(9.5,(-.05,0,0)),(12,(0,0,0)),(14,(0,0,0)),(20.5,(.30,0,0))],'+head':[(7,(0,0,0)),(9.5,(.04,0,0)),(12,(-.02,0,0)),(14.5,(-.02,0,0)),(21,(.40,0,.05))],'+hip':[(13,(0,0,0)),(20,(0,0,-.05))],'gx':[(0,0.)],'gz':[(0,0.),(15,0.),(19,-.45)]},
    visage=[(0,'neutre'),(7,dict(bi=.05,ba=.35,mw=.165,es=1.05)),(15,dict(bi=.055,bo=-.03,lu=.18,ls=-.10,mw=.180,cl=-.022,cr=-.022))],clins=(13.5,))
