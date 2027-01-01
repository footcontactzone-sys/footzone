import sys,os; I='/home/claude/footzone/3d/decors'; sys.path[:0]=[I]; os.chdir(I); sys.argv=['x','none']
from match22 import *; import itertools
s=scene(1); p=perso('ibrahim',1); B0=base(yaw=0,loc=(0,0,0),chest=(-.03,0,0),elbr=(1,.15,-.45),elbl=(-1,.15,-.45),handdr=(-1,-.05,.10),handdl=(1,-.05,.15),face=p.expr('neutre'))
for a,b,zr,zl in itertools.product((-.80,-.95,-1.1),(-.95,-1.1,-1.25),(-1.42,-1.6),(-1.22,-1.05)):
    if b>a-.05: continue
    P=dict(B0,handr=(-.42,a,zr),handl=(.46,b,zl)); p.pose(P); r=VC.soi(VC.capture(p)); print(a,b,zr,zl,[(q[0][5:7]+q[1][:3],round(q[3],1)) for q in r],flush=True)
    if not r: break
