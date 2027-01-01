"""aperçu brut de cadrages : liste de (tm,tr,vue,qui,décalage Mehdi)"""
import sys,cv2; from mise5 import *; from scene import Scene
s=Scene(4); s.S.cycles.use_denoising=False; m,r,b=acteurs(s.M,s.R); r_=s.S.render; r_.image_settings.media_type='IMAGE'; r_.image_settings.file_format='PNG'; r_.image_settings.color_depth='8'; r_.film_transparent=False
def essai(L,out,w=324,n=6):
    I=[]; h=w*16//9
    for tm,tr,v,qui,*o in L:
        v=v(m,r) if callable(v) else v; dm=np.array([*(o[0] if o else (0,0)),0.]); dr=np.array([*(o[1] if len(o)>1 else (0,0)),0.])
        for a,t,q,d in((m,tm,'m',dm),(r,tr,'r',dr)):
            a.ch.visible(q in qui)
            if q in qui: P=a.P(float(t)); P['loc']=tuple(np.array(P['loc'])+A(d[1],-d[0],0)); a.ch.pose(P)
        s.E.ball.matrix_world=Matrix.Translation(A(dm[1],-dm[0],0))@b.mat(float(tm)); s.camera(v['cam'],v['to'],v['lens'],v.get('roulis',0)); s.lights(tuple(v['to']),tuple((v['to']-v['cam'])[:2]),.9); s.render('/tmp/ap_.png',w,h); im=cv2.imread('/tmp/ap_.png'); k=w/1080
        cv2.rectangle(im,(int(60*k),int(150*k)),(int(940*k),int(1520*k)),(255,255,255),1); cv2.putText(im,'%s %s'%(tm,tr),(6,18),0,.5,(0,255,255),1); I.append(im)
    while len(I)%n: I.append(np.zeros_like(I[0]))
    cv2.imwrite(out,np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
if __name__=='__main__':
    P1=lambda t,a,d,h,l,z:(t,0,vue(1.54*t+1.0,-.2,z,a,d,h,l),'m')
    essai([P1(3,48,12.5,.6,21,4.9),P1(6,48,12.5,.6,21,4.9),P1(7,55,12.5,.6,21,4.9),P1(10,40,12.5,.6,21,4.9),P1(2,55,12.5,.6,21,4.9),P1(3,60,15,.6,25,4.8)],'/tmp/e1.jpg')
    T=lambda t,a,d,l,dz:(t,t,(lambda m,r,t=t,a=a,d=d,l=l,dz=dz:(m.ch.pose(m.P(t),peau=False),(lambda h:dict(cam=h+A(-math.cos(math.radians(a))*d,-math.sin(math.radians(a))*d,.2),to=h,lens=l))(np.array(m.ch.HD@Vector((0,-.5,dz)))))[1]),'m')
    essai([T(17,80,7,70,.1),T(18.5,80,7,70,.1),T(20,80,7,70,.1),T(20,95,7,70,.1),T(19,65,7,60,.1),T(23,95,7,70,.1)],'/tmp/e2.jpg')
