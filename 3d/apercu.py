"""aperçu très rapide : python3 apercu.py [images] [--cote]  -> /tmp/ap.jpg"""
import sys,time,cv2
from choreo import *; from scene import Scene
A_=[a for a in sys.argv[1:] if not a.startswith('-')]; K=eval('list(%s)'%A_[0]) if A_ else list(range(36)); s=Scene(3); s.S.cycles.use_denoising=False; m,r,b,rap=prepare(s.M,s.R); print(rap); t0=time.time()
lm,lr=[a.simule(K[0]-14,K[-1]+.01,K) if '--lag' in sys.argv else {} for a in(m,r)]; r_=s.S.render; r_.image_settings.media_type='IMAGE'; r_.image_settings.file_format='PNG'; r_.image_settings.color_depth='8'; r_.film_transparent=False; I=[]; h,w=(560,315) if '--grand' in sys.argv else (384,216); last=None
for k in K:
    pl=next(p for p in PLANS if p['k'][0]<=k<p['k'][1])
    if '--cote' in sys.argv: f=m.bassin(k)[0]; pl=dict(k=pl['k'],qui=pl['qui'],**cadre(f+(1.5 if pl is PLANS[0] else 3),0,4.6,0,30,3.,33 if pl is PLANS[0] else 30))
    if '--rface' in sys.argv: f,g=r.bassin(k); pl=dict(k=pl['k'],qui='mr',**cadre(f,g,4.6,-55,26,3.,33))
    for a,l,q in((m,lm,'m'),(r,lr,'r')):
        a.ch.visible(q in pl['qui'])
        if q in pl['qui']: a.ch.pose(dict(a.P(k),lag=l.get(k)))
    s.E.ball.matrix_world=b.mat(k); s.camera(pl['cam'],pl['to'],pl['lens']); s.lights(tuple(pl['to']),tuple((pl['cam']-pl['to'])[:2]),.9)
    s.render('/tmp/ap_.png',w,h); im=cv2.imread('/tmp/ap_.png'); cv2.putText(im,str(k),(6,24),0,.7,(255,255,255),2); I.append(im)
print('par image',round((time.time()-t0)/len(K),2)); n=int(next((a[3:] for a in sys.argv if a.startswith('-n=')),9))
while len(I)%n: I.append(np.zeros_like(I[0]))
cv2.imwrite('/tmp/ap.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
