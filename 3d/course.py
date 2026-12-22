"""pose de course de profil (foulée), Mehdi et Rayan"""
import sys,pickle
from scene import *
def foulee(ph=0.):
    """grande foulée, relevée sur la course de profil de la vidéo : genou avant haut, jambe arrière qui pousse, bras opposés pliés"""
    return dict(hip=(0,0,.10),hipr=(.20,0,.16),chest=(.12,0,-.34),head=(-.26,0,.16),
        footl=(-.42,-2.05,1.55,-.18,0),kneel=(-.02,-1,.35),footr=(.42,2.75,1.95,1.25,0),kneer=(.05,-1,-.35),toer=-.35,
        handl=(-.25,.80,-2.38),elbl=(-.12,1,0),handr=(.05,-1.75,-.62),elbr=(.55,.55,-1),handdl=(0,-.75,-.75),handdr=(0,-.70,.75),mainl='poing',mainr='poing')
if __name__=='__main__':
    s=Scene(14)
    for C,D,x in((s.M,s.R,'mehdi'),(s.R,s.M,'rayan')):
        C.visible(1); D.visible(0); C.pose(dict(foulee(),loc=(0,0,0),yaw=-math.pi/2,face=EXPR['concentration'])); s.ball((-3.3,-.1,.64),(.6,0,.3)); s.camera((-.2,-25,4.2),(-.35,0,5.0),44); s.lights((0,0,6),(0,1),.80)
        n='course_'+x; c=s.render('/home/claude/w/3d/tt/%s.exr'%n); c.update(focus=25,petit=1.); pickle.dump(c,open('tt/%s.pkl'%n,'wb')); print('R',n)
