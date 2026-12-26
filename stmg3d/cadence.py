# temps de la vidéo « STMG », calés sur la prise 1 de la voix (../voix/stmg-3d.mp3, 20,88 s)
import json,os
MOTS=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/mots_prise1.json'))
# montage de la voix : blancs raccourcis (négatif) ou allongés (positif), toujours dans un silence. +0,70 après « zéro match » pour le « ahhh », +0,50 après « hein » pour la chips qui croque
EDITS=[(5.10,-.25),(10.20,.70),(12.64,-.13),(19.30,.50)]
sh=lambda t:t+sum(d for c,d in EDITS if t>c+1e-6)
mot=lambda m,k=0:sh([a for w,a,b in MOTS if w.lower().strip('.,?')==m][k])
TA1=2.58                                              # le message de Kévin arrive (avant « et c'est le STMG »)
TB=4.05; TW=mot('wallah')-.02                         # « réveillé » | « wallah »
TC=mot('gars')-.18; TC2=mot('il',1)+.02+.36; TC3=mot('tableau')-.14; TC4=mot('trois')-.03; TC1=mot('zéro')-.04      # le gars en général | sondage | tableau | trois graphiques | zéro match
TD=mot('stmg',1)-.18; TD1=mot('colorié')-.20; TA2=mot('après')-.22                        # « le STMG, lui » | « colorié le terrain » | « et après, il a ouvert Footzone »
TE=mot('footzone')+.10; TOK=mot('un',2)-.04; TJ0=mot('dix')-.02; TJ1=mot('joueurs')+.50; TH=mot('dix-huit')-.02; TOKK=mot('terminé')-.02      # formulaire | match créé | les joueurs rejoignent | 18h00 | « Terminé »
TF=mot('alors')-.04; TG=mot('génie')-.02; TCR=mot('hein')+.24; TZ=mot('footzone',1)-.06   # « alors, c'est qui le génie » | zoom sur Kévin | la chips croque | couverture, « Footzone point app »
FIN=round((sh(20.96)+.62)*24)/24
