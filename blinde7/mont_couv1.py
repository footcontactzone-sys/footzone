import sys; sys.argv=['couvertures.py','/tmp/b7/st','/tmp/b7/cv2']; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import os; os.makedirs('/tmp/b7/cv2',exist_ok=True)
import couvertures as C,cv2
TI=C.haut((C.MOT,'',168),('','CITY BLINDÉ',168),y=418,e=1.13); f=C.pv(C.image('k_gele'),C.voile(300,700,.62)); C.SIG.pose(f); TI.pose(f); cv2.imwrite('/tmp/b7/cv2/apres.jpg',f,[1,95]); cv2.imwrite('/tmp/b7/v.jpg',f)
