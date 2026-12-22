"""têtes de contrôle, vues au choix"""
import sys,pickle
from scene import *
s=Scene(14); s.ball((0,-900,0)); Y=dict(face=0,q=-.78,profil=-math.pi/2,dos=math.pi,qd=-2.35)
for q in sys.argv[1:]:
    c_,v=q.split(':'); C,D=(s.M,s.R) if c_=='m' else (s.R,s.M); C.visible(1); D.visible(0); C.pose(dict(loc=(0,0,0),yaw=Y[v],face=EXPR['neutre'])); s.camera((0,-7.6,9.36),(0,0,9.42),27); s.lights((0,0,9),(0,1),.62)
    n='apres_%s_%s'%(C.n,v); c=s.render('/home/claude/w/3d/tt/%s.exr'%n,bord=(.23,.77,.31,.69)); c.update(focus=7.6,petit=0.); pickle.dump(c,open('tt/%s.pkl'%n,'wb'))
import cv2; from voirt import *
cv2.imwrite('/tmp/t.jpg',np.hstack([im('apres_%s_%s'%('mehdi' if q[0]=='m' else 'rayan',q[2:]))[640:1280,270:810] for q in sys.argv[1:]]))
