# Décors et objets 3D, lot 1 (23/12/2026)
Validés : city vide, chemin, ballon, téléphone seul, pouce, places du city (23/12, 19 h 01). Images finales : `images/city_vide.jpg` et `images/city_blinde.jpg` (1080 x 1920), plan `images/plan_blinde.jpg`.
Repris des anciens décors de `anim2/engine.js` (snack, voitures, mur LYON, lampadaires, portail), en style encre + trames.
- Tout refaire : `bash lot1.sh` (images dans /tmp, planches `lot1.jpg` ici et dans `../objets/`).
- `city.py vide|blinde` : city vide sous les projecteurs (`projecteurs(s, force)`), même cadrage (`CADRE`) pour les deux.
- `chemin.py vide|arrivee` : `construire(s)`, portail réglable `portail(ouvert=…)`.
- `match.py plan|brouillon|final` : places des joueurs (`JOUEURS`) et de ceux qui attendent (`ATTENTE`).
- `outils.py` : `rendre(...)`, `lampadaire`, `voiture`, `mur_tag`, `banc`, `poubelle`, `halo`.
- `../objets/telephone.py` : `Telephone(B, 'capture.png')`, `.main()` pour la main, `.coller()` pour l'écran. Écran = VRAIE capture de footzone.app (`../objets/captures/`), jamais redessinée. Capture du 23/12 : carte de Lyon, sans compte, aucun nom de joueur.
- Ballon sous le bras : `BRAS_BALLON` + `ballon_sous_le_bras(p, s, P)` dans `chemin.py`.
- Planche du brouillon : `python3 planche_brouillon.py blinde.jpg vide.jpg plan.jpg SORTIE.jpg`.
- Mémoire : ne jamais lancer `match.py` (environ 4,3 Go) avec un autre calcul.
- Cadrage final (23/12, 19 h 01) : `CADRE` dans `city.py`, le même pour vide et blindé. Joueurs 30 % plus grands, immeubles sur un tiers de l'image au maximum, but de devant et son gardien hors champ (`coupe_devant`).
- Premier plan (`DEVANT` dans `match.py`) : Kévin de dos à gauche avec ses chips, Mehdi de dos à droite, ballon sous le bras : il vient d'arriver, il ne joue pas.
- Le 12e joueur et ceux qui attendent au fond sont des doubles recolorés : il n'y a que 12 persos validés.
- Contour des petits persos : `mince=70` dans `rendre(...)` (réglage `mince` de `post.py`, sans effet quand il est absent). Au-delà de cette distance le trait est fin et rien n'est encré à l'intérieur des visages.
- `restyler('/tmp/f_blinde', 'sortie.jpg')` refait le style sans recalculer la 3D. `match.py essai SORTIE.jpg enzo,ines` : contrôle rapide de quelques persos.
- `images/city_blinde.jpg` : un point noir de quelques pixels sur la chasuble d'Inès a été effacé à la main ; un nouveau rendu peut le faire revenir.
