from ap5 import *
C=lambda t,a,d,h,l,f,g,z,ro,tr=None:(t,tr if tr is not None else t,vue(f,g,z,a,d,h,l,ro),'mr')
essai([C(26.4,-65,30,1.5,54,30.3,.5,4.7,-.12),C(27,-65,30,1.5,54,30.8,.3,4.7,-.12),C(27,-74,30,1.5,54,30.8,.3,4.7,-.12),C(27,-82,30,1.5,54,30.8,.3,4.7,-.12),C(28,-74,30,1.5,54,31.5,-.4,4.7,-.12),C(28,-74,30,1.5,54,31.5,-.4,4.7,.12)],'/tmp/e4.jpg')
def F(tm,tr,az,d,haut,l,dm,cx=.40,cy=.42):
    """camera devant le visage de Rayan ; az = angle de la caméra autour de lui (0 = plein face, côté -f) ; cx,cy = place de son visage dans l'image"""
    def f(m,r):
        r.ch.pose(r.P(tr),peau=False); h=np.array(r.ch.HD@Vector((0,-.4,-.1))); a=math.radians(az); cam=h+A(-math.sin(a)*d,math.cos(a)*d,haut); D=unit(h-cam); rt=unit(np.cross(D,[0,0,1])); up=np.cross(rt,D); vh=24/l*d; to=h+rt*(.5-cx)*vh*9/16-up*(.5-cy)*vh; return dict(cam=cam,to=to,lens=l)
    return (tm,tr,f,'mr',dm)
essai([F(33,26.5,0,8,1.4,38,(4,5)),F(33,26.5,25,8,1.4,38,(4,8)),F(34,27.5,30,8,1.4,38,(6,5)),F(34,27.5,50,8,1.4,38,(6,8)),F(33,26.2,10,8,1.8,34,(4,4)),F(35,28,45,8,1.4,38,(4,2))],'/tmp/e5.jpg')
