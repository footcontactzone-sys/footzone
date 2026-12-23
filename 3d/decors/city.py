"""City vide et city blindé, même terrain et même cadrage : python3 city.py vide|blinde SORTIE.jpg [div]. Placement du match : match.py"""
from outils import *; import math
PJ=[(-21,61.5,31),(21,61.5,31),(-40,-58,35),(40,-58,35)]
def projecteurs(s,f=1.):
    """les quatre mâts éclairent vraiment la pelouse"""
    for x,y,z in PJ[:2]:
        tube([([(x,y,0),(x,y,z)],.32)],1,B.mat('matp','#26304f'),'mat',95,1); boxo('proj',(x,y,z+.9),(6.4,.5,3.2),B.mat('cadre','#1b2340'),95)
        for i in range(3):
            for j in(0,1): boxo('proj',(x-2.+2*i,y-.4,z+.2+1.4*j),(1.6,.5,1.1),B.mat('pjl','#fff6dc',emit=12),96)
    for x,y,z in PJ:
        l=bpy.data.lights.new('spot','SPOT'); l.energy=115000*f; l.color=(1,.95,.80); l.spot_size=1.0; l.spot_blend=.6; l.shadow_soft_size=1.2; o=bpy.data.objects.new('spot',l); bpy.context.scene.collection.objects.link(o); env.aim(o,(x*.97,y*.97,z-1),(x*.20,y*.24+2,0)); o.visible_camera=False
CADRE=((-1.,-88.,34.),(-.6,4.,-.7),30)                                          # le même pour le city vide et le city blindé : on passe de l'un à l'autre au montage
HALOS=[((x,y-1,z+.9),15,.95,'#fff3cf') for x,y,z in PJ[:2]]+[((x,y,17.8),6,.55,'#ffd98a') for x,y in((-24,66),(22,66),(50,64),(-52,64))]
def coupe_devant(s):
    """la caméra est au-dessus et derrière le but de devant : on enlève ce qui passerait devant elle (but et filet, grillage, arbres et mâts de ce côté-là)"""
    for o in(*s.E.goal,s.E.net): o.hide_render=True
    for o in list(bpy.data.objects):
        n=o.name.split('.')[0]
        if n=='grille' and all(v.co.y<-59 for v in o.data.vertices): bpy.data.objects.remove(o)
        elif n in('pot','tr','mat') and o.type=='CURVE' and all(q.co.y<-57 for w in o.data.splines for q in w.points): bpy.data.objects.remove(o)
        elif n in('feuil','proj','snack','ens','vit','store') and o.type=='MESH' and max(v.co.y for v in o.data.vertices)<-55: bpy.data.objects.remove(o)
def lumiere(s):
    coupe_devant(s); rue(s); o=env.light('devant',(0,-80,34),(0,-50,3),26000,(1,.92,.78),20); o.visible_camera=False
    o=env.light('attente',(4,40,17),(4,57,5),7000,(1,.90,.74),16); o.visible_camera=False; c=bpy.data.collections.new('sans_attente'); o.light_linking.receiver_collection=c   # éclaire ceux qui attendent, pas le grillage (il deviendrait blanc)
    for q in bpy.data.objects:
        if q.name.split('.')[0] in('grille','pot'): c.objects.link(q)
    for q in c.collection_objects: q.light_linking.link_state='EXCLUDE'
    projecteurs(s,1.15); s.sun.data.energy*=.25; s.sun2.data.energy*=.25; bpy.data.worlds['w'].node_tree.nodes['Background'].inputs[1].default_value=.60; s.lights((0,-20,4),(0,1),.10)
if __name__=='__main__':
    quoi,out=sys.argv[1:3]; div=int(sys.argv[3]) if len(sys.argv)>3 else 2
    if quoi=='vide': s=scene(20); lumiere(s); s.ball((-.3,4.7,.64),(.4,.2,.6)); rendre(s,out,*CADRE,petit=.8,mince=70,halos=HALOS,div=div)
    else: import match; match.rendu(out,div)
