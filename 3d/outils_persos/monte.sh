# monte.sh dossier plan voix duree sortie
cd $1; ffmpeg -v error -y -framerate 24 -i $2_%03d.jpg -i $3 -filter_complex "[1:a]adelay=350:all=1,apad,atrim=0:$4[a]" -map 0:v -map "[a]" -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -t $4 -movflags +faststart $5
python3 - $3 $5 <<'P'
import subprocess,sys,numpy as np
r=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,np.float32)
a,b=r(sys.argv[1]),r(sys.argv[2]); c=np.correlate(b,a[:len(b)-3000],'valid'); print('voix à',c.argmax()/8000)
P
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 $5
