"""instants du montage v2, partagés par l'image (montage2.py) et le son (son2.py). Début ralenti le 23/12 à 16 h 50 (« on a même pas le temps de comprendre »)"""
import os
DV=2.15; os.environ['FZ_DEC']=str(DV)                    # la voix démarre après la chute et la foule : aucun texte d'affiche pendant que Mehdi parle
C=lambda t:round(t*24)/24
IMP=C(.5); B0,RW,P3,P4_,CH,C0,R0,R1=C(1.0),C(2.15),C(2.6),C(3.75),C(5.05),C(6.2),C(4.95+DV),C(5.92+DV); D0=C0; VC=9.                      # VC : dessins par seconde de la chute entière
IMP2=C(CH+4/VC); V0,V1=C(10.82+DV),C(11.96+DV); M0,M1=C(12.62+DV),C(13.13+DV); F0,F1=C(13.13+DV),C(14.27+DV); K0=C(17.68+DV); FLASH=C(2.24+DV)
# fin : « Footzone point app » (prise plus nette, musique coupée) sur l'image de couverture, puis le titre tombe. La dernière image = la couverture
T6=C(23.96); T7=C(T6+1.58); DAPP=dict(footzone=.09,point=.66,app=.94); os.environ['FZ_FIN']=str(C(T7+1.95))
