"""IL ATTEND SUR LE CÔTÉ : bras croisés, il change d'appui d'une jambe sur l'autre. Les pieds restent posés. 24 images."""
CROISES=dict(handl=(1.16,-1.36,-1.30),elbl=(-1,.05,-.6),handdl=(1,-.05,.05),handxl=(0,1,.1),mainl='relax',handr=(-1.227,-1.054,-1.385),elbr=(1,.05,-.6),handdr=(-1,.164,-.376),handxr=(0,1,1.945),mainr='cachee')          # 25/12 : le poignet gauche est derrière l'avant-bras droit et la main, qu'on ne voit pas, n'est pas dessinée : aucun bout de peau ne peut dépasser
BRAS_NUS=dict(CROISES,handr=(-1.22,-1.08,-1.56),handdr=(-1,-.05,.10),handxr=(0,1,.6),mainr='relax')          # manches courtes : la main se voit, c'est normal
def croises(p): return CROISES if any('cuff' in q['o'].name for q in p.skinned) else BRAS_NUS
def regle(s,t,q): q.update({k:v for k,v in croises(s.p).items() if k in('handr','handdr','handxr','mainr')}); return q
def clip(duree=24): return dict(duree=duree,regle=regle,pose=dict(CROISES,footl=(-.72,.04,0,0,-.28),footr=(.72,-.06,0,0,.30)),
    pistes={'hip':[(4,(-.46,.0,-.13)),(9,(.02,.0,-.03)),(14,(.46,.0,-.13)),(24,(.46,.0,-.13))],'hipr':[(4,(0,.12,.05)),(14,(0,-.12,-.05))],'chest':[(4.5,(-.02,-.135,-.05)),(15,(-.02,.135,.05))],'head':[(5,(.02,-.02,.16)),(16,(.02,.03,-.12))],'gx':[(3,.35),(6,-.55),(16,-.20)],'gz':[(0,0.)]},visage=[(0,'neutre')],clins=(5.,20.))
