import sys; sys.argv=['x','x']; exec(open('/home/claude/footzone/3d/essai_encrage.py').read().replace('os.path.abspath(__file__)',"'/home/claude/footzone/3d/x'")); styles()
R=[]
for pl in ('moyen','gros'): R.append(np.hstack([une(c,pl,'moyen')[0][100:1150,100:1040] for c in CLES]))
cv2.imwrite('/tmp/ve.jpg',np.vstack(R)[::2,::2])
