import pickle,os,numpy as np
c=pickle.load(open('/tmp/b7/st/b_gardien_000.pkl','rb')); R=c['cam'][:3,:3]
V=dict(a=dict(l=-.45*R[:,0]+1.0*R[:,2]+np.array([0,0,.25]),s='nuit'),b=dict(l=-.30*R[:,0]+1.2*R[:,2]+np.array([0,0,.15]),s='calme'))
for k,v in V.items():
    q=dict(c,lumiere=tuple(v['l']),encrage=dict(scene=v['s'],peau='simple')); n='%s_000'%k; pickle.dump(q,open('/tmp/b7/t/%s.pkl'%n,'wb'))
    for a,b in((n+'.npz','b_gardien_000.npz'),('%s_base.exr'%k,'b_gardien_base.exr')):
        p='/tmp/b7/t/'+a; os.path.lexists(p) and os.remove(p); os.symlink('/tmp/b7/at/'+b,p)
