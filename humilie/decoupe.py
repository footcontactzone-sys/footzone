"""instants du montage v2, partagés par l'image (montage2.py) et le son (son2.py). Début ralenti le 23/12 à 16 h 50 (« on a même pas le temps de comprendre »)"""
import os
# 23/12 18 h 38 : « il parle trop tard, on a déjà perdu l'audience » -> la voix part à la 1re image. Un seul blanc, après « la misère », le temps que le city explose.
OFF=.70; os.environ['FZ_DEC']='0'; os.environ['FZ_BLANC']='2.77,%.2f'%OFF
C=lambda t:round(t*24)/24
IMP,RW,P3,P4_,B0,D0,C0,R0,R1=C(.46),C(1.05),C(1.25),C(2.0),C(2.92),C(3.96),C(4.80),C(4.95+OFF),C(5.92+OFF)
V0,V1=C(10.82+OFF),C(11.96+OFF); M0,M1=C(12.62+OFF),C(13.13+OFF); F0,F1=C(13.13+OFF),C(14.27+OFF); K0=C(17.68+OFF); FLASH=C(2.24)
# fin : « Footzone point app » (prise plus nette, musique coupée) sur l'image de couverture, puis le titre tombe. La dernière image = la couverture
T6=C(21.81+OFF); T7=C(T6+1.58); DAPP=dict(footzone=.09,point=.66,app=.94); os.environ['FZ_FIN']=str(C(T7+1.95))
