def quali(p):
    """étirement et plis du tissu autour de l'épaule"""
    q=next(q for q in p.skinned if q['o'].name.split('.')[0].endswith('top')); o=q['o']; ed=np.empty(len(o.data.edges)*2,np.int32); o.data.edges.foreach_get('vertices',ed); i,j=ed[::2],ed[1::2]; V=B.getv(o).reshape(-1,3); L=np.linalg.norm(V[i]-V[j],axis=1); R=q['repos_']; z=(np.abs(R[i,0])>.5)&(R[i,2]>6.4)&(q['dehors_'][i]>.5); return np.round(np.r_[L[z].max(),np.sort(L[z])[-60],np.sort(L[z])[-400]],2)
