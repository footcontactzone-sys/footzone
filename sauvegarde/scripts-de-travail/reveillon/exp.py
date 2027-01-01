import sys; src=open('/tmp/studio/buche3d/course_buche.py').read().replace("os.path.abspath(__file__)","'/tmp/studio/buche3d/course_buche.py'"); sys.argv=['x','/tmp/rv/ct3','720','0']; src=src[:src.index("for k in ([int(q)")]; exec(src)
import math
q_=[]
for k in range(28):
    q=a.P(T0+k); M.pose(dict(q,face={}),False); c=np.array(M.B['chest'])[:3,:3]@A(0,0,1); p=M.B; up=np.array(M.B['chest'])@np.r_[M.J['neck'],1]; dn=np.array(M.B['pelvis'])@np.r_[M.J['pelvis'],1]; d=(up-dn)[:3]; q_.append(round(math.degrees(math.atan2(-d[1],d[2])),1))
print('INCL torse',q_,'moyenne',np.mean(q_),flush=True)
import expressions; E=expressions.E; print('EXP',sorted(E),flush=True)
st=style(1080,1920,{1:.085}); V=dict(PEINE1=PEINE,PEINE2=dict(PEINE,lu=.26,ll=.24,plisse=.35,mw=.22,mo=.09,teeth=1,grin=.35,bi=.15,bo=-.07),DOULEUR=dict(E['douleur']),PEINE3=dict(PEINE,lu=.22,ll=.20,mw=.15,mo=.13,ol=1.1,bi=.15,bo=-.08,jaw=.35)); im=[]
for n,f in V.items():
    k=2; t=T0+k; ventre(1.9); q=a.P(t); q['face']=dict(f,gx=0.,gz=0.); M.pose(dict(q,lag=lag[t])); [setattr(o,'hide_render',True) for o in BU]; y=20-a.T('pf',t); h=np.array(M.HD@Matrix.Translation((0,-.3,-.6)).to_translation()); to=A(*h); cam=to+A(-1.9,-6.4,-.5); s.camera(tuple(cam),tuple(to),34,.04); s.lights((0,y,6),(.2,1),.95); cc=s.render('/tmp/rv/e.exr',360,640); cc.update(focus=6,petit=0.,lisse=0.); g=st.grade(st.load('/tmp/rv/e.exr'),cc,3); g=np.uint8(np.clip(g,0,1)*255)[...,::-1].copy(); cv2.putText(g,n,(60,140),0,3,(255,255,255),8); im.append(g[200:1600])
cv2.imwrite('/tmp/rv/E.jpg',cv2.resize(np.hstack(im),(2000,int(2000*1400/4320))))
