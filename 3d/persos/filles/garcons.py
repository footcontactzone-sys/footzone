"""Les garçons avec les yeux de la base (3d/yeux.py : REGARDS). Anciens yeux ronds : 3d/persos_anciens_yeux.py, et ../v2/ (fiches sans la clé « yeux »)."""
from visage import *; import expressions,persos as P0
YEUX=YX.REGARDS; GROUPE2=('enzo','kevin','lucas','moussa','jordan'); sys.path+=[ICI+'/../groupe2',ICI+'/../groupe3',ICI+'/../groupe4',ICI+'/../groupe4/de_cote',ICI+'/../groupe5']; GROUPE5=('daronne','daron','petit_frere','recruteur','arbitre','gerant'); GROUPE4=('wei','mathis','hugo','bilal','ravi','fatou','linh','chloe','figurant'); GROUPE3=('sofiane','samira','aminata','ibrahim','nassim')
ENERVE,SURPRIS=B.EXPR['enerve'],B.EXPR['surprise']
def config(cle):
    if cle in GROUPE2+GROUPE3+GROUPE4+GROUPE5: import importlib; return dict(importlib.import_module(cle).PERSO)
    return dict(dict(mehdi=P0.MEHDI,rayan=P0.RAYAN)[cle]) if cle in('mehdi','rayan') else dict(fiche(cle),yeux=cle)
def perso(cle,id=1,**plus):
    plus.setdefault('bras','v2')                                                 # bras simples validés le 23/12 (3d/bras.py) ; bras=None : anciens bras
    """n'importe quel perso validé, prêt à animer : p.pose(dict(..., face=dict(p.passage('neutre','enerve',k),clin=…,gx=…)))"""
    if cle=='ines': import ines; return Perso(dict(ines.config(),**plus),id)
    c=dict(config(cle),**plus); return Perso(c,id) if 'cle' in c else B.Char(dict(c,id=id))
def encre(cle): return {'mehdi':.085,'rayan':.026,'ines':1.,'samira':1.,'aminata':1.,'fatou':1.,'linh':1.,'chloe':1.,'daronne':1.}.get(cle) or seuil(config(cle))
