# Décors et objets 3D, lot 1 (23/12/2026)
Validés : city vide, chemin, ballon, téléphone seul. En attente : city blindé (brouillon), main qui tient le téléphone.
Repris des anciens décors de `anim2/engine.js` (snack, voitures, mur LYON, lampadaires, portail), en style encre + trames.
- Tout refaire : `bash lot1.sh` (images dans /tmp, planches `lot1.jpg` ici et dans `../objets/`).
- `city.py vide|blinde` : city vide sous les projecteurs (`projecteurs(s, force)`), même cadrage (`CADRE`) pour les deux.
- `chemin.py vide|arrivee` : `construire(s)`, portail réglable `portail(ouvert=…)`.
- `match.py plan|brouillon|final` : places des joueurs (`JOUEURS`) et de ceux qui attendent (`ATTENTE`).
- `outils.py` : `rendre(...)`, `lampadaire`, `voiture`, `mur_tag`, `banc`, `poubelle`, `halo`.
- `../objets/telephone.py` : `Telephone(B, 'capture.png')`, `.main()` pour la main, `.coller()` pour l'écran. Écran = VRAIE capture de footzone.app (`../objets/captures/`), jamais redessinée. Capture du 23/12 : carte de Lyon, sans compte, aucun nom de joueur.
- Ballon sous le bras : `BRAS_BALLON` + `ballon_sous_le_bras(p, s, P)` dans `chemin.py`.
