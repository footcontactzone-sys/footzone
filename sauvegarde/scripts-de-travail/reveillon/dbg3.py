exec(open('/tmp/rv/ap.py').read())
s=scene(4); p=perso('mehdi'); q=next(q for q in p.skinned if q['o'].name.split('.')[0].endswith('top'))
p.pose(dict(POSES['deux'],face={})); o=q['o']; V=B.getv(o).reshape(-1,3).astype(float); sd=1
U,C=np.array(p.B['up',sd]),np.array(p.B['chest']); u=unit(p.J['e',sd]-p.J['s',sd]); u1=U[:3,:3]@u; Sp=U[:3,:3]@p.J['s',sd]+U[:3,3]; t=q['tissu_'][3][sd]; a=q['tissu_'][2][sd]; R=q['repos_']; m,w,G,a2,w_=q['epa_'][sd]
e=V-Sp; tt=e@u1; r=np.linalg.norm(e-np.outer(tt,u1),axis=1); inn=unit(A(-1,0,0)-u1*(A(-1,0,0)@u1)); cot=((e-np.outer(tt,u1))/r[:,None])@inn
W=np.zeros(len(V)); W[m]=w; A2=a.copy(); A2[m]=a2
print('DB a=1 ? ',np.round([a[(t>x)&(t<x+.1)&(R[:,0]>1.)].min() for x in (.2,.4,.6,.8,1.,1.2)],2))
for lo in np.arange(-.6,1.8,.15):
    z=(tt>lo)&(tt<lo+.15)&(cot>.8)&(R[:,0]>.2)&(r<1.2)
    if z.sum(): print('DB intérieur tt %.2f n %d rayon %s t_repos %s a %s a2 %s w %s'%(lo,z.sum(),np.round(np.percentile(r[z],[0,50,100]),2),np.round(np.percentile(t[z],[0,50,100]),2),np.round(np.percentile(a[z],[0,50,100]),2),np.round(np.percentile(A2[z],[0,50,100]),2),np.round(np.percentile(W[z],[0,50,100]),2)))
z=np.where((np.abs(R[:,1]-.05)<.03)&(R[:,2]>7.75)&(R[:,0]>.3)&(R[:,0]<2.2)&(q['v'][:,2]>7.2))[0]; z=z[np.argsort(R[z,0])]; ix=-np.ones(len(V),int); ix[m]=np.arange(len(m)); im_={}
import types; src=bras.epaule
for j in z[::3]: print('DC repos',R[j].round(2),'t %.2f a %.2f a2 %.2f w %.2f w_ %.2f'%(t[j],a[j],a2[ix[j]] if ix[j]>=0 else -1,W[j],w_[ix[j]] if ix[j]>=0 else -1),'final',V[j].round(2))
print('DC Sp',Sp.round(2),'u1',u1.round(2),'uc',(C[:3,:3]@u).round(2))
