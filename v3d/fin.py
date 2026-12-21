import pickle,cv2,sys,os,numpy as np
from post import *
os.makedirs('pp',exist_ok=True)
a,b=int(sys.argv[1]),int(sys.argv[2])
for n in range(a,b):
    o='pp/%03d.jpg'%n
    if os.path.exists(o) or not os.path.exists('fr/%03d.pkl'%n): continue
    c=pickle.load(open('fr/%03d.pkl'%n,'rb')); r=make('fr/%03d.exr'%n,c,n//2); cv2.imwrite(o+'.tmp.jpg',r,[1,96]); os.rename(o+'.tmp.jpg',o)
