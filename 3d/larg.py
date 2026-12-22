import numpy as np, persos as P
from sdf import *
x=np.linspace(0,.7,281); y=np.linspace(-.8,1.0,181)
def larg(f,z): X,Y=np.meshgrid(x,y,indexing='ij'); q=np.stack([X,Y,np.full_like(X,z)],-1).astype(np.float32); m=f(q)<0; m=m[:, :]; return 2*x[m.any(1)].max(), np.ptp(y[m[:3].any(0)])
def vieux(rc):
    def f(p):
        nk=su(cone(p,(0,.10,8.15),(0,.12,9.25),rc*1.03,rc),cone(p,(-.42,.05,8.12),(.42,.05,8.12),.15,.15),.22)
        for sd in(-1,1): nk=su(nk,cone(p,(sd*rc*.80,.12,9.0),(sd*.09,-.14,8.36),.055,.07),.07)
        return nk
    return f
for n,rc,b in(('mehdi',.292,.345),('rayan',.335,.362)):
    for z in(8.40,8.48,8.56,8.64,8.72): print(n,z,'avant %.3f / %.3f'%larg(vieux(rc),z),'après %.3f / %.3f'%larg(lambda q:P.cou_sdf(q,rc,b),z))
