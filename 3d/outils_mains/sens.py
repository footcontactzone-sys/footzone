import sys; sys.path.insert(0,'/tmp/mpw'); from mains import *
def sens(im):
    """image BGR -> [(note paume, 'gauche'/'droite', note)]"""
    R=[]
    for s,kp,ce,W in paumes(im,.5): x,l,sc,M=points(im,ce,kp[0],kp[2],W); R.append((round(s,2),'droite' if sc[1]>.5 else 'gauche',round(sc[1],2),l,M))
    return R
if __name__=='__main__':
    im=cv2.imread('/tmp/rv/M1.jpg'); n=['dos','paume','3/4 dos','3/4 paume','cote pouce','cote petit doigt']
    for j,q in enumerate(('droite','gauche')):
        for i in range(6): print(q,n[i],[r[:3] for r in sens(im[j*420+24:j*420+420,i*420:i*420+420])])
