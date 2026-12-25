"""détecteur de mains (MediaPipe, appris sur de vraies photos) : boîte, 21 points, gauche/droite"""
import numpy as np,cv2; from ai_edge_litert.interpreter import Interpreter as I
R='/tmp/mpw/u/mediapipe/modules/'; P=I(R+'palm_detection/palm_detection_full.tflite'); H=I(R+'hand_landmark/hand_landmark_full.tflite'); P.allocate_tensors(); H.allocate_tensors()
an=[]
for g,n in((24,2),(12,6)):
    for y in range(g):
        for x in range(g): an+=[((x+.5)/g,(y+.5)/g)]*n
an=np.array(an)
def run(i,x):
    i.set_tensor(i.get_input_details()[0]['index'],x[None].astype(np.float32)); i.invoke(); return [i.get_tensor(d['index'])[0] for d in i.get_output_details()]
def paumes(im,s0=.5):
    h,w=im.shape[:2]; m=max(h,w); q=np.zeros((m,m,3),np.uint8); oy,ox=(m-h)//2,(m-w)//2; q[oy:oy+h,ox:ox+w]=im; o=run(P,cv2.resize(q,(192,192),interpolation=cv2.INTER_AREA)[...,::-1]/255.); r,c=sorted(o,key=lambda a:-a.size); s=1/(1+np.exp(-np.clip(c[:,0],-50,50))); K=np.where(s>s0)[0]; K=K[np.argsort(-s[K])]; L=[]
    for k in K:
        b=r[k]/192.; cx,cy=an[k]+b[:2]; kp=(b[4:].reshape(7,2)+an[k])*m-[ox,oy]; W=b[2]*m
        if all(np.hypot(*(kp[0]-l[1][0]))>.5*W for l in L): L.append((float(s[k]),kp,np.array([cx*m-ox,cy*m-oy]),W))
    return L
def points(im,c,kp0,kp2,W):
    d=kp2-kp0; a=np.arctan2(d[0],-d[1]); up=d/np.linalg.norm(d); c=c+up*W*.5; S=W*2.6; A=cv2.getRotationMatrix2D((0,0),0,1); R_=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); src=np.float32([c+R_@np.array(v)*S/2 for v in((-1,-1),(1,-1),(-1,1))]); M=cv2.getAffineTransform(src,np.float32([(0,0),(224,0),(0,224)])); x=cv2.warpAffine(im,M,(224,224)); o=run(H,x[...,::-1]/255.); l=[v for v in o if v.size==63]; sc=[float(v.reshape(-1)[0]) for v in o if v.size==1]; return x,l[0].reshape(21,3),sc,cv2.invertAffineTransform(M)
