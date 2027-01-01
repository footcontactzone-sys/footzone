import sys; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']; from voir2 import *; import pickle
s=scene(4); s.camera((0,-37,16.),(0,0,6.75),55.5); pickle.dump(s.render('/tmp/x.exr',26,15),open('/tmp/g12.exr.pkl','wb'))
