# Visages v3 : Inès et nouveaux yeux (22/12/2026)
**Validé par Kilyan (20 h 02)** : visage et expressions d'Inès (NE PLUS LES CHANGER) ; nouveaux yeux pour Mehdi, Rayan, l'Ancien, Yanis, Karim, Théo.
**EN ATTENTE DE VALIDATION** : queue-de-cheval bouclée d'Inès, trait noir de paupière, regard propre à chaque garçon (`v3_*.jpg`).
**Interdit sans son accord** : modifier la base officielle, commencer le groupe 2 ou les autres filles. Ne pas toucher à la vidéo « Il t'a humilié » (elle garde les anciens yeux).
- **Anciens yeux** : version gardée à part, telle quelle, dans `../v2/` (et `3d/persos.py` pour Mehdi et Rayan). Les nouveaux n'existent que si la fiche contient `yeux_f` (ajouté par `garcons.py`).
- `garcons.py` : `YEUX` = forme de chacun ; `regard()` = ouverture selon l'expression ; `de_profil()` = correction de dessin pour les vues de profil ; `ENERVE`, `SURPRIS`.
- `queue_ines.py` : mèches bouclées numérotées ; `finition.py` trace l'encre entre elles.
- À FAIRE avant une vidéo : les paupières sont calculées une fois par expression. Il faudra les rendre mobiles (clignement, passage d'une expression à l'autre, passage progressif au profil).
- `visage.py` tête, yeux, nez, bouche · `ines.py` réglages et expressions · `cheveux.py` coiffure · `finition.py` style des filles (cheveux sans vert, contour de la queue).
- `test_yeux.py` : TEST SEULEMENT, les yeux d'Inès sur Mehdi et Rayan (option `yeux_f`, coupée par défaut). Rien n'est appliqué tant que Kilyan n'a pas choisi.
- Refusés : `../v2/femme.py`, `../v2/ines/fiche.py`, `../v2/planches/ines_profils.jpg`. `ines_ABC.jpg` : planche du choix ; `fiches.py` et `rendu.py` ne la refont plus à l'identique.
- Images de référence envoyées : principes seulement (placement des yeux, volumes), aucun personnage existant ni vraie personne copiés.
```bash
python3 rendu_ines.py /tmp/in neutre:face,34,profil,dos
python3 rendu_garcons.py /tmp/ga mehdi,rayan,ancien,yanis,karim,theo
python3 groupe7.py /tmp/g7.jpg 1400 && python3 planches_v3.py /tmp/in /tmp/ga /tmp/g7.jpg
```
