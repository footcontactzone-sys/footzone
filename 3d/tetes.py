"""python3 tetes.py avant|apres [vues] : têtes face / trois quarts / profil + effort"""
import sys,pickle,os
if sys.argv[1]=='avant': import persos_avant; sys.modules['persos']=persos_avant
if sys.argv[1]=='v2': import persos_v2; sys.modules['persos']=persos_v2
from scene import *
T=sys.argv[1]; Q=sys.argv[2] if len(sys.argv)>2 else 'FED'; os.makedirs('tt',exist_ok=True); s=Scene(14); s.ball((0,-900,0))
def save(n,c,foc,petit=0.): c.update(focus=foc,petit=petit); pickle.dump(c,open('tt/%s.pkl'%n,'wb')); print('R',n,flush=True)
for C,D in((s.M,s.R),(s.R,s.M)):
    C.visible(1); D.visible(0)
    if 'F' in Q:
        for v,y in(('face',0),('34',-.78),('profil',-math.pi/2),('dos',math.pi)):
            n='%s_%s_%s'%(T,C.n,v); C.pose(dict(loc=(0,0,0),yaw=y,face=EXPR['neutre'])); s.camera((0,-7.6,9.36),(0,0,9.42),27); s.lights((0,0,9),(0,1),.62); save(n,s.render('/home/claude/w/3d/tt/%s.exr'%n,bord=(.23,.77,.31,.69)),7.6)
    if 'E' in Q:
        n='%s_%s_effort'%(T,C.n); C.pose(dict(loc=(0,0,0),yaw=-.22,chest=(.04,0,0),head=(.10,.05,0),face=EXPR['effort'])); s.camera((0,-7.2,9.30),(0,0,9.42),41); s.lights((0,0,9),(0,1),.62); save(n,s.render('/home/claude/w/3d/tt/%s.exr'%n,bord=(0,1,.23,.77)),7.2)
    if 'D' in Q and C.c['type']!='sweat':
        n='%s_dos'%T; C.pose(dict(loc=(0,0,0),yaw=math.pi)); s.camera((0,-7.6,9.0),(0,0,8.4),33); s.lights((0,0,9),(0,1),.62); save(n,s.render('/home/claude/w/3d/tt/%s.exr'%n,bord=(.23,.77,.31,.69)),7.6)
