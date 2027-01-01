import sys,os; D3='/tmp/studio/3d'; os.chdir(D3+'/persos/groupe3'); sys.path[:0]=[D3+'/persos/groupe3',D3+'/persos/groupe2',D3+'/persos',D3]; AR=sys.argv[1:]; sys.argv=['x']
import numpy as np; unit=lambda v:v/np.linalg.norm(v)
exec(open(D3+'/planche_epaules.py').read().split("if __name__")[0].replace("AR=sys.argv[1:]","_a=0").replace('os.path.abspath(__file__)',"'/tmp/studio/3d/planche_epaules.py'"))
import bpy,time,importlib,bras
def rapide(p,y,L=520,z0=8.9,ech=62.,sans=()):
    """aperçu d'argile très rapide (peintre)"""
    dg=bpy.context.evaluated_depsgraph_get(); P_,C_=[],[]; k=getattr(p,'k',1.)
    for o in p.tout():
        if o.type!='MESH' or o.hide_render: continue
        e=o.evaluated_get(dg); m=e.to_mesh(); n=len(m.polygons)
        if not n: e.to_mesh_clear(); continue
        v=np.empty(3*len(m.vertices),np.float32); m.vertices.foreach_get('co',v); W=np.array(o.matrix_world); v=v.reshape(-1,3)@W[:3,:3].T+W[:3,3]
        ls=np.empty(n,np.int32); m.polygons.foreach_get('loop_start',ls); lt=np.empty(n,np.int32); m.polygons.foreach_get('loop_total',lt); vi=np.empty(len(m.loops),np.int32); m.loops.foreach_get('vertex_index',vi); q=lt>=4; F=np.c_[vi[ls],vi[ls+1],vi[ls+2],np.where(q,vi[np.minimum(ls+3,len(vi)-1)],vi[ls+2])]
        col=(90,190,90) if 'top' in o.name else (120,150,215) if any(a in o.name for a in('bras','tete','cou','visage')) else (170,170,170); P_.append(v[F]); C_.append(np.tile(col,(n,1))); e.to_mesh_clear()
    P=np.concatenate(P_)/k; C=np.concatenate(C_).astype(float); N=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; s_=np.where(N[:,1]>0,-1,1)[:,None]; N=N*s_; sh=.35+.65*np.clip(N@unit(A(-.45,-.75,.55)),0,1); im=np.full((L,L,3),235,np.uint8); o=np.argsort(-P[:,:,1].mean(1)); xy=np.stack([L/2+P[:,:,0]*ech*L/520,L/2-(P[:,:,2]-z0)*ech*L/520],2); xy=np.round(xy*16).astype(np.int32); c=np.clip(C*sh[:,None]*1.15,0,255)
    ok=(P[:,:,2].min(1)>4.2)
    for i in o:
        if ok[i]: cv2.fillConvexPoly(im,xy[i],c[i].tolist(),cv2.LINE_8,4)
    return im
def planche(p,noms=('un','salue','deux','tete','cote'),vues=('face','q','dos'),L=420): 
    R=[]
    for v in vues:
        r=[]
        for n in noms: p.pose(dict(POSES[n],loc=(0,0,0),yaw=VUES[v],face=p.expr('neutre'))); r.append(rapide(p,0,L))
        R.append(np.hstack(r))
    return np.vstack(R)
