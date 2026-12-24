"""IL TOURNE LA TÊTE : le regard part en premier, la tête suit lentement, puis il sourit. Le corps ne bouge pas. 24 images.
clip(sens=1) : vers la droite de l'image ; sens=-1 : vers la gauche."""
SOURIRE=dict(bi=.035,ba=.3,lu=.10,ll=.26,mw=.29,mo=.12,ol=1.5,teeth=2,cl=.085,cr=.09,grin=.9,jaw=.2)          # les deux rangées de dents remplissent la bouche : jamais de trou noir
def clip(sens=1,duree=24):
    k=sens; return dict(duree=duree,pose=dict(chest=(-.02,0,0)),pistes={'gx':[(2,0.),(5,.95*k),(9,.95*k),(15,.25*k)],'gz':[(0,0.)],'head':[(4.5,(0,0,0)),(9.5,(.0,.02*k,.26*k)),(15,(-.02,.04*k,.52*k)),(19,(-.04,.06*k,.52*k))],'+chest':[(6,(0,0,0)),(16,(0,0,.07*k))]},visage=[(0,'neutre'),(11.5,SOURIRE)],clins=(9.,))
