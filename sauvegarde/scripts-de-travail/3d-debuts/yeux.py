from ap5 import *
def Y(t,gx,az,l,**e):
    def f(m,r):
        m.ch.pose(m.P(t),peau=False); hd=np.array(m.ch.HD); o=hd[:3,:3]@A(0,-.9,.02)+hd[:3,3]; a=math.radians(az); return dict(cam=o+A(-math.cos(a)*7,-math.sin(a)*7,.1),to=o,lens=l)
    return (t,t,f,'m')
essai([Y(17,0,85,92),Y(18.5,0,88,92),Y(20,0,100,92),Y(20,0,112,92),Y(22,0,120,92),Y(22,0,105,80)],'/tmp/e2.jpg')
