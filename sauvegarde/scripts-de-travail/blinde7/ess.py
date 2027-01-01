import pickle,os,sys,numpy as np
c=pickle.load(open('/tmp/b7/at/k_gele_000.pkl','rb')); R=c['cam'][:3,:3]
G=dict(bi=.20,bo=.02,ba=-.42,mw=.265,grin=.75,fro=.5,ll=.02)
V=dict(a=(-.70,.50,.78),b=(-.95,.45,.25),c=(-.85,.60,.40))
for f in os.listdir('/tmp/b7/t2'): os.remove('/tmp/b7/t2/'+f)
for k,l in V.items():
    P=[dict(q,peau='',capuche=True,face=dict(q['face'],**G)) for q in c['persos']]
    q=dict(c,lumiere=tuple(l[0]*R[:,0]+l[1]*R[:,2]+np.array([0,0,l[2]])),encrage=dict(scene='nuit'),persos=P,trames=1.); n='%s_000'%k; pickle.dump(q,open('/tmp/b7/t2/%s.pkl'%n,'wb'))
    os.symlink('/tmp/b7/at/k_gele_000.npz','/tmp/b7/t2/'+n+'.npz'); os.symlink('/tmp/b7/at/k_gele_base.exr','/tmp/b7/t2/%s_base.exr'%k)
open('/tmp/b7/t2/FINI','w')
