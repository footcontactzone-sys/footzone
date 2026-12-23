# Décors et objets 3D, lot 1 (23/12/2026)
Validés : city vide, chemin, ballon, téléphone seul. En attente (23/12, 16 h 51) : pouce retouché, nouveau cadrage du city vide et du city blindé (brouillons `images/brouillon_*.jpg`). Pas de rendu final sans l'accord de Kilyan.
Repris des anciens décors de `anim2/engine.js` (snack, voitures, mur LYON, lampadaires, portail), en style encre + trames.
- Tout refaire : `bash lot1.sh` (images dans /tmp, planches `lot1.jpg` ici et dans `../objets/`).
- `city.py vide|blinde` : city vide sous les projecteurs (`projecteurs(s, force)`), même cadrage (`CADRE`) pour les deux.
- `chemin.py vide|arrivee` : `construire(s)`, portail réglable `portail(ouvert=…)`.
- `match.py plan|brouillon|final` : places des joueurs (`JOUEURS`) et de ceux qui attendent (`ATTENTE`).
- `outils.py` : `rendre(...)`, `lampadaire`, `voiture`, `mur_tag`, `banc`, `poubelle`, `halo`.
- `../objets/telephone.py` : `Telephone(B, 'capture.png')`, `.main()` pour la main, `.coller()` pour l'écran. Écran = VRAIE capture de footzone.app (`../objets/captures/`), jamais redessinée. Capture du 23/12 : carte de Lyon, sans compte, aucun nom de joueur.
- Ballon sous le bras : `BRAS_BALLON` + `ballon_sous_le_bras(p, s, P)` dans `chemin.py`.
- Cadrage du 23/12 (16 h 51) : caméra plus haute et plus reculée, `CADRE` dans `city.py`, le même pour vide et blindé. `coupe_devant(s)` retire le grillage, les arbres et les mâts devant la caméra.
- Mehdi ne joue pas (dans l'histoire, il arrive). Le 12e joueur est un double de l'Ancien recoloré. Ceux qui attendent sont aussi des doubles recolorés : il n'y a que 12 persos validés.
- Planche du brouillon : `python3 planche_brouillon.py blinde.jpg vide.jpg plan.jpg SORTIE.jpg`.
- Mémoire : ne jamais lancer `match.py` (environ 4,3 Go) avec un autre calcul.
