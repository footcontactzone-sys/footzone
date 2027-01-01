#!/bin/bash
# style_b7.sh plans… : style de chaque image, puis les petits traits du front dans un ton foncé de la peau
cd /tmp/studio/semaine1; rm -rf /tmp/b7/sb; mkdir -p /tmp/b7/sb; touch /tmp/b7/sb/FINI /tmp/b7/st/FINI
for q in "$@"; do rm -f /tmp/b7/st/${q}_000.jpg; ln -sf /tmp/b7/at/${q}_base.exr /tmp/b7/at/${q}_000.npz /tmp/b7/at/${q}_000.pkl /tmp/b7/st/; ln -sf /tmp/b7/at/${q}_base.exr /tmp/b7/at/${q}_000.npz /tmp/b7/sb/
python3 - $q <<'P'
import pickle,sys
c=pickle.load(open('/tmp/b7/at/%s_000.pkl'%sys.argv[1],'rb'))
for p in c['persos']: p['face'].update(fro=0.,bi=min(.05,float(p['face'].get('bi') or 0)),fur=0.)
pickle.dump(c,open('/tmp/b7/sb/%s_000.pkl'%sys.argv[1],'wb'))
P
done
GARDE=1 python3 anim.py /tmp/b7/st style 2>&1 | grep "STYLE\|Error"; GARDE=1 python3 anim.py /tmp/b7/sb style 2>&1 | grep "STYLE\|Error"
for q in "$@"; do python3 -c "
import cv2,numpy as np,sys
a,b=[cv2.imread('/tmp/b7/%s/%s_000.jpg'%(d,sys.argv[1])).astype(np.float32) for d in('st','sb')]; cv2.imwrite('/tmp/b7/st/%s_000.jpg'%sys.argv[1],np.uint8(np.clip(b*(1-np.clip((b-a).mean(2,keepdims=True)/95.,0,1)*np.float32([.50,.40,.27])),0,255)+.5),[1,97])" $q; done
