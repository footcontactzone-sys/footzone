"""essai.py SORTIE.mp4 plan:duree… : montre des plans animés à la suite, sans texte"""
import sys; sys.path.insert(0,'/tmp/studio/semaine1'); from anime import *
q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','540x960','-r','24','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',sys.argv[1]],stdin=subprocess.PIPE)
for a in sys.argv[2:]:
    n,d=a.split(':'); S=Seq(n)
    for i in range(int(float(d)*24)): q.stdin.write(cv2.resize(S(i/24),(540,960),interpolation=cv2.INTER_AREA).tobytes())
q.stdin.close(); q.wait()
