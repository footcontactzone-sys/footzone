# Mise en scène 4 s (22/12, images fixes validées, vidéo 540p en attente de validation)
Plans : 1 course (1 s, caméra au ras du sol) · 2 regard (0,5 s) · 3 passement au ralenti, Rayan flou devant (1 s) · 4 crochet, flash BD, lignes de vitesse, caméra penchée (1 s) · 5 Rayan bouche ouverte, Mehdi s'échappe (0,5 s).
- Persos entre 60 et 80 % de la hauteur dans les plans larges.
- Zone visible TikTok utilisée (1080x1920) : 150 px en haut, 370 en bas, 60 à gauche, 140 à droite. Visages et ballon dedans.
- `mise5.py` mouvements · `cadrage.py` cadrage calculé · `film5.py` rendu par couches · `style5.py` flou, lignes de vitesse, flash BD · `planche5.py` planche
- Pas de vidéo ni de rendu HD sans l'accord de Kilyan.

## Vidéo
1. `python3 verif5.py` contrôle contacts, glissements, traversées et cadrage
2. `python3 video5.py v5 540` calcule les 48 images (reprend là où il s'est arrêté)
3. `python3 montage5.py v5` style, flash, lignes de vitesse, zooms, footzone.app
4. `python3 son5.py` son calé sur les images (touches, souffle, silence de 0,15 s, impact, crissement)
- Un seul décor calculé par plan. Plan 1 : caméra qui suit, décor replacé en 3D au montage. Plan 4 : panoramique dans une image large.
- Temps en 540p : 27 s de 3D + 4 s de style par image, environ 8 min pour tous les décors.
- Gros plans : option `net=1` (lèvres nettes, sourcil posé) et `blanc=1` (blanc des yeux, seulement au plan 2).
