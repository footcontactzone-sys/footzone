# Réserve d'actions (1/01/2027, demande de Kilyan)
**2/01, 9 h 31 : VALIDÉES et gardées en réserve : dribble, frappe, contrôle, passe.** Corrigées le 2/01, attendent son avis : arrêt (le gant touche le ballon, deux gants blancs), but (ballon au fond d'un vrai filet, Sofiane battu au sol), défense (main de Moussa claire, 5 doigts au sol).
**Aucun crédit Kling dépensé sans un scénario validé par Kilyan.**

« Ressers-toi de cette scène et crée de nouvelles scènes potentielles pour l'avenir : dribbles, frappes, buts, contrôles, défense et arrêts, passes. »
Chaque action = une image de début et une image de fin (`images/`, 1080 x 1920), même cadrage et même lumière, city habituel avec le public. Elles servent à Kling (début -> fin, 3 s, rapide) ou de modèle pour nos outils. Aucun crédit dépensé.

| Action | Joueurs | Ce qui se passe | Idée de scénario |
|---|---|---|---|
| dribble | Jordan, Enzo | passement de jambes puis crochet | Enzo avait dit « avec moi, personne passe » |
| frappe | Bilal | il arme, il frappe du cou-de-pied | la frappe qui finit sur la voiture du daron |
| but | l'Ancien, Sofiane | il frappe, le ballon file en lucarne, il fête | il fête comme une finale, sauf que c'était l'échauffement |
| controle | Yanis | poitrine, puis le ballon tombe vers le pied | contrôle de rêve, sauf que la passe était pour un autre |
| defense | Moussa, Lucas | tacle glissé sur le ballon, Lucas saute | « j'ai touché que le ballon » |
| arret | Sofiane | plongeon, claquette main haute | il mangeait un tacos dix secondes avant |
| passe | Théo, Rayan | plat du pied, Rayan part avec le ballon | la passe que personne n'avait demandée |

Commandes : `bash apercu.sh arret passe` (brouillons, `/tmp/act_vue.jpg`), `bash rendu.sh arret passe` (finales, environ 4 min par action, swap obligatoire), `python3 public.py arret passe` (public), `python3 planche.py`.
Poses : `plans_actions.py` (`x_<action>`, `FIN_()` = image de fin). Nouvelle action : copier une fonction `x_…`, puis ajouter ses gens dans `public.py`.
Pièges : `ombre=480` dans `cam_s` (sinon les ombres sont coupées net au sol) ; `DOUX()` pour un sourire sans plis ; gants de Sofiane = mains `ouverte`.
- `filet_()` : vrai filet du but du fond (il n'y en avait pas), poussé par le ballon. `colle_()` : ballon au contact exact du gant. `gants_blancs_()` + `gants_clairs=1` : gants de la même couleur. `peau_claire=.75` : main lisible dans l'ombre. Ne jamais reposer un perso plusieurs fois de suite dans un plan : sa barbe noircit (`pose_sol_` sert seulement à trouver les valeurs).
