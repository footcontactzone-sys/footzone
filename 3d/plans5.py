"""les 48 images de la mise en scène 4 s : temps du mouvement, caméra, montage"""
import film5 as F, cadrage; from film5 import *
def ralenti(): return [17.9,18.45,18.8,19.02,19.2,19.36,19.52,19.68,19.84,20.,20.17,20.38]
T4=[21.7,22.6,23.45,24.25,25.,25.25,25.6,26.3,27.1,28.,28.6,29.2]; KF=4
base1=cadrage.decale(vue(1.1,-.25,4.1,44,17,.6,32.8),-52,-62)
def vue1(t): d=W_(1.54*t,0,0)-W_(0,0,0); return dict(base1,cam=base1['cam']+d,to=base1['to']+d)
GX=[0.,0.,.7,1.7,1.9,1.9]; T2=[17.2,17.4,17.9,18.8,19.6,20.]
def plans():
    P=[]
    P.append(dict(nom='1',n=12,images=[dict(tm=float(k),tr=0.,qui='m',petit=.6,vue=vue1(k)) for k in range(12)]))
    f2=FIXES['2']; P.append(dict(nom='2',n=6,images=[dict(f2,tm=t,tr=t,face=dict(m=dict(f2['face']['m'],gx=g,gz=-.1*(1-g/1.9)))) for t,g in zip(T2,GX)]))
    f3=FIXES['3']; P.append(dict(nom='3',n=12,images=[dict(f3,tm=t,tr=20.2+k*.13) for k,t in enumerate(ralenti())]))
    f4=FIXES['4']; P.append(dict(nom='4',n=12,images=[dict(f4,tm=t,tr=t,fx='flash' if k==KF else 'vitesse' if k>KF else '') for k,t in enumerate(T4)]))
    f5=FIXES['5']; P.append(dict(nom='5',n=6,images=[dict(f5,tm=17.+k,tr=26.3+k*.14) for k in range(6)])); return P
# plan 4 : une seule caméra large et fixe ; le panoramique et le zoom se font au montage dans cette image
def base4(): v=jeu(26.4,-50); return cadrage.decale(dict(v,lens=v['lens']*.53),-95,0)
def fenetres(v):
    """-> [(x0,y0,k)] : coin haut gauche et zoom de la fenêtre 1080x1920 dans l'image large, pour chaque image"""
    L=[]
    for t in T4:
        q=cadrage.bilan(v,t,t); m_,r_,b_=q['m'],q['r'],q['ballon']; k=.715/max(m_['haut'],.01); xs=[m_['visage'][0],m_['visage'][1],r_['visage'][0],r_['visage'][1],b_[0],b_[1]]; k=min(k,960/(max(xs)-min(xs))); k=max(k,.585/m_['haut']); bas=max(b_[3],m_['pieds']-25); L.append((k,(min(xs)+max(xs))/2,bas))
    L=np.array(L); g=np.array([.25,.5,.25]); S=L.copy()
    for _ in range(2): S=np.array([[np.dot(g,[S[max(i-1,0),j],S[i,j],S[min(i+1,len(S)-1),j]]) for j in range(3)] for i in range(len(S))])
    return [(max(x-505/k,2.),y-1535/k,k) for k,x,y in S]
if __name__=='__main__':
    P=plans(); ok=lambda q:' '.join('%s v(%d-%d,%d-%d) h%.2f'%(k,*q[k]['visage'],q[k]['haut']) for k in q if k!='ballon')+' ballon x%d-%d bas %d'%(q['ballon'][0],q['ballon'][1],q['ballon'][3])
    for I in P[0]['images']: print('1',I['tm'],ok(cadrage.bilan(I['vue'],I['tm'],0,qui='m')))
    v=base4(); W4=fenetres(v)
    for t,(x,y,k) in zip(T4,W4):
        q=cadrage.bilan(v,t,t); f=lambda b:(int((b[0]-x)*k),int((b[1]-x)*k),int((b[2]-y)*k),int((b[3]-y)*k)); print('4',t,'fen x%d y%d k%.2f l%d'%(x,y,k,1080/k),'M',f(q['m']['visage']),'%.2f'%(q['m']['haut']*k),'R',f(q['r']['visage']),'%.2f'%(q['r']['haut']*k),'ballon',f(q['ballon']))
