import sys,time,pickle
from shots import *
s=Show(); 
for t in map(float,sys.argv[1].split(',')):
    a=time.time(); c=s.set(t); s.render('/tmp/p_%.2f.exr'%t,int(sys.argv[2]),int(sys.argv[2])*16//9); c['VP']=s.VP; c['cam']=np.array(s.cam.matrix_world); c['ball']=s.bp; c['lens']=s.cam.data.lens; pickle.dump(c,open('/tmp/p_%.2f.pkl'%t,'wb')); print('R',t,round(time.time()-a,1),flush=True)
