# Base officielle des persos 3D FootZone (validée par Kilyan le 22/12/2026)
Point de départ obligatoire pour tous les persos 3D. Version validée : commit `cc1f0c6` de la branche studio, puis les 2 retouches de cheveux demandées le même jour. On ne modifie pas ce qui est validé sans son accord.

## Règle de proportions 3D (remplace, en 3D seulement, « tête un peu grande, cou court »)
- Environ 7 têtes de haut (entre 6,5 et 7), jambes longues, épaules marquées. 10,2 unités = 1,80 m.
- Tête et cou : une seule peau continue, sans rebord ni trait à la nuque.
- Cou : environ 65 % de la largeur de la mâchoire de face, environ la moitié de la profondeur de la tête de profil, légèrement penché vers l'avant.
- Mâchoire : descend sous l'oreille, angle arrondi, puis file vers le menton. Fine pour Mehdi, carrée pour Rayan.
- Profil : front, lèvres et menton presque alignés, menton rond et reculé, nez court en pente douce, yeux dans une légère orbite.

## Validé
- Visages, coupes, corps, tenues, tissus, expressions (`EXPR` dans persos.py), logo blanc sur le sweat, col de Rayan, pose de course (`course.py`).
- Style : encre + trames hexagonales, couleurs décalées au loin, city de nuit (`post.py`, `env.py`).

## Fichiers
persos.py (persos, visages, squelette) · sdf.py (formes) · env.py (city) · scene.py (lumières, caméra, rendu) · post.py (style) · course.py (pose de course) · tetes.py, planches*.py (planches de contrôle)
Installation : `pip install --break-system-packages bpy scikit-image opencv-python-headless OpenEXR scipy` (Python 3.13)

## Retouches de cheveux demandées avec la validation
- Rayan : à la nuque, les tresses finissent en pointes de longueurs différentes.
- Mehdi : à l'arrière, les boucles suivent le crâne, rétrécissent et se fondent dans le dégradé. L'avant est identique à la version validée.
