# Mouvements 3D (validés par Kilyan le 22/12, bibliothèque dans `mouvements/`)
- `mouvement.py` : moteur (appuis verrouillés, bascule du pied, hauteur du bassin = poids, contre-rotation épaules/hanches, retards capuche, cordons, ourlets, short, cheveux, ballon poussé par le pied).
- `choreo.py` : la scène de 3 s (plans, appuis, touches de balle, expressions). Mehdi `lourd=1`, Rayan `lourd=1.55` et foulée plus longue.
- `verif_anim.py` / `sauts.py` : contrôle des contacts, glissements, traversées et à-coups. À lancer AVANT chaque rendu.
- `apercu.py` : aperçu brut (1 à 2 s par image) pour régler les poses.
- `rendu.py DOSSIER LARGEUR` puis `style.py DOSSIER` : décor calculé une fois par plan, persos dans leur zone, reprise automatique.
- Rythme : persos à 12 images/s dans une vidéo à 24. En 540p : 14,6 s de calcul + 1,8 s de style par image, 36 s par décor.
- Pas de rendu HD sans l'accord de Kilyan.
