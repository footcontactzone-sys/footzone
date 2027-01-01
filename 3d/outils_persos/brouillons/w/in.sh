cd /home/claude/footzone/3d/persos/filles
(python3 rendu_ines.py /tmp/in neutre:face,34,profil >/tmp/i1.log 2>&1 || tail -6 /tmp/i1.log)& (python3 rendu_ines.py /tmp/in determinee:ex contente:ex enervee:ex >/tmp/i2.log 2>&1 || tail -6 /tmp/i2.log); wait
python3 -c "
import cv2,numpy as np
cv2.imwrite('/tmp/x.jpg',np.vstack([np.hstack([cv2.imread('/tmp/in/%s.png'%v) for v in r]) for r in(('neutre_face','neutre_34','neutre_profil'),('determinee_ex','contente_ex','enervee_ex'))]))"
python3 -c "
import cv2,numpy as np
z=lambda n,y,x,h=230,w=230:cv2.resize(cv2.imread('/tmp/in/%s.png'%n)[y:y+h,x:x+w],(760,760),interpolation=cv2.INTER_CUBIC)
cv2.imwrite('/tmp/z.jpg',np.vstack([np.hstack([z('neutre_face',290,155),z('neutre_34',290,100)]),np.hstack([z('contente_ex',280,130),z('enervee_ex',290,100)])]))"
