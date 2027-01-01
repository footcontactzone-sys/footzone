from ap5 import *
# plan 3 : jambes + ballon, une jambe de Rayan floue devant
B=lambda t,cf,cg,cz,tf,tg,tz,l,dr=(0,0),tr=21,ro=0.:(t,tr,dict(cam=W_(cf,cg,cz),to=W_(tf,tg,tz),lens=l,roulis=ro),'mr',(0,0),dr)
essai([B(19.2,37.5,1.2,1.4,26.6,.3,2.2,40),B(19.8,37.5,1.2,1.4,26.6,.3,2.2,40),B(20.3,37.5,1.2,1.4,26.6,.3,2.2,40),B(19.5,37,-2.5,1.2,26.6,.2,2.2,38,(0,1.2)),B(19.5,37.5,2.6,1.2,26.6,.5,2.2,38,(0,.2)),B(19.8,36,-4.5,1.2,26.6,.4,2.2,36,(0,-1.4))],'/tmp/e3.jpg')
# plan 4 : crochet, les deux persos
C=lambda t,a,d,h,l,f,g,z,ro,tr=None:(t,tr if tr is not None else t,vue(f,g,z,a,d,h,l,ro),'mr')
essai([C(25,-50,20,1.4,38,29.8,.7,4.6,.14),C(26,-50,20,1.4,38,30,.5,4.6,.14),C(27,-50,20,1.4,38,30.5,.4,4.6,.14),C(27,-30,20,1.4,38,30.5,.4,4.6,.14),C(28,-60,20,1.4,38,31.5,0,4.6,-.14),C(27,-65,20,1.4,38,30.5,.4,4.6,-.14)],'/tmp/e4.jpg')
