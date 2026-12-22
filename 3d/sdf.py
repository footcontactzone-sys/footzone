import numpy as np
from skimage import measure
def grid(lo,hi,h):
    ax=[np.arange(l,u+h,h,dtype=np.float32) for l,u in zip(lo,hi)]
    return np.stack(np.meshgrid(*ax,indexing='ij'),-1),np.array(lo,np.float32),h
def ell(p,c,r):
    q=(p-np.float32(c)); r=np.float32(r); k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/(r*r),axis=-1)
    return k0*(k0-1)/np.maximum(k1,1e-5)
def cone(p,a,b,ra,rb):
    a=np.float32(a);b=np.float32(b);ba=b-a;pa=p-a;h=np.clip((pa@ba)/(ba@ba),0,1)
    return np.linalg.norm(pa-h[...,None]*ba,axis=-1)-(ra+(rb-ra)*h)
def box(p,c,b,r):
    q=np.abs(p-np.float32(c))-(np.float32(b)-r); return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def su(a,b,k):
    h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def ss(a,b,k): return -su(-a,b,k)   # a moins b
def mesh(d,lo,h):
    """maillage régulier (surface nets) : quads homogènes, sans triangles écrasés -> déformation propre"""
    d=np.pad(np.asarray(d,np.float32),1,constant_values=9.); s=d<0; C=[]; n=np.zeros(tuple(q-1 for q in d.shape),np.int32); acc=np.zeros(n.shape+(3,),np.float32); off=[(a,b,c) for a in(0,1) for b in(0,1) for c in(0,1)]
    sl=lambda o:tuple(slice(o[i],d.shape[i]-1+o[i]) for i in range(3))
    for a in off:
        for ax in range(3):
            if a[ax]: continue
            b=list(a); b[ax]=1; A_,B_=d[sl(a)],d[sl(b)]; m=(A_<0)!=(B_<0); t=np.zeros_like(A_); t[m]=A_[m]/(A_[m]-B_[m])
            for k in range(3): acc[...,k]+=np.where(m,a[k]+(t if k==ax else 0),0)
            n+=m
    idx=np.full(n.shape,-1,np.int64); on=n>0; idx[on]=np.arange(on.sum()); v=acc[on]/n[on][:,None]+np.argwhere(on); F=[]
    for ax in range(3):
        u,w=(ax+1)%3,(ax+2)%3; I=[slice(1,-1)]*3; I[ax]=slice(0,-1); J=list(I); J[ax]=slice(1,None); a=s[tuple(I)]; b=s[tuple(J)]; P=np.argwhere(a!=b); P[:,u]+=1; P[:,w]+=1; g=a[a!=b]
        def c(du,dw): q=P.copy(); q[:,u]-=du; q[:,w]-=dw; return idx[q[:,0],q[:,1],q[:,2]]
        f=np.stack([c(1,1),c(0,1),c(0,0),c(1,0)],1); f[~g]=f[~g][:,::-1]; F.append(f)
    return ((v-1)*h+np.asarray(lo)).astype(np.float32),np.vstack(F)
