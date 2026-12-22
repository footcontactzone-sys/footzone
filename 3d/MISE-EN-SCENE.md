# Mise en scène 4 s (validée par Kilyan le 22/12, corrections du même jour appliquées, HD dans FILE-ATTENTE.md)
Plans : 1 course (1 s, caméra au ras du sol) · 2 regard (0,5 s) · 3 passement au ralenti, Rayan flou devant (1 s) · 4 crochet, flash BD, lignes de vitesse, caméra penchée (1 s) · 5 Rayan bouche ouverte, Mehdi s'échappe (0,5 s).
- Persos entre 60 et 80 % de la hauteur dans les plans larges.
- Zone visible TikTok utilisée (1080x1920) : 150 px en haut, 370 en bas, 60 à gauche, 140 à droite. Visages et ballon dedans.
- `mise5.py` mouvements · `cadrage.py` cadrage calculé · `film5.py` rendu par couches · `style5.py` flou, lignes de vitesse, flash BD · `planche5.py` planche
- HD demandée par Kilyan le 22/12 : commandes exactes dans `FILE-ATTENTE.md`.

## Vidéo
1. `python3 verif5.py` contrôle contacts, glissements, traversées et cadrage
2. `python3 video5.py v5 540` (540 = test, 720 = HD ; `--minutes 8` pour s'arrêter proprement) calcule les 48 images (reprend là où il s'est arrêté)
3. `python3 montage5.py v5` style, flash, lignes de vitesse, zooms, footzone.app
4. `python3 son5.py v5` son calé sur les images (touches, souffle, silence de 0,15 s, impact, crissement)
- Un seul décor calculé par plan. Plan 1 : caméra qui suit, décor replacé en 3D au montage. Plan 4 : panoramique dans une image large.
- Temps en 540p : 27 s de 3D + 4 s de style par image, environ 8 min pour tous les décors.
- Gros plans : option `net=1` (lèvres nettes, sourcil posé) et `blanc=1` (blanc des yeux, seulement au plan 2).
5. `python3 assemble5.py v5 sortie.mp4` son + 48 dessins -> vidéo de 4 s et planche de contrôle

## Corrections demandées le 22/12 à 13 h 19 (à garder)
- Plan 4 : la fenêtre suit Mehdi dans une image large (`fenetres` dans plans5.py). Persos à 60 % minimum, ballon entre x 60 et 940 et au-dessus de y 1550, cheveux à au moins 24 px de « footzone.app ». Rayan sort par la gauche après le crochet.
- Plan 5 : Mehdi part en biais (`fuite(cap=.18)`), donc lui et le ballon restent à droite de Rayan jusqu'à la dernière image. Rayan ferme les yeux (3e dessin), puis yeux et tête tournent vers Mehdi (`REGARD5`).
- Plan 2 : bande de case BD en haut, « footzone.app » est posé dessus et plus sur les boucles.
- Son : aucun écrêtage nulle part, mélange linéaire, crête à -4 dB, impact environ 3 dB au-dessus des touches de balle.
- `signe5.py DOSSIER` vérifie que « footzone.app » n'est sur aucune peau ni aucun cheveu.
- Avant de mettre une scène dans la file d'attente : calculer un dessin par plan recadré en 720, pas seulement en 540. Le 22/12, le plan 4 était mal cadré en HD à cause d'un facteur juste seulement en 540 (corrigé dans `video5.py`, `1080/w`).
