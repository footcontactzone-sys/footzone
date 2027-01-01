exec(open('/tmp/rv/ap.py').read()); from scipy.spatial import cKDTree; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as CCo
s=scene(4)
for c in ('mehdi','aminata'):
    p=perso(c); p.pose(dict(face={})); q=next(q for q in p.skinned if q['o'].name.split('.')[0].endswith('top')); R=q['repos_']; o=q['o']; ed=np.empty(len(o.data.edges)*2,np.int32); o.data.edges.foreach_get('vertices',ed); i,j=ed[::2],ed[1::2]; n=len(R); k,l=CCo(coo_matrix((np.ones(len(i)),(i,j)),(n,n)),directed=False); d,ix=cKDTree(R).query(R,k=2); L=np.linalg.norm(R[i]-R[j],axis=1)
    print('DUP',c,'composantes',k,np.sort(np.bincount(l))[-6:],'doublons',(d[:,1]<1e-4).sum(),(d[:,1]<.02).sum(),'arêtes',np.round(np.percentile(L,[50,95,99.9,100]),3)); 
    for m in np.argsort(-np.bincount(l))[:6]: z=R[l==m]; print('DUP   ',m,len(z),z.min(0).round(2),z.max(0).round(2))
    a,t=q['tissu_'][2][1],q['tissu_'][3][1]; 
    # déchirure : arêtes les plus étirées en posant les deux bras levés
    p.pose(dict(POSES['deux'],face={})); V=B.getv(o).reshape(-1,3); L2=np.linalg.norm(V[i]-V[j],axis=1); b=np.argsort(-L2)[:2000]; print('DUP étirées',np.round(L2[b[[0,100,500,1999]]],2),'t',np.round(np.percentile(t[i[b]],[5,50,95]),2),'x',np.round(np.percentile(np.abs(R[i[b],0]),[5,50,95]),2),'z',np.round(np.percentile(R[i[b],2],[5,50,95]),2), 'a',np.round(np.percentile(np.maximum(a,q['tissu_'][2][-1])[i[b]],[5,50,95]),2))
    print('DUP mods',[(m.type,m.name) for m in o.modifiers])
