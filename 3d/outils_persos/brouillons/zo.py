import sys; sys.argv=['x','x']; exec(open('/home/claude/footzone/3d/essai_encrage.py').read().replace('os.path.abspath(__file__)',"'/home/claude/footzone/3d/x'")); styles()
R=[]
for c,(x,y,q) in dict(mehdi=(300,240,480),aminata=(300,200,480),tonton=(300,320,480)).items(): R.append(np.hstack([une(c,'gros',k)[0][y:y+520,x:x+q] for _,k in COL]))
cv2.imwrite('/tmp/zo.jpg',np.vstack(R),[1,93])

R=[une('mehdi','s%d'%i,'fort')[0][230:800,250:900] for i in range(8)]; cv2.imwrite('/tmp/su.jpg',np.vstack([np.hstack(R[:4]),np.hstack(R[4:])]))
