"""les 48 images de la mise en scène 4 s : temps du mouvement, caméra, montage"""
import film5 as F, cadrage; from film5 import *
def ralenti(): return [17.9,18.45,18.8,19.02,19.2,19.36,19.52,19.68,19.84,20.,20.17,20.38]
from temps5 import T4,KF
base1=cadrage.decale(vue(1.1,-.25,4.1,44,17,.6,32.8),-52,-62)
def vue1(t): d=W_(1.54*t,0,0)-W_(0,0,0); return dict(base1,cam=base1['cam']+d,to=base1['to']+d)
GX=[0.,0.,.7,1.7,1.9,1.9]; T2=[17.2,17.4,17.9,18.8,19.6,20.]
def plans():
    P=[]
    P.append(dict(nom='1',n=12,images=[dict(tm=float(k),tr=0.,qui='m',petit=.6,vue=vue1(k)) for k in range(12)]))
    f2=FIXES['2']; P.append(dict(nom='2',n=6,images=[dict(f2,tm=t,tr=t,face=dict(m=dict(f2['face']['m'],gx=g,gz=-.1*(1-g/1.9)))) for t,g in zip(T2,GX)]))
    f3=FIXES['3']; P.append(dict(nom='3',n=12,images=[dict(f3,tm=t,tr=20.2+k*.13) for k,t in enumerate(ralenti())]))
    f4=FIXES['4']; P.append(dict(nom='4',n=12,images=[dict(f4,tm=t,tr=t,fx='flash' if k==KF else 'vitesse' if k>KF else '') for k,t in enumerate(T4)]))
    f5=FIXES['5']; P.append(dict(nom='5',n=6,images=[dict(f5,tm=17.+k,tr=26.3+k*.10,face=dict(r=dict(lu=l,ll=l*.12,gx=g)),tete=dict(r=(0,.20-.06*y,y))) for k,(l,g,y) in enumerate(REGARD5)])); return P
# plan 5 : (paupière 0 ouverte .. 1 fermée, regard, rotation de la tête) : il cligne, puis tourne la tête vers Mehdi
REGARD5=[(0.,0.,0.),(.50,0.,0.),(.82,0.,.03),(.40,.7,.14),(0.,1.1,.25),(0.,1.1,.33)]
# plan 4 : une seule caméra large et fixe ; la caméra suit Mehdi au montage (fenêtre qui glisse dans cette image)
def base4(): v=jeu(26.4,-50); return cadrage.decale(dict(v,lens=v['lens']*.487),-18,0)
MINI=.605                                                                                       # taille mini des persos visibles (part de la hauteur)
def fenetres(v,dit=False):
    """-> [(x0,y0,k)] : coin haut gauche et zoom de la fenêtre 1080x1920 dans l'image large. Règles : persos visibles >= 60 %, ballon et visages dans la zone visible, cheveux jamais sous « footzone.app »"""
    from scipy.optimize import minimize
    Q=[cadrage.bilan(v,t,t) for t in T4]; n=len(Q); k=np.array([MINI/min(q['m']['haut'],q['r']['haut']) for q in Q])
    g=np.array([.25,.5,.25]); kl=np.array([max(np.dot(g,[k[max(i-1,0)],k[i],k[min(i+1,n-1)]]),k[i]) for i in range(n)]); kl=np.minimum(kl,.745/np.array([q['m']['haut'] for q in Q])); kl=np.maximum(kl,k*.995)
    B=np.array([q['ballon'] for q in Q]); M=np.array([q['m']['visage'] for q in Q]); R_=np.array([q['r']['visage'] for q in Q]); av=np.array(T4)<25.01                       # avant le flash : Rayan aussi dans la zone visible
    lo=np.maximum(B[:,1]*kl-932,M[:,1]*kl-925); lo=np.where(av,np.maximum(lo,R_[:,1]*kl-932),lo); hi=np.minimum(B[:,0]*kl-75,M[:,0]*kl-np.array([385]*5+[545]*3+[520]*4)); 
    c=((M[:,0]+M[:,1])/2*kl)-600                                                               # Mehdi un peu à droite du centre
    def cout(x): a=np.diff(x/1.,2); return (a[:KF-1]**2).sum()*.02+(a[KF:]**2).sum()*.05+((x-c)**2).sum()*.002+(np.maximum(lo-x,0)**2).sum()*4+(np.maximum(x-hi,0)**2).sum()*4
    x=minimize(cout,np.clip(c,np.minimum(lo,hi),np.maximum(lo,hi)),method='BFGS').x
    ylo=B[:,3]*kl-1547; yhi=M[:,2]*kl-165                                                       # ballon au-dessus de la légende, cheveux sous les onglets
    def couty(y): a=np.diff(y,2); return (a[:KF-1]**2).sum()*.05+(a[KF:]**2).sum()*.12+((y-ylo-6)**2).sum()*.004+(np.maximum(ylo-y,0)**2).sum()*4+(np.maximum(y-yhi,0)**2).sum()*4
    y=minimize(couty,ylo+5,method='BFGS').x
    if dit:
        for i,t in enumerate(T4): f=lambda b:(int(b[0]*kl[i]-x[i]),int(b[1]*kl[i]-x[i]),int(b[2]*kl[i]-y[i]),int(b[3]*kl[i]-y[i])); print('4',t,'zoom %.2f'%kl[i],'| Mehdi %.0f%%'%(100*Q[i]['m']['haut']*kl[i]),f(M[i]),'| Rayan %.0f%%'%(100*Q[i]['r']['haut']*kl[i]),f(R_[i]),'| ballon',f(B[i]),'fen',int(x[i]/kl[i]),int((x[i]+1080)/kl[i]))
    return [(x[i]/kl[i],y[i]/kl[i],kl[i]) for i in range(n)]
if __name__=='__main__':
    P=plans(); ok=lambda q:' '.join('%s v(%d-%d,%d-%d) h%.2f'%(k,*q[k]['visage'],q[k]['haut']) for k in q if k!='ballon')+' ballon x%d-%d bas %d'%(q['ballon'][0],q['ballon'][1],q['ballon'][3])
    for I in P[0]['images']: print('1',I['tm'],ok(cadrage.bilan(I['vue'],I['tm'],0,qui='m')))
    fenetres(base4(),True)
