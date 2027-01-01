import commun as _cm
for c_ in('moussa','enzo','arbitre'):
    if c_ not in PP: continue
    p_=PP[c_]; q_=_cm.objet(p_,'top'); v_=q_['v']; n_=q_['n']; print('TOP',c_,len(v_),[k for k in q_ if k not in('v','n')],[m.name for m in q_['o'].data.materials],flush=True)
    for sd in(-1,1):
        S,E_=p_.J['s',sd],p_.J['e',sd]; u=B.unit(E_-S); t=(v_-S)@u; r=v_-S-np.outer(t,u); R=np.linalg.norm(r,axis=1); d=r/(R[:,None]+1e-6); dd=(n_*d).sum(1); m=(t>.45)&(v_[:,0]*sd>0)&(R<.9)
        print('  sd',sd,'t max',round(float(t[m].max()),2),'dehors',int((m&(dd>.3)).sum()),'dedans',int((m&(dd<-.3)).sum()),'R dehors',round(float(np.median(R[m&(dd>.3)])),3),'R dedans',round(float(np.median(R[m&(dd<-.3)])),3) if (m&(dd<-.3)).any() else None,flush=True)
