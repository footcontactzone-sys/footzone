import commun as _cm
for c_ in('enzo','moussa','arbitre'):
    p_=PP[c_]; q_=_cm.objet(p_,'top'); R_=np.asarray(q_['repos_'],float); at=q_['o'].data.attributes['rest'].data; A_=np.empty(3*len(R_),np.float32); at.foreach_get('vector',A_); A_=A_.reshape(-1,3); W_=np.asarray(q_['W']); print(c_,'W',W_.shape,'B',list(q_['B'])[:12] if not isinstance(q_['B'],np.ndarray) else q_['B'].shape,'v=repos',float(np.abs(np.asarray(q_['v'])-R_).max()),flush=True)
    bo=lambda P:(np.abs(P[:,0])-1.14)*.545-(P[:,2]-7.86)*.839
    m=(R_[:,0]>1.3)&(bo(R_)>.8); print('  ecart rest/repos',np.round(np.abs(A_[m]-R_[m]).max(0),3),'bout rest',np.round(np.percentile(bo(A_[m]),[0,10,50,90,100]),2),'bout repos',np.round(np.percentile(bo(R_[m]),[0,10,50,90,100]),2),flush=True)
    a_=q_['tissu_'][2][1]; print('  poids bras: sous la manche',np.round(np.percentile(a_[(R_[:,0]>.9)&(R_[:,0]<1.2)&(bo(R_)>.8)&(R_[:,2]>6.3)],[0,10,50,90,100]),2),flush=True)
