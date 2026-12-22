"""assemble : python3 vraie_film.py DOSSIER sortie.mp4"""
import sys,subprocess; OUT=sys.argv[2]; sys.argv=sys.argv[:2]
from vraie_montage import *; import vraie_montage as V
TS=[]; t_=5.
while t_<33.: TS.append(t_); t_+= .25 if 16.75<=t_<26.5 else .5
k_=lambda t:(t-5.)/12*60+6
# --- son : touches de balle, pas, crissement, impact du crochet (fonctions de son5.py)
src=open('son5.py').read(); src=src[:src.index('IM=lambda')].replace("sys.argv[1] if len(sys.argv)>1 else 'v5'","'/tmp/vr/son'").replace('D=4.0','D=%f'%(len(TS)/24)); G={}; exec(src,G); SR=48000; N=G['N']
sec=lambda t:float(np.interp(t,TS,np.arange(len(TS))/24)); B=np.zeros((N,2)); t=G['T'](N/SR)[:N]
amb=np.stack([G['lp'](G['br'](N),420)*1.2+G['bp'](G['br'](N),700,2400)*.10 for _ in(0,1)],1); B+=amb/np.abs(amb).max()*.05
for q,f in((7,1.),(11,.97),(14,1.04)): G['pose'](B,G['touche'](f),sec(q),.55,-.2)
for q in(6,8,9.8,11.6,13.4,15.2): G['pose'](B,G['pas'](),sec(q),.26,-.15)
G['pose'](B,G['filant'](1.0,130,900,.9),sec(17),.20,0.); G['pose'](B,G['souffle'](.7,True),sec(18.5),.28)
G['pose'](B,G['impact'](),sec(25),.62); G['pose'](B,G['touche'](.86,1.6),sec(25),.34); G['pose'](B,G['crissement'](.15,1950,2560),sec(25.8),.42,.05)
for q,v in((28,.55),(31,.6)): G['pose'](B,G['touche'](1.),sec(q),v,.1)
for q in(27.,28.6,30.2,31.8): G['pose'](B,G['pas'](),sec(q),.34,.1)
x=G['reverb'](B,m=.07); x*=np.clip((N/SR-t)/.12,0,1)[:,None]; x=x/np.abs(x).max()*10**(-3/20); G['wavfile'].write('/tmp/vr/son.wav',SR,np.int16(x*32767))
# --- image
FO=ImageFont.truetype('polices/Anton-Regular.ttf',50); lab=Image.new('L',(420,110),0); ImageDraw.Draw(lab).text((210,55),'footzone.app',font=FO,fill=255,anchor='mm'); lab=np.float32(lab)/255
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i','/tmp/vr/son.wav','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n,t in enumerate(TS):
    I=image(n//2*2,k_(t)); y,x_=165,330; sh=cv2.GaussianBlur(lab,(0,0),7)[...,None]*.75; I[y:y+110,x_:x_+420]=I[y:y+110,x_:x_+420]*(1-sh); I[y:y+110,x_:x_+420]=I[y:y+110,x_:x_+420]*(1-lab[...,None])+lab[...,None]
    I=I+.016*V.noise(n*5+3,1.4)[...,None]; p.stdin.write((cl(I)*255+.5).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print(len(TS)/24,'s')
