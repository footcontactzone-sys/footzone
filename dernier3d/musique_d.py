"""Musique du « Dernier du classement », fabriquée par nous (aucun extrait), calée sur l'histoire : banc triste, « sauf que » le rythme arrive, montée, silence, but = tout explose, puis suspense.   python3 musique_d.py -> musique-dernier.mp3"""
import os,sys,subprocess; ICI=os.path.dirname(os.path.abspath(__file__)); src=open(ICI+'/../montage/sons.py').read(); a=src.index('for n, f in [('); b=src.index('# ---------- musiques'); c=src.index("track('afrotrap'"); sys.argv=['x',ICI]; exec(src[:a]+src[b:c])
BUT=25.95; SIL=BUT-.60; CUT=36.65; L=BUT/10; B=L/4; FIN=39.4; N=int((FIN+2)*SR); dr,bs,ch,pi_,ld=(np.zeros(N) for _ in range(5))
PROG=[(57,[57,60,64]),(53,[53,57,60]),(48,[48,55,64]),(55,[55,59,62])]          # la mineur, fa, do, sol : triste d'abord, fier après
MEL=[[64,None,67,None,64,None,60,None],[57,None,60,None,62,None,60,None],[64,None,67,None,72,None,67,None],[62,None,59,None,62,None,67,None]]
HY=[[69,None,69,72,None,76,None,None],[77,None,76,72,None,69,None,None],[76,None,76,79,None,76,None,72],[74,None,71,74,None,79,None,None]]          # l'hymne du but
def piano(f,d=1.5): t=tt(d); return sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(2.2+1.5*k))/k**1.5 for k in(1,2,3,4,5,6))*np.minimum(1,t/.004)
def cuivre(f,d): t=tt(d); x=sum(np.sin(2*np.pi*f*k*t+.2*np.sin(2*np.pi*5*t))*np.exp(-k*.16*(1+2*np.exp(-t*14)))/k**.5 for k in range(1,10)); return x*np.minimum(1,t/.025)*np.minimum(1,(d-t)/.08)
def clap(): t=tt(.22); return sum(np.roll(flt(rng.standard_normal(len(t)),[900,5000],'band')*np.exp(-t*34),int(k*.011*SR)) for k in range(3))*.6
def tom(f=92): t=tt(.5); return np.tanh(1.6*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*30)))/SR)*np.exp(-t*7))
for bar in range(17):
    root,notes=PROG[bar%4]; t0=bar*L; S=0 if bar<5 else 1 if bar<8 else 2 if bar<10 else 3 if bar<12 else 4
    for s in range(16):
        t=t0+s*B/4
        if t>FIN: break
        if S==0:
            if s%2==0 and MEL[bar%4][s//2]: put(pi_,piano(note(MEL[bar%4][s//2]+12)),t,.52)
        if S==1:
            if s%2==0 and MEL[bar%4][s//2]: put(pi_,piano(note(MEL[bar%4][s//2]+12)),t,.30)
            if s in(0,7,10): put(dr,kick(),t,.75)
            if s in(4,12): put(dr,rim(),t,.75)
            if s%2==0: put(dr,hat(),t,.17)
            if s in(0,10): put(bs,b808(note(root-24),B*1.7,.3),t,.7)
        if S==2 and t<SIL:          # montée : toms de plus en plus serrés
            if s%(4 if bar==8 else 2)==0: put(dr,tom(80+5*(bar-8)*4+s*2),t,.35+.03*s+.15*(bar-8))
            if s%4==0: put(pi_,piano(note(notes[(s//4)%3]+12+(12 if bar==9 else 0))),t,.28)
        if S==3:
            if s in(0,6,10): put(dr,kick(),t,1.)
            if s in(4,12): put(dr,clap(),t,.95); put(dr,snare(),t,.35)
            if s%2==0 or s in(13,15): put(dr,hat(s==14),t,.22)
            if s in(0,6,10): put(bs,b808(note(root-24),B*1.3,.3),t,.85)
            n=HY[bar%4][s//2] if s%2==0 else None
            if n: put(ld,cuivre(note(n-12),B*.8),t,.17); put(ld,cuivre(note(n),B*.8),t,.07)
        if S==4 and t<CUT:          # suspense : le rythme s'allège, il reste le premier à trouver
            if s in(0,10) and bar<14: put(dr,kick(),t,.7)
            if s in(4,12) and bar<14: put(dr,rim(),t,.6)
            if s%4==2: put(dr,hat(),t,.15)
            if s%4==0: put(pi_,piano(note([57,60,64,68][(s//4)%4]+12)),t,.27)
            if s==0: put(bs,b808(note(33 if bar%2 else 32),B*3.2,.1),t,.55)
    d=min(L,(SIL if S==2 and bar==9 else CUT if bar==14 else FIN)-t0)
    if d>.7 and bar<15: put(ch,pad([n+12 for n in notes] if S!=4 else [57,60,64,68],d),t0,(.05,.05,.07,.085,.055)[S])
t=tt(SIL-20.6); r=rng.standard_normal(len(t)); u=t/t[-1]; put(ch,sum(flt(r,[f,f*2.2],'band')*np.exp(-((u-k)/.22)**2) for f,k in((300,.15),(900,.5),(2400,.85),(5200,1.05)))*u**1.6,20.6,.55)          # souffle qui monte jusqu'au silence
put(ch,pad([69,72,76,80],3.),CUT-.05,.075); put(bs,b808(note(32),2.6,.1),CUT+.05,.45)
for i,n in enumerate((69,72,76,80)): put(pi_,piano(note(n),3.),CUT+.05+.02*i,.30)          # dernier accord, pas résolu : on veut la suite
st=np.stack([dr*.85+bs*.8+ch*1.05+pi_*.85+ld*1.05,dr*.85+bs*.8+ch*.95+pi_*1.05+ld*.9],1); i0,i1=int(SIL*SR),int(BUT*SR); g=np.ones(N); g[i0-int(.03*SR):i0]=np.linspace(1,0,int(.03*SR)); g[i0:i1]=0; st*=g[:,None]
st=np.stack([np.tanh(1.1*flt(st[:,i],32,'high')) for i in(0,1)],1)[:int((FIN+.4)*SR)]; st[-int(.6*SR):]*=np.linspace(1,0,int(.6*SR))[:,None]; st*=.9/np.abs(st).max(); wavfile.write('/tmp/d3/m.wav',SR,np.int16(st*32767)); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/d3/m.wav','-b:a','192k',ICI+'/musique-dernier.mp3'],check=True)
print('ok',len(st)/SR,[round(20*np.log10(np.sqrt((st[int(a*SR):int(b*SR)]**2).mean())+1e-9),1) for a,b in((0,12.9),(13,20.5),(20.7,25.3),(25.4,25.9),(26,31),(31.3,36.5),(36.8,39.3))])
