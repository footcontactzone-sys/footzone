"""IL TOURNE LA TÊTE : le regard part en premier, la tête suit lentement, puis il sourit. Le corps ne bouge pas. 24 images.
clip(sens=1) : vers la droite de l'image ; sens=-1 : vers la gauche."""
def clip(sens=1,duree=24):
    k=sens; return dict(duree=duree,pose=dict(chest=(-.02,0,0)),pistes={'gx':[(2,0.),(5,.95*k),(9,.95*k),(15,.25*k)],'gz':[(0,0.)],'head':[(4.5,(0,0,0)),(9.5,(.0,.02*k,.26*k)),(15,(-.02,.04*k,.52*k)),(19,(-.04,.06*k,.52*k))],'+chest':[(6,(0,0,0)),(16,(0,0,.07*k))]},visage=[(0,'neutre'),(14.5,dict(bi=.04,ba=.3,lu=.12,ll=.26,mw=.265,mo=.095,ol=1.35,teeth=1,cl=.088,cr=.094,grin=.6,jaw=.12))],clins=(12.,))
