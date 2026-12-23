"""City blindé et city vide sous les projecteurs : python3 city.py vide|blinde SORTIE.jpg [div]"""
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
if __name__=='__main__':
    quoi,out=sys.argv[1:3]; div=int(sys.argv[3]) if len(sys.argv)>3 else 2; s=scene(20); rue(s); H=[((x,y-1,z+.9),15,.95,'#fff3cf') for x,y,z in PJ[:2]]+[((x,y,17.8),6,.55,'#ffd98a') for x,y in((-24,66),(22,66),(50,64),(-52,64))]
    if quoi=='vide':
        projecteurs(s,1.15); s.sun.data.energy*=.25; s.sun2.data.energy*=.25; bpy.data.worlds['w'].node_tree.nodes['Background'].inputs[1].default_value=.60; s.ball((2.2,-24,.64),(.5,0,.4)); s.lights((0,-20,4),(0,1),.10); rendre(s,out,(-3.5,-45.5,6.2),(1.5,20,11.5),25,focus=34,petit=.8,halos=H,div=div)
    else:
        projecteurs(s,.75); from course2 import Coureur
        E=[]                                                                       # (perso, x, y, cap, instant de course ou pose debout, expression)
        JOUE=[('karim',-7.5,-19,2.5,2.,'enerve'),('ines',4.5,-14,-.5,9.,'determinee'),('jordan',-12,-5,.9,5.,'joie'),('yanis',9,-3,2.9,3.,'effort'),('moussa',-2,0,.2,11.,'enerve'),('lucas',14.5,6,-1.6,7.,'surprise'),('ancien',-9.5,11,-2.2,1.,'joie'),('enzo',5,14,1.4,6.,'effort'),('rayan',-16,21,1.2,8.,'concentration'),('theo',1,25,3.0,4.,'surprise'),('mehdi',11.5,25,-2.6,10.,'joie')]
        COPIE=[('karim',17,-9,-2.2,6.,.55),('ines',-10,33,2.0,3.,.35),('jordan',18,36,2.6,9.,.6),('yanis',-3,38,-.6,7.,.45),('lucas',-17.5,1,2.2,10.,.70),('enzo',9,41,.6,2.,.55),('rayan',-15,42,2.9,5.,.45),('ancien',19,17,1.9,8.,.4),('mehdi',4,5,-1.7,1.,.6)]
        FILE=[('kevin',-4.6,-34.5,2.85,'blase',None),('theo',.2,-33.2,3.3,'enerve',.35),('yanis',5.6,-34.2,3.4,'blase',.7),('moussa',10.6,-29,-2.5,'mur',.6),('ancien',-10.8,-29.5,2.6,'enerve',.62)]          # ceux qui attendent leur tour, de dos au premier plan
        num={}; seuils={}; fait={}
        def fige(p,teinte):
            for o in p.tout():
                if o.hide_render: continue
                c=o.copy(); c.data=o.data.copy(); bpy.context.scene.collection.objects.link(c)
                if o.name.split('.')[0].endswith(('top','bas','col')) and teinte is not None:
                    for i,m in enumerate(c.data.materials):
                        m=m.copy(); c.data.materials[i]=m; nt=m.node_tree; b=nt.nodes.get('Principled BSDF'); e=b.inputs['Base Color']; h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value=teinte
                        if e.links: nt.links.new(e.links[0].from_socket,h.inputs['Color'])
                        else: h.inputs['Color'].default_value=e.default_value
                        nt.links.new(h.outputs[0],e)
        L=[(*q,None) for q in JOUE]+COPIE; noms=[]
        for q in JOUE+[FILE[0]]: noms.append(q[0])
        for i,c in enumerate(noms):
            k=i%8+1; p=perso(c,k); p.k=getattr(p,'k',1.); seuils[k]=max(seuils.get(k,0),encre(c)); R=Coureur(p,c)
            def court(x,y,cap,t,e): q=R.P(1.+t); z=q['loc'][2]; q=dict(q,loc=(x,y,z),yaw=cap,face=p.expr(e if e in B.EXPR or c=='ines' else 'neutre')); q.pop('lag',None); p.pose(q)
            def debout(x,y,cap,e): p.pose(attrape(p,dict(dict(handl=(-.30,-.28,-2.15),elbl=(-1,.55,-.1),handr=(.30,-.28,-2.15),elbr=(1,.55,-.1),mainl='poing',mainr='poing',footl=(-.72,.06,0,0,-.22),footr=(.72,.06,0,0,.22)),**p.c.get('pose0',{}),loc=(x,y,0),yaw=cap,face=p.expr(e if e in B.EXPR else 'neutre'))))
            for a in [a for a in COPIE if a[0]==c]: court(a[1],a[2],a[3],a[4],'neutre' if c!='ines' else 'determinee'); fige(p,a[5])
            for a in [a for a in FILE if a[0]==c and a[5] is not None]: debout(*a[1:5]); fige(p,a[5])
            a=next((a for a in JOUE if a[0]==c),None)
            if a: court(*a[1:6])
            else: debout(*FILE[0][1:5])
            print(c,flush=True)
        s.ball((-2.6,-19.5,1.6),(.3,0,.8)); s.lights((0,-15,8),(0,1),1.3); s.key.data.size=9
        rendre(s,out,(-1.5,-58,19.5),(.8,2,5.0),23,seuils=seuils,focus=46,petit=.6,halos=H,div=div)
