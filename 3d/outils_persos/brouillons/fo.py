import sys; D='/home/claude/footzone/3d'; sys.path[:0]=[D+'/scenes',D+'/persos/groupe5',D+'/persos/groupe4',D+'/persos/groupe3',D+'/persos/groupe2',D+'/decors',D+'/objets',D]
Q=sys.argv[1:]; sys.argv=['x','bus','/tmp/x.jpg','0']; import recruteur1 as R1; from recruteur1 import *; import cv2,parle; from post import load
s=scene(6); o=[]
for c in Q:
    p=perso(c,1)
    for sd in(-1,1):
        for n,h in p.hand[sd]: h.hide_render=True
    for ya in(0.,.75):
        r=[]
        for n,g in ([(k,dict(parle.FORMES[k],lie=1.)) for k in('E','O','A','OU')] if ya else [('%.3f'%m,dict(parle.FORMES['E'],mo=m,jaw=.0,lie=1.)) for m in(0.,.013,.025,.04)]):
            f=dict(p.expr('neutre'),**g); p.pose(dict(loc=(0,0,0),yaw=ya,face=f)); bpy.context.view_layer.update(); q=(np.array(p.HD)@A(0,-.4,-.62,1))[:3]; s.camera(tuple(q+A(0,-9,.1)),tuple(q),330); s.lights((0,0,7),(0,1),.9); s.render('/tmp/mst.exr',420,420); a=load('/tmp/mst.exr'); im=np.uint8(255*np.clip(a['Combined'][...,:3]*.9,0,1)**.45)[...,::-1].copy(); cv2.putText(im,n,(6,24),0,.7,(0,255,255),2); r.append(im)
        o.append(np.hstack(r))
    p.visible(False) if hasattr(p,'visible') else 0
    p.pose(dict(loc=(0,-900,0),yaw=0.,face=p.expr('neutre')))
cv2.imwrite('/tmp/a.png',np.vstack(o))
