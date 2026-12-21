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
    v,f,n,_=measure.marching_cubes(d,0,spacing=(h,)*3); return (v+lo).astype(np.float32),f[:,::-1]
