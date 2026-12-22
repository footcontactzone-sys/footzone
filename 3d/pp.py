import sys,pickle,cv2
import post; from post import *
def img(n,i=3):
    global C; C=c=pickle.load(open('pl/%s.pkl'%n,'rb')); c['t']=0; return np.uint8(cl(grade(load('pl/%s.exr'%n),c,i))*255)[...,::-1]
if __name__=='__main__': cv2.imwrite('/tmp/A.jpg',img(sys.argv[1]))
