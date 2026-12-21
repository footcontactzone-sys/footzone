import numpy as np,subprocess
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100; D=13.0; N=int(D*SR); rng=np.random.default_rng(2)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
def bp(x,a,b): return sosfilt(butter(2,[a/(SR/2),b/(SR/2)],'band',output='sos'),x)
def lp(x,a): return sosfilt(butter(3,a/(SR/2),'low',output='sos'),x)
T=lambda d:np.arange(int(d*SR))/SR
fx=np.zeros(N); 
def put(s,t,g=1.):
    i=int(t*SR); j=min(N,i+len(s)); fx[i:j]+=g*s[:j-i]
def whoosh(d,a=300,b=3000):
    t=T(d); n=rng.normal(0,1,len(t)); k=t/d; return (bp(n,a,a*3)*(1-k)+bp(n,b/2,b)*k)*np.sin(np.pi*k)**2*.9
def thump(f=55,d=.35): t=T(d); return np.sin(2*np.pi*(f*t+30*(1-np.exp(-t*30))/30))*np.exp(-t*11)
def pas(): t=T(.12); return lp(rng.normal(0,1,len(t)),900)*np.exp(-t*40)*2.2+thump(70,.12)*.6
for k in (0,.42,.98,1.36): put(thump(50),k,.75)                      # coeur
put(whoosh(.35),1.55,.6); put(whoosh(.35),2.8,.6)
for k in (2.20,): t=T(.10); put(bp(rng.normal(0,1,len(t)),700,5000)*np.exp(-t*60)*2.6,k,.9)   # Rayan tape dans ses mains
put(pas(),3.6,1.2)
for k in range(7): put(pas(),4.2+k/4.5,.9)
put(whoosh(.5,200,2500),5.62,.8)
boom=load('/mnt/user-data/uploads/75d2fd3d-bithuh-vine-boom-392646.mp3'); boom=boom[max(0,int(np.argmax(np.abs(boom)>.1*np.abs(boom).max()))-200):]; boom/=np.abs(boom).max()
c=6.10; put(boom,c,.95); t=T(.09); put(lp(rng.normal(0,1,len(t)),3500)*np.exp(-t*45)*3,c,.9)
t=T(1.35); f=420+900*(t/1.35); put((np.sin(2*np.pi*np.cumsum(f)/SR)*.12+bp(rng.normal(0,1,len(t)),500,4500)*.5)*(.25+.75*t/1.35)*(1+.35*np.sin(2*np.pi*17*t)),6.75,.75)
t=T(.7); put(bp(rng.normal(0,1,len(t)),1500,9000)*np.exp(-t*7)*(1+.6*np.sin(2*np.pi*31*t))*1.6,8.17,.8); put(thump(48,.6),8.17,1.)
t=T(4.6); cr=sum(bp(rng.normal(0,1,len(t)),a,b)*(1+.4*np.sin(2*np.pi*r*t+q)) for a,b,r,q in((350,800,1.3,0),(800,1600,2.1,1),(1600,2600,3.2,2))); put(cr*np.minimum(1,t/.18)*np.exp(-t*.42)*.75,8.22,.55)   # le city qui explose
put(whoosh(.3),9.2,.5); put(thump(60,.4),9.70,.8)
m=load('/home/claude/w/music/drill.mp3'); m/=np.abs(m).max(); e=np.array([np.sqrt((m[i:i+SR]**2).mean()) for i in range(0,len(m)-SR,SR//4)]); print('energie',np.round(e[:80:4],2)); st=int(np.argmax([e[i+37:i+70].mean()-e[i:i+8].mean()*.3 for i in range(0,max(1,len(e)-80))]))*SR//4; print('debut',st/SR,len(m)/SR)
m=m[st:st+N]; t=np.arange(len(m))/SR; g=np.interp(t,[0,.3,5.55,5.95,6.1,6.45,6.75,13-.7,13],[.0,.42,.60,.08,.0,.0,.62,.72,.0]); mu=np.r_[m*g,np.zeros(N-len(m))]
lpf=lp(mu,700); k=np.interp(np.arange(N)/SR,[0,2.9,4.15],[1,1,0]); mu=lpf*k*1.5+mu*(1-k)
x=mu*.8+fx*.62; x=np.tanh(x*1.35); x/=np.abs(x).max()/.94; wavfile.write('son.wav',SR,np.int16(x*32767))
