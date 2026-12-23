"""temps partagés par l'image (monte.py) et le son (son.py) de la bûche. Voix : voix/buche-noel.mp3 (déjà payée), un blanc de 0,7 s après « hein »."""
import json,os
MOTSR=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../anim2/bu_w.json')); BL_T,BL_D=14.90,.70; C=lambda t:round(t*24)/24
sh=lambda t:t+(BL_D if t>=BL_T else 0)
mot=lambda q,n=0:[sh(m['start']) for m in MOTSR if m['text'].lower().strip('.,:')==q][n]
MANGE=[C(.90),C(1.12),C(1.34),C(1.92)]; TF=C(2.62)                                 # les 3 bûches, la dinde ; TF : gros plan
TB,TG=C(3.36),C(4.98)                                                              # le ventre ; « c'est un buffet » : la nappe tombe dessus
TA=C(5.80); A1,A3,A4,A5=C(6.50),C(7.46),C(8.90),C(10.02); TV=C(11.68); TR=C(13.05); TI=C(15.72); TK0,TK1=C(17.02),C(18.52)
T6=C(19.24); T7=C(T6+1.58); FIN_=C(T7+1.95); DAPP=dict(footzone=.09,point=.66,app=.94)
SOUSTITRES=[(0,2,"WESH, T'AS ",'MANGÉ','h'),(3,4,'TROIS ','BÛCHES','h'),(5,8,'ET LA ','DINDE ENTIÈRE','h'),(9,9,'','FRÈRE','h'),(10,11,'TON ','CORPS','h'),(12,15,"C'EST PLUS ",'UN CORPS','h'),(16,18,"C'EST ",'UN BUFFET','h'),(19,20,'SOLUTION : ','FOOTZONE','p'),(21,26,'TU CRÉES UN MATCH ','AU CITY','p'),(27,31,'TU METS RÉPÉTER ','CHAQUE SEMAINE','p'),(32,37,"ET C'EST CALÉ ","JUSQU'À LA RENTRÉE",'p'),(38,43,'LES GARS DU COIN ','PEUVENT REJOINDRE','h'),(44,46,'TOI ','TU COURS','h'),(47,51,'ET LA BÛCHE ','ELLE PART','h'),(52,52,'','HEIN','h'),(53,56,'PAS BESOIN DE ','TÉLÉCHARGER','h'),(57,61,'TU CLIQUES ','SUR LE LIEN','h'),(62,64,"ET T'ES ",'DEDANS','h'),(65,67,'EN ','DIX SECONDES','h')]
