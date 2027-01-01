"""Musique de « 1 degré », fabriquée par nous (aucun extrait) : drill lente et drôle, clochettes « glaçons », cordes pincées sur la pointe des pieds.   python3 musique7.py   -> musique-glacons.mp3"""
import os,sys,subprocess; ICI7=os.path.dirname(os.path.abspath(__file__)); src=open(ICI7+'/../montage/sons.py').read(); a=src.index('for n, f in [(') ; b=src.index('# ---------- musiques'); c=src.index("track('afrotrap'"); sys.argv=['x',ICI7]; exec(src[:a]+src[b:c])
BPM=138; B=60/BPM; BARS=20; N=int(BARS*4*B*SR+SR); dr,bs,ch,ld,pi_=(np.zeros(N) for _ in range(5))
PROG=[(52,[52,55,59]),(52,[52,55,59]),(48,[48,52,55]),(47,[47,51,54])]                       # mi mineur, do, si : froid et malin
CLO=[[12,None,15,None,19,None,15,12],[None,12,None,10,7,None,None,None],[12,None,15,None,20,None,19,15],[None,14,None,11,8,None,7,None]]          # clochettes (par rapport à mi)
def pince(f,d=.28): t=tt(d); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(11+5*k))/k**1.3 for k in(1,2,3,4,5))*np.minimum(1,t/.003)
def glacon(f): t=tt(1.5); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*7)+.15*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*12))*np.exp(-t*3.6)
for bar in range(BARS):
    root,notes=PROG[bar%4]; t0=bar*4*B; creux=bar%8==7
    for s in range(16):
        t=t0+s*B/4+(.012 if s%2 else 0.)
        if s in(0,10) or (s==7 and bar%2): put(dr,kick(),t,.9)
        if s==8 or (s==15 and bar%4==3): put(dr,snare(),t,.55 if s==8 else .25)
        if (s%3==0 or s in(14,15)) and not creux: put(dr,hat(),t,.20)
        if s==12 and bar%4==1: put(dr,hat(True),t,.16)
        if s in(0,6,11): put(bs,b808(note(root-24+(3 if s==11 and bar%2 else 0)),B*1.5,.5),t,.85)
        if s in(2,4,10,12): put(pi_,pince(note(notes[{2:0,4:2,10:1,12:2}[s]]+12)),t,.30)
        n=CLO[bar%4][s//2] if s%2==0 else None
        if n is not None: put(ld,glacon(note(64+n)),t,.17); put(ld,glacon(note(64+n)),t+.75*B,.05)
    put(ch,pad([n+12 for n in notes],B*4),t0,.045)
st=np.stack([dr*.85+bs*.8+ch+ld*1.15+pi_*.8,dr*.85+bs*.8+ch+ld*.85+pi_*1.15],1); st=np.stack([np.tanh(1.15*flt(st[:,i],32,'high')) for i in(0,1)],1); st[-SR:]*=np.linspace(1,0,SR)[:,None]; st*=.9/np.abs(st).max()
wavfile.write('/tmp/glacons.wav',SR,np.int16(st*32767)); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/glacons.wav','-b:a','192k',ICI7+'/musique-glacons.mp3'],check=True); print('ok',len(st)/SR)
