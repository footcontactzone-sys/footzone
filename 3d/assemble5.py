"""assemblage final : python3 assemble5.py DOSSIER SORTIE.mp4
48 dessins (12 par seconde) + son -> vidéo 1080x1920 à 24 images/s de 4 s, puis planche de contrôle DOSSIER/controle.jpg"""
import sys,os,subprocess,cv2,numpy as np
D,O=sys.argv[1:3]; E='jpg' if os.path.exists(D+'/s000.jpg') else 'png'; M=[k for k in range(48) if not os.path.exists('%s/s%03d.%s'%(D,k,E))]
if M: sys.exit('il manque les images %s'%M)
subprocess.run([sys.executable,'son5.py',D],check=True); os.makedirs(os.path.dirname(O) or '.',exist_ok=True)
subprocess.run(['ffmpeg','-y','-v','error','-framerate','12','-i','%s/s%%03d.%s'%(D,E),'-i',D+'/son.wav','-vf','fps=24,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','14','-preset','slow','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-movflags','+faststart','-t','4',O],check=True)
print(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,duration','-of','default=nw=1',O],capture_output=True,text=True).stdout)
subprocess.run(['ffmpeg','-hide_banner','-i',O,'-af','volumedetect','-f','null','-'],check=False,stderr=open(D+'/niveau.txt','w')); print([l.split('] ')[-1].strip() for l in open(D+'/niveau.txt') if 'max_volume' in l])
c=cv2.VideoCapture(O); T=[]
for k in range(0,48,2): c.set(1,k*2); ok,i=c.read(); T.append(cv2.resize(i,(270,480),interpolation=cv2.INTER_AREA))
cv2.imwrite(D+'/controle.jpg',np.vstack([np.hstack(T[k:k+8]) for k in range(0,24,8)])); print('planche',D+'/controle.jpg')
