"""temps partagés par l'image (monte.py) et le son (son.py). Voix : anim2/rv (déjà payée), un seul blanc de 0,8 s après « hein »."""
import json,os
MOTSR=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../anim2/rv_w.json')); BL_T,BL_D=15.86,.80; C=lambda t:round(t*24)/24
sh=lambda t:t+(BL_D if t>=BL_T else 0)
mot=lambda q,n=0:[sh(m['start']) for m in MOTSR if m['text'].lower().strip('.,:')==q][n]
TB1,TC1,TD,TE=C(1.92),C(2.83),C(4.36),C(7.30); CYC=[TD,C(5.33),C(6.30)]; PAS=(.25,.50,.75)         # d : trois cuillerées, la 3e tombe sur « trois »
TC,TA=C(8.60),C(9.62); A1,A2,A3,A4=C(10.42),C(11.27),C(12.70),C(13.36); TH,TI=C(13.98),C(16.74); TK0,TK1=C(18.10),C(19.72)
T6=C(20.46); T7=C(T6+1.58); FIN_=C(T7+1.95); DAPP=dict(footzone=.09,point=.66,app=.94)
SOUSTITRES=[(0,0,'RÉVEILLON','','h'),(1,4,'TONTON QUI TE ','DEMANDE','h'),(5,8,'POUR LA ','DIXIÈME FOIS','h'),(9,12,"SI T'AS UNE ",'COPINE','h'),(13,13,'','FRÈRE','h'),(14,19,'MAMIE QUI TE RESSERT DU ','GRATIN','h'),(20,24,"ALORS QUE T'AS DIT ",'NON','h'),(25,26,'','TROIS FOIS','h'),(27,30,"TOI, T'AS ","QU'UNE ENVIE",'h'),(31,31,'',"T'ÉCHAPPER",'h'),(32,33,'SOLUTION : ','FOOTZONE','p'),(34,40,'TU REGARDES QUI EST ','CHAUD AU CITY','p'),(41,46,'TU CRÉES LE MATCH ','POUR DEMAIN','p'),(47,50,"ET T'AS ",'TON EXCUSE','h'),(51,54,'POUR ','SORTIR DE TABLE','h'),(55,55,'','HEIN','h'),(56,59,'PAS BESOIN DE ','TÉLÉCHARGER','h'),(60,64,'TU CLIQUES ','SUR LE LIEN','h'),(65,67,"ET T'ES ",'DEDANS','h'),(68,70,'EN ','DIX SECONDES','h')]
