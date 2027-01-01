# essai moustaches : tete seule, plusieurs bouches ; python3 mst.py daron SORTIE
import sys; Q=sys.argv[1]; O_=sys.argv[2]
D='/home/claude/footzone/3d'; sys.path[:0]=[D+'/scenes',D+'/persos/groupe5',D+'/persos/groupe4',D+'/persos/groupe3',D+'/persos/groupe2',D+'/decors',D+'/objets',D]
sys.argv=['x','bus','/tmp/x.jpg','0']; import recruteur1 as R1; from recruteur1 import *; import importlib,cv2,expressions
s=scene(6); p=perso(Q,1); M=importlib.import_module(Q); from post import load
L=['neutre','content','surprise',R1.CRI,R1.EFF,getattr(M,'AIE',R1.RI)]; o=[]
for sd in(-1,1):
    for n,h in p.hand[sd]: h.hide_render=True
for ya,pi in((0.,0.),(-.1,.56)):
    r=[]
    for e in L:
        f=dict(p.expr(e)); p.pose(dict(loc=(0,0,0),yaw=ya,chest=(pi*.6,0,0),head=(pi*.4,0,0),face=f)); bpy.context.view_layer.update(); c=(np.array(p.HD)@A(0,-.2,-.35,1))[:3]; s.camera(tuple(c+A(0,-9,.2-.9*(pi>0))),tuple(c),110); s.lights((0,0,7),(0,1),.9); s.render('/tmp/mst.exr',400,400); q=load('/tmp/mst.exr'); al=np.clip(q['Diffuse Color'][...,:3]+q['Emission'][...,:3],0,1); im=np.clip(q['Combined'][...,:3]*.9,0,1)**.45; r.append(np.uint8(im*255)[...,::-1])
    o.append(np.hstack(r))
cv2.imwrite(O_,np.vstack(o))
