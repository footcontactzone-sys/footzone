import sys,types,numpy as np,cv2; sys.path[:0]=['/tmp/studio/3d','/tmp/rv/old','/tmp/mpw']; import persos as N, persos_avant as O
from sens import sens
def stub(M):
    s=types.SimpleNamespace(c=dict(bras='v2'),sk=np.array([.55,.25,.11]),hand={1:[],-1:[]},n='x',mskin=M.mat('sk',vcol=True),I=10); M.Char.mains(s) if hasattr(M,'Char') else None; return s
a,b=stub(O),stub(N)
def dess(v,F,c,az):
    un=lambda v:v/np.linalg.norm(v); Rz=np.array([[np.cos(az),np.sin(az),0],[-np.sin(az),np.cos(az),0],[0,0,1]]); P=(v@Rz.T)[F]; n=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; sh=.45+.55*np.clip(n@un(np.array([-.4,-.8,.5])),0,1); C=np.clip(c[F].mean(1)[:,:3]**(1/2.2)*sh[:,None],0,1)*255; S=420; im=np.full((2*S,2*S,3),238,np.uint8); xy=np.int32(np.round(np.stack([S+P[:,:,0]*600,S+(-P[:,:,2]-.42)*600],2)*16))
    for i in np.argsort(-P[:,:,1].mean(1)):
        if n[i,1]<0: cv2.fillConvexPoly(im,xy[i],C[i][::-1].tolist(),cv2.LINE_8,4)
    return cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA)
L=[]
for sd in(-1,1):
    for (n1,o1),(n2,o2) in zip(a.hand[sd],b.hand[sd]):
        v1,v2=N.getv(o1),N.getv(o2); print(sd,n1,n2,'écart',float(np.abs(v1-v2).max()) if v1.shape==v2.shape else ('forme changée',len(v1),len(v2)))
        for q,o in(('avant',o1),('apres',o2)) if n1=='relax' else (('inchangee',o1),):
            F=np.array([list(p.vertices) for p in o.data.polygons]); c=np.empty(len(o.data.vertices)*4,np.float32); o.data.color_attributes['Col'].data.foreach_get('color',c); c=c.reshape(-1,4); c[:,:3]*=1
            for nom,az in(('dos',np.pi),('paume',0.)): im=dess(N.getv(o),F,c,az); print('   ',q,n1,nom,'attendu','droite' if sd<0 else 'gauche','-> vu',[r[:3] for r in sens(im)]); cv2.putText(im,q+' '+n1+' '+nom,(8,20),0,.55,(0,0,200),1); L.append(im)
k=len(L)//2; cv2.imwrite('/tmp/rv/M4.jpg',np.vstack([np.hstack(L[:k]),np.hstack(L[k:])]))
