import cv2,numpy as np,subprocess,sys
A='/mnt/user-data/uploads/d97745cf-ScreenRecording_12-19-2026_15-47-03_1.mp4'; B='/mnt/user-data/uploads/4b384f84-ScreenRecording_12-19-2026_15-47-25_1.mp4'; W,H=1170,2532; q=sys.argv[1]
src,t0,d,out=(A,0,9,'/home/claude/w/anim2/app_classement.mp4') if q=='A' else (B,10,10.5,'/home/claude/w/anim2/app_karim.mp4')
r=subprocess.Popen(['ffmpeg','-v','error','-ss',str(t0),'-i',src,'-t',str(d),'-vf','scale=in_color_matrix=bt709,fps=30','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE); w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
def flou(f,x0,y0,x1,y1,s=17,bord=1):
    y0,y1,x0,x1=[int(v) for v in(max(0,y0),min(H,y1),max(0,x0),min(W,x1))]
    if y1-y0<8: return
    z=f[y0:y1,x0:x1]; p=cv2.resize(cv2.resize(z,(max(1,(x1-x0)//6),max(1,(y1-y0)//6)),interpolation=cv2.INTER_AREA),(x1-x0,y1-y0)); f[y0:y1,x0:x1]=cv2.GaussianBlur(p,(0,0),s)
vu=False; k=0; log=[]; VM=[]; PODIUM=int(sys.argv[2]) if len(sys.argv)>2 else 0
while True:
    b=r.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
    if q=='A':
        c=cv2.cvtColor(f[458:2180,130:275],cv2.COLOR_BGR2HSV); s=(c[...,2]>75).mean(1); s=np.convolve(s,np.ones(110)/110,'same'); s[:max(0,1290-458)]*=(k>=PODIUM); j=int(s.argmax()); ok=s[j]>.38; VM.append((k,round(float(s[j]),2),458+j))
        if ok: vu=True; y0=458+j-85
        elif vu: y0=458
        else: y0=2180
        g=f[...].mean(2); bg=16.; l=(g[458:2180,312:330].mean(1)>g[458:2180,20:40].mean(1)+7)&(g[458:2180,845:858].mean(1)>g[458:2180,20:40].mean(1)+7)&(g[458:2180,150:250].mean(1)<g[458:2180,20:40].mean(1)+3); l=np.convolve(l*1.,np.ones(60)/60,'same'); y1=2180
        if l.max()>.9 and vu: y1=458+int(np.argmax(l>.9))-60
        flou(f,125 if ok else 268,y0,825,y1); flou(f,268,2372,825,2460); flou(f,985,2195,1105,2345,12); log.append((k,ok,y0,y1))
    else:
        t=10+k/30; conv=f[1300:1500,500:900].astype(int); conv=(conv[...,1]-conv[...,2]).mean()>25 and f[640:700,760:900].mean()<60 and t<13.5
        if conv: flou(f,190,640,640,785)
        log.append((round(t,2),conv,f[300:900,60:1100].std().round(1)))
        T_=globals().get('FEN')
        if t>=14.6: 
            m=f[300:900,60:1100]; rue=(t<17.6)
            tip=(lambda p:(p[...,0].astype(int)-p[...,2]).mean()>50)(f[1040:1090,120:180])
            if rue: flou(f,0,0,W,955 if tip else 1428,24)
            if t<16.: flou(f,950,1430,1140,1660,16)
    w.stdin.write(f.tobytes()); k+=1
w.stdin.close(); w.wait(); print(log[::9])

if q=='A': print(VM[:75])
