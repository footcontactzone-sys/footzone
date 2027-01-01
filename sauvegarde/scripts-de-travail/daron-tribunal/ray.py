import mathutils
T_=.45; O=[]; G={}; [montre_(p,False) for p in PP.values()]; TR[:]=[0.,0.,0.]; c=p_jambes(); bpy.context.view_layer.update(); cam,to=A(*c['cam']),A(*c['to']); F_=(to-cam)/np.linalg.norm(to-cam); R_=np.cross(F_,[0,0,1.]); R_/=np.linalg.norm(R_); U_=np.cross(R_,F_); fo=c['lens']/24*1920; dg=bpy.context.evaluated_depsgraph_get()
from collections import Counter
for (x0,x1,y0,y1) in((335,375,1450,1510),(330,350,1550,1575),(300,380,1390,1450)):
    C_=Counter()
    for px in range(x0,x1,2):
        for py in range(y0,y1,2):
            d=F_+R_*((px-540)/fo)-U_*((py-960)/fo); d/=np.linalg.norm(d); o=cam.copy(); 
            for _ in range(8):
                ok,loc,n,i,ob,m=bpy.context.scene.ray_cast(dg,mathutils.Vector(o),mathutils.Vector(d))
                if not ok: break
                if not ob.hide_render: C_[ob.name]+=1; break
                o=np.array(loc)+d*.002
    print('RAY',C_.most_common(8),flush=True)
