"""IL ATTEND SUR LE CÔTÉ : bras croisés, il change d'appui d'une jambe sur l'autre. Les pieds restent posés. 24 images."""
CROISES=dict(handl=(1.16,-1.36,-1.30),elbl=(-1,.05,-.6),handdl=(1,-.05,.05),handxl=(0,1,.1),mainl='relax',handr=(-1.22,-1.08,-1.56),elbr=(1,.05,-.6),handdr=(-1,-.05,.10),handxr=(0,1,.1),mainr='relax')
def clip(duree=24): return dict(duree=duree,pose=dict(CROISES,footl=(-.72,.04,0,0,-.28),footr=(.72,-.06,0,0,.30)),
    pistes={'hip':[(4,(-.30,.0,-.09)),(9,(.02,.0,-.02)),(14,(.30,.0,-.09)),(24,(.30,.0,-.09))],'hipr':[(4,(0,.075,.03)),(14,(0,-.075,-.03))],'chest':[(4.5,(-.02,-.085,-.03)),(15,(-.02,.085,.03))],'head':[(5,(.02,-.02,.16)),(16,(.02,.03,-.12))],'gx':[(3,.35),(6,-.55),(16,-.20)],'gz':[(0,0.)]},visage=[(0,'neutre')],clins=(5.,20.))
