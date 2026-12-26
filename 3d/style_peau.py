"""Peau sans violet (demande de Kilyan, 26/12) : les ombres de la peau restent chaudes. A appeler apres post.grade, sur les pixels de peau seulement.
im : image 0-1 RVB ; masque : 0-1 (peau) ; peau : couleur '#rrggbb' du perso"""
import numpy as np,cv2
def chaude(im,masque,peau,k=1.):
    m=cv2.GaussianBlur(np.float32(masque),(0,0),.8); h=np.float32([int(peau[i:i+2],16)/255 for i in(1,3,5)]); L=im@np.float32([.30,.59,.11]); l0=float(h@np.float32([.30,.59,.11]))
    X=[0,.10,l0*.52,l0*.80,l0,min(1.,l0*1.30),1.]; C=np.float32([(.02,.015,.03),(.16,.085,.065),h*(.80,.66,.58),h*(.92,.85,.80),h,np.minimum(1,h*(1.16,1.22,1.28)),(1,.97,.93)]); R=np.stack([np.interp(L,X,C[:,i]) for i in range(3)],-1).astype(np.float32)
    v=np.clip((im[...,2]-im[...,1]+.035)/.07,0,1)*np.clip((L-.06)/.08,0,1)          # violet ou mauve : bleu au-dessus du vert
    return im*(1-(m*v*k)[...,None])+R*(m*v*k)[...,None]
