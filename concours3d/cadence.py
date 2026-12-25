"""temps partagés par l'image (monte.py) et le son (son.py) de l'annonce du concours. Voix : voix/concours-3d.mp3 (prise 1), un blanc de 0,8 s après « zarma » pour le cri."""
import json,os
MOTSR=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/voix_w.json')); BL_T,BL_D=19.08,.80; C=lambda t:round(t*24)/24
sh=lambda t:t+(BL_D if t>=BL_T else 0)
mot=lambda q,n=0:[sh(m['start']) for m in MOTSR if m['text'].lower().strip('.,:?')==q][n]
T0_=C(2.12)                                                                        # « zéro euro » : l'étiquette tombe
TL,TJ=C(3.56),C(4.98); TR=C(7.33); POT=[C(x) for x in(7.62,7.92,8.22,8.52,8.80)]; TRF=C(9.05); TP1=C(9.38)   # concours lancé ; maillots ; les potes ; fête ; téléphone 1
TA,TP2,TD=C(10.80),C(12.58),C(14.03); TK,TK2=C(15.17),C(18.10)                     # le joueur actif ; téléphone 2 ; les dates ; Karim ; « prouver »
TT_=C(19.12+BL_D); TK0,TK1=C(20.24+BL_D),C(22.02+BL_D)                             # chrono de 0 à 10
T6=C(22.66+BL_D); T7=C(T6+1.30); FIN_=C(T7+2.6); DAPP=dict(footzone=.02,point=.46)
SOUSTITRES=[(0,8,'','','h'),(9,12,'','ZÉRO EURO, FRÈRE ?','h'),(13,16,'FOOTZONE LANCE ','UN CONCOURS','h'),(17,19,"JUSQU'À ",'DEUX MAILLOTS','h'),(20,26,'DU CLUB DE TON CHOIX ','À GAGNER','h'),(27,28,'LE ','PREMIER','h'),(29,36,'POUR CELUI QUI RAMÈNE ','LE PLUS DE POTES','h'),(37,40,'AVEC SON ','LIEN PERSO','p'),(41,42,'LE ','DEUXIÈME','h'),(43,48,'POUR CELUI QUI GAGNE ','LE PLUS','h'),(49,54,'DE POINTS ','EN JOUANT AU CITY','p'),(55,57,"JUSQU'AU ",'QUATRE JANVIER','h'),(58,61,'TON POTE ','QUI DIT','h'),(62,68,"QU'IL EST CHAUD ",'DEPUIS 2019','h'),(69,75,"C'EST LE MOMENT ",'DE LE PROUVER ZARMA','h'),(76,79,'PAS BESOIN DE ','TÉLÉCHARGER','h'),(80,84,'TU CLIQUES ','SUR LE LIEN','h'),(85,87,"ET T'ES ",'DEDANS','h'),(88,90,'EN ','DIX SECONDES','h')]
