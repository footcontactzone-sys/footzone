import sys; sys.argv=['montage5.py','/tmp/hum/hd/drib']; sys.path.insert(0,'/tmp/studio/3d')
import persos; persos.RAYAN['bras']='v2'
import montage5 as M,cv2,numpy as np
M.signe=lambda s,plan='':s
for k in [18,20,21,23,25,26,28,29,*range(30,42)]: cv2.imwrite('/tmp/hum/hd/drib/s%03d.png'%k,(M.image(k)[...,::-1]*255+.5).astype(np.uint8))
