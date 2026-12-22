# Persos FootZone dans un vrai plan filmé (idée de Kilyan, 23/12/2026) : ESSAI, EN ATTENTE DE SA VALIDATION
Mehdi et Rayan jouent sur un vrai terrain, au milieu de vrais joueurs. Mouvements validés, rien de changé.

1. `ffmpeg -ss 11 -t 2.75 -i 15750031_2160_3840_60fps.mp4 -q:v 2 /tmp/vr/pl6/%03d.jpg` (plan Pexels envoyé par Kilyan)
2. `python3 vraie/suivi_pelouse.py` : suit la pelouse image par image (`H6.npy`)
3. `python3 vraie.py DOSSIER` : persos calculés avec la même caméra que le téléphone qui a filmé (environ 9 s par dessin)
4. `python3 vraie_montage.py DOSSIER 0,24` : images de contrôle · `python3 vraie_film.py DOSSIER sortie.mp4` : vidéo et son

- Caméra retrouvée avec les deux lignes blanches du terrain (elles font un angle droit) et l'horizon (hauteur des têtes). À refaire pour chaque nouveau plan : `f0`, horizon 848, `HC`.
- Bon plan filmé : pelouse vide devant, lignes blanches visibles, caméra qui bouge peu, joueurs adultes au fond.
- Perso à la place d'un joueur : le perso le couvre en entier. Jamais la tête d'un perso sur un vrai corps, jamais un visage réel modifié.
- Les vrais joueurs du plan ne sont pas des joueurs FootZone : ne jamais le dire ni le laisser croire, ne pas se moquer d'eux.
