import sys,types,numpy as np,cv2; sys.path[:0]=['/tmp/studio/3d','/tmp/rv/old','/tmp/mpw']; import persos as N, persos_avant as O
from sens import sens
def stub(M): s=types.SimpleNamespace(c=dict(bras='v2'),sk=np.array([.55,.25,.11]),hand={1:[],-1:[]},n='x',mskin=M.mat('sk',vcol=True),I=10); M.Char.mains(s) if hasattr(M,'Char') else M.Perso.mains(s); return s
a,b=stub(O),stub(N); un=lambda v:v/np.linalg.norm(v)
def dess(v,F,c,az,el=0.,S=420):
    Rz=np.array([[np.cos(az),np.sin(az),0],[-np.sin(az),np.cos(az),0],[0,0,1]]); Rx=np.array([[1,0,0],[0,np.cos(el),np.sin(el)],[0,-np.sin(el),np.cos(el)]]); m=v.mean(0); P=((v-m)@Rz.T@Rx.T)[F]; n=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; sh=.45+.55*np.clip(n@un(np.array([-.4,-.8,.5])),0,1); C=np.clip(np.clip(c[F].mean(1)[:,:3],0,1)**(1/2.2)*sh[:,None],0,1)*255; k=640/max(np.ptp(v,axis=0)); im=np.full((2*S,2*S,3),238,np.uint8); xy=np.int32(np.round(np.stack([S+P[:,:,0]*k,S-P[:,:,2]*k],2)*16))
    for i in np.argsort(-P[:,:,1].mean(1)):
        if n[i,1]<0: cv2.fillConvexPoly(im,xy[i],C[i][::-1].tolist(),cv2.LINE_8,4)
    return cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA)
def geo(o): F=np.array([list(p.vertices) for p in o.data.polygons]); c=np.empty(len(o.data.vertices)*4,np.float32); o.data.color_attributes['Col'].data.foreach_get('color',c); return N.getv(o).astype(float),F,c.reshape(-1,4)[:,:3]
if __name__=='__main__':
    L=[]; get=lambda s,sd,n:[o for m,o in s.hand[sd] if m==n][0]
    for n in('ouverte','poing','demi','relax'):
        for sd in(-1,1): v1,v2=N.getv(get(a,sd,n)),N.getv(get(b,sd if n=='relax' else -sd,n)); print(n,'forme inchangée : écart',float(np.abs(v1-v2).max()))
    AZ=[0,.5,-.5,np.pi/2,-np.pi/2,np.pi,np.pi+.5,np.pi-.5]
    def bilan(nom,v,F,c,att,rot=False):
        ok=ko=0; w=[]
        for az in AZ:
            for el in(-.35,0,.35):
                im=dess(v,F,c,az,el); im=cv2.rotate(im,cv2.ROTATE_180) if rot else im
                for r in sens(im)[:1]: d=abs(r[2]-.5)*2; ok+=r[1]==att; ko+=r[1]!=att; w.append((r[2]-.5)*(1 if att=='droite' else -1))
        print('%-28s attendu %-7s reconnue %2d fois sur %2d vues, note moyenne %+.2f'%(nom,att,ok,ok+ko,2*np.mean(w) if w else 0)); return ok,ko
    for q,s in(('avant',a),('après',b)):
        for n in('ouverte','demi','poing','relax'):
            for sd in(-1,1): bilan(q+' '+n,*geo(get(s,sd,n)),'droite' if sd<0 else 'gauche')
    sys.path.insert(0,'/tmp/studio/3d/objets'); from telephone import Telephone; t=Telephone(N); t.main(bras=False)
    o=t.O[-1]; o=[q for q in t.O if q.name.startswith('mainp')][0]; v,F,c=geo(o); k=(v[:,2]>-.75); g=np.where(k[F].all(1))[0]
    ix=-np.ones(len(v),int); ix[k]=np.arange(k.sum()); bilan('téléphone (main gauche)',v[k],ix[F[g]],c[k],'gauche'); cv2.imwrite('/tmp/rv/T1.jpg',np.hstack([dess(v[k],ix[F[g]],c[k],az) for az in(0,.6,-.6,np.pi)]))
    cv2.imwrite('/tmp/rv/T2.jpg',np.vstack([np.hstack([dess(*geo(get(s,1,n)),az) for n in('ouverte','demi','poing') for az in(0,np.pi)]) for s in(a,b)]))
