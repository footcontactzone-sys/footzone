import sys,pickle,os
from scene import *
os.makedirs('pl',exist_ok=True); s=Scene(14); q=sys.argv[1]
def save(n,c,foc): c.update(focus=foc,petit=1. if n[0] in 'AB' else 0.); pickle.dump(c,open('pl/%s.pkl'%n,'wb')); print('R',n,flush=True)
if 'A' in q:
    s.M.pose(dict(loc=(-2.0,.2,0),yaw=.34,hip=(-.16,.10,-.10),hipr=(0,-.05,.10),chest=(-.03,.09,-.14),head=(.02,-.05,-.22),face=EXPR['provocation'],handl=(-.52,-.05,-3.15),handr=(.10,-.32,-1.95),elbr=(1,.55,-.1),mainr='poing',handdr=(-.3,-.6,-.5),handxr=(0,-1,-.4),footl=(-.55,.12,0,0,-.22),footr=(.42,-1.55,1.20,-.22,.10)))
    s.R.pose(dict(loc=(2.0,.9,0),yaw=-.30,hip=(.10,0,-.16),hipr=(.03,.03,-.06),chest=(.02,-.05,.10),head=(.05,.03,.14),face=EXPR['concentration'],handl=(-.95,-.35,-2.95),handr=(.95,-.35,-2.95),elbl=(-1,.6,0),elbr=(1,.6,0),mainl='ouverte',mainr='ouverte',footl=(-.72,-.10,0,0,-.24),footr=(.74,.15,0,0,.30),kneel=(-.02,-1,0),kneer=(.02,-1,0)))
    b=s.M.world['a',1]; s.ball((b[0]-.10,b[1]-.42,.64),(.4,0,.7)); s.camera((.25,-31,3.4),(.05,0,5.15),46); s.lights((0,0,6),(0,1),.80); save('A',s.render('/home/claude/w/3d/pl/A.exr'),31)
if 'B' in q:
    G=set(s.M.tout()+s.R.tout()); cache=[o for o in bpy.data.objects if o.type in('MESH','CURVE') and o not in G]
    for o in cache: o.hide_render=True
    s.ball((0,-900,0))
    for C,D in((s.M,s.R),(s.R,s.M)):
        C.visible(1); D.visible(0)
        for i,y in enumerate((0,-.75,-math.pi/2,math.pi)):
            C.pose(dict(loc=(0,0,0),yaw=y,face=EXPR['neutre'])); s.camera((0,-60,5.1),(0,0,5.1),113); s.lights((0,0,6),(0,1),.8); save('B%s%d'%(C.n,i),s.render('/home/claude/w/3d/pl/B%s%d.exr'%(C.n,i),bord=(.18,.82,0,1)),60)
if 'C' in q:
    for o in (cache if 'B' in q else ()): o.hide_render=False
    s.ball((0,-900,0))
    for C,D,x in((s.M,s.R,1),(s.R,s.M,-1)):
        C.visible(1); D.visible(0)
        for e,h in(('effort',(.10,.06,0)),('provocation',(-.12,-.10,0)),('surprise',(-.04,0,0))):
            C.pose(dict(loc=(0,0,0),yaw=.0,chest=(.04,0,.10*x),head=(h[0],h[1]*x,.10*x),face=EXPR[e])); s.camera((.9*x,-7.2,9.40),(0,0,9.50),35.5); s.lights((0,0,9),(0,1),.62,x); save('C%s_%s'%(C.n,e),s.render('/home/claude/w/3d/pl/C%s_%s.exr'%(C.n,e),bord=(.23,.77,.31,.69)),7.2)
