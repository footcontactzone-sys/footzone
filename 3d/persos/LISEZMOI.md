# Nouveaux persos 3D FootZone (20)
Point de départ : la base officielle (`../BASE-OFFICIELLE.md`). `../persos.py`, `../post.py` et `../scene.py` sont lus tels quels, jamais modifiés. Aucune vraie personne, aucun logo de marque ou de club.

## État
- Groupe 1 (ancien, yanis, ines, karim, theo) : complet, **EN ATTENTE DE VALIDATION de Kilyan** (22/12/2026).
- Groupes 2, 3 et 4 : seulement les volumes des silhouettes (`etat='silhouette'` dans la fiche). Visages, couleurs, tissus et détails à faire après validation.
- Rien dans la file d'attente, aucune animation.

## Fichiers
- `<cle>/fiche.py` : le perso (taille, carrure, visage, coiffure, dégradé, tenue, accessoires). `<cle>/planche.jpg` : face, trois quarts, profil, dos, en pied, expression.
- `moteur.py` : branche les réglages en plus sur la base. S'arrête avec un message clair si la base a changé.
- `coiffures.py`, `accessoires.py`, `expressions.py`, `poses.py`.
- `silhouettes.jpg`, `groupe1.jpg`.
- **Ne jamais ajouter de `__init__.py` ici** : `import persos` doit continuer à trouver `../persos.py`.

## Commandes (dans `3d/persos/`)
```bash
pip install --break-system-packages bpy scikit-image opencv-python-headless OpenEXR scipy pillow
python3 silhouettes.py silhouettes.jpg      # 2 à 3 min
python3 planche.py ancien                   # environ 5 min
python3 groupe.py groupe1.jpg               # photo avec Mehdi et Rayan
python3 voir.py /tmp/essai.png ines:face,q,profil,dos   # aperçu de réglage
```
## Règles suivies
Tailles en mètres au sommet du crâne (cheveux en plus), de 1,60 m à 1,95 m. Dégradés peints sur la peau avec un léger grain, mèches et boucles qui rétrécissent vers le bord. Mains à 5 doigts de la base. Chaussures : simple couture, pas de virgule ni de bandes.
