# Semaine du 29/12/2026 au 3/01/2027
- `SCRIPTS.md` : les 6 textes de Mehdi. `LEGENDES.md` : textes des 3 réseaux, commentaires, stories. Tout est À VALIDER par Kilyan.
- `atelier.py DOSSIER city|int` : calcul des images 3D (plans dans `plans_city.py` et `plans_int.py`, appartement dans `decor_int.py`), contrôle « rien ne se traverse » avant chaque image, puis `atelier.py DOSSIER style`. Un seul atelier à la fois (mémoire). `TR` = change de côté du city, donc de fond.
- `rendus/` : les 28 images finales (1080 x 1920). Recruteur : aussi `../3d/scenes/images/recruteur1_*.jpg`.
- `app.js`, `ecrans.js` : vraies captures de l'appli et écrans de messages (`cap/`). Dates à l'écran : daronne 30/12 18 h ; 2027 : 2/01 16 h ; daron : 3/01 10 h 30 ; tribunal : 1/01 18 h.
- `moteur.py` + `v_recruteur.py`, `v_daronne.py`, `v_annee2027.py`, `v_daron.py`, `v_tribunal.py`, `v_concours.py` : montages. Voix attendues : `../voix/semaine1-<nom>.mp3` (Kilyan les envoie), prise 1 par défaut (`--prise 2` sinon). Si la vidéo existe déjà avec la même prise : `python3 v_X.py SORTIE.mp4 --son VIDEO.mp4` refait seulement le son.
