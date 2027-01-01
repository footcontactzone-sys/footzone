import sys; src=open('/tmp/studio/buche3d/course_buche.py').read().replace("os.path.abspath(__file__)","'/tmp/studio/buche3d/course_buche.py'"); sys.argv=['x','/tmp/rv/ct3','720','0']; src=src[:src.index("for k in ([int(q)")]; exec(src)
import math
q_=[]
for k in range(28):
    q=a.P(T0+k); M.pose(dict(q,face={}),False); c=np.array(M.B['chest'])[:3,:3]@A(0,0,1); p=M.B; up=np.array(M.B['chest'])@np.r_[M.J['neck'],1]; dn=np.array(M.B['pelvis'])@np.r_[M.J['pelvis'],1]; d=(up-dn)[:3]; T_=globals().setdefault('TL',[]); T_.append(round(math.degrees(math.atan2(-c[1],c[2])),1)); q_.append(round(math.degrees(math.atan2(-d[1],d[2])),1))
print('POITRINE',TL,np.mean(TL),flush=True); print('INCL torse',q_,'moyenne',np.mean(q_),flush=True)
