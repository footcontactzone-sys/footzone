# Semaine du 29/12/2026 au 3/01/2027
- `SCRIPTS.md` : les 6 textes de Mehdi. `LEGENDES.md` : textes des 3 réseaux, commentaires, stories. Tout est À VALIDER par Kilyan.
- `atelier.py DOSSIER city|int` : calcul des images 3D (plans dans `plans_city.py` et `plans_int.py`, appartement dans `decor_int.py`), contrôle « rien ne se traverse » avant chaque image, puis `atelier.py DOSSIER style`. Un seul atelier à la fois (mémoire). `TR` = change de côté du city, donc de fond.
- `rendus/` : les 28 images finales (1080 x 1920). Recruteur : aussi `../3d/scenes/images/recruteur1_*.jpg`.
- `app.js`, `ecrans.js` : vraies captures de l'appli et écrans de messages (`cap/`). Dates à l'écran : daronne 30/12 18 h ; 2027 : 2/01 16 h ; daron : 3/01 10 h 30 ; tribunal : 1/01 18 h.
- `moteur.py` + `v_recruteur.py`, `v_daronne.py`, `v_annee2027.py`, `v_daron.py`, `v_tribunal.py`, `v_concours.py` : montages. Voix attendues : `../voix/semaine1-<nom>.mp3` (Kilyan les envoie), prise 1 par défaut (`--prise 2` sinon). Si la vidéo existe déjà avec la même prise : `python3 v_X.py SORTIE.mp4 --son VIDEO.mp4` refait seulement le son.

## Persos animés (28 et 29/12)
- `anim.py DOSSIER city|int|bus` : le décor est calculé une fois par plan, puis seule la zone qui bouge, dessin par dessin (810 x 1440, agrandi au montage). Travail à écrire dans DOSSIER/job.json : `{"plans":[{"plan":"n_porte","d":2.75,"tenue":[[1.0,1.5]]}],"w":810,"ech":4}`. `"vue":1` = petit aperçu rapide (`vue_<plan>.jpg`), `"suite":1` = reprend. 12 dessins par seconde, 24 quand une main, un pied ou le ballon va vite.
- `anim.py DOSSIER style 0/1` : met en style au fur et à mesure (PETIT=810), puis efface les calculs. Créer DOSSIER/FINI pour l'arrêter.
- `gestes.py` : positions de bras réutilisables (`BR`), petits pas (`pieds_`), `bat` (coucou, non de la tête), `met3` (perso + deux bras animés), `met_b` (ballon sous le bras). `gestes_city.py`, `gestes_int.py`, `gestes_bus.py` : les plans (r_ recruteur, b_ bus, n_ daronne, k_ Kévin 2027, e_ daron, t_ tribunal, c_ concours).
- `anime.py range DOSSIER plan…` : range les dessins dans `anim/<plan>.mp4`. Dans les montages : `an('n_porte', t)`. L'image du milieu suit le mouvement (24 images/s).
- `flou.py` : décor flou derrière un objet.
- Mémoire : un seul atelier, plus un seul programme de style. Compter 10 à 15 s par dessin.

## Un city plein (29/12, demande de Kilyan : « Je trouve le City trop vide j'ai pas fait 20 personnages pour rien »)
- `gestes_foule.py` : chaque perso validé, seul, regarde l'action et fait un geste (`f_<perso>`, 3 s) ou trottine derrière le ballon (`g_` vers la droite, `h_` vers la gauche). Calcul : `anim.py DOSSIER city`, style avec PETIT=405.
- `anim.py` : `"vide":1` calcule le même plan sans personne (décor nu + profondeur) ; `"masque":1` calcule la silhouette exacte des persos du plan (`masques/`).
- `foule.py range_gens DOSSIER`, `foule.py range_fonds DOSSIER`, `foule.py essai PLAN 0.8,1.6 SORTIE.jpg`, `foule.py fait PLAN…` : pose les gens derrière la scène (ombres au sol, cachés par le grillage et les poteaux) -> `anim_f/`. Les montages prennent `anim_f/` tout seuls.
- `placement.py` : qui est où, plan par plan. Un perso de la scène n'est jamais aussi dans le fond. Tous tournés vers l'action ou derrière le même ballon.

## « 2027 », montage du 30/12
- `gestes_int.py` : `k_etiq` / `k_etiq0` (étiquette de près, avec et sans), `k_seul` / `k_seul0` (Kévin au bout du canapé, fenêtre avec et sans feux d'artifice). `etiquette.py DOSSIER` garde l'étiquette nette et floute le reste. Dans `v_annee2027.py`, les feux éclatent l'un après l'autre (`seul`).
- `mixe(…, silence=(t0,t1))` coupe la musique et les bruitages ; le blanc de la voix se règle avec `Voix(nom,[(t,durée ajoutée)])`.


## Fins dans la scène (31/12)
- `gestes_fins.py` : plans `e_banc`, `t_part`, `c_cintre`, calculés en 1080 x 1920, 24 dessins par seconde (`{"plans":[{"plan":"t_part","d":2.0,"tout24":1,"milieu":0}],"w":1080,"ech":10}`, environ 50 s par dessin). En 1080, un seul programme à la fois : arrêter l'atelier avant `style`.
- Ordre : dessins, style, `anime.py range`, `masque`, décor `vide`, puis `fins_fait.py PLAN DURÉE` (logo et public, image par image) -> `anim_f/`. Dans le montage : `fin_scene(plan, t, TZ, titre, voile)`.
- `chemin_arbitre` : il contourne Enzo. `trait.py` : `miettes` et `trous` (petites taches noires autour des cheveux et entre le bras et le corps), `ombres_sol` (ombres sous les pieds).
- Main `index` (`mains_poses.py`) : il montre du doigt.
- Jamais de clignement d'yeux sur la dernière image : c'est la couverture.

## Les persos parlent (31/12, demande de Kilyan : « Je veux que tu fasses parler tout le monde mtn, à part pour le concours »)
- `gestes_parle.py` : un gros plan par réplique (`d_` et `p_` : le daron ; `a_`, `z_`, `k_`, `m_`, `f_` : le tribunal). À charger en plus : `"plus":["/tmp/studio/semaine1/gestes_parle.py"],"tout24":1`. La bouche vient de `../3d/parle.py`, calée sur `../voix/persos-parlent.mp3` (daron de 0 à 34,41 s, tribunal à partir de 35,91 s ; découpe et temps des mots dans `../voix/mots/`).
- Pendant la voix de Mehdi, on garde les plans d'avant : bouches fermées. On coupe sur le gros plan quand le perso parle.
- `v_daron2.py`, `v_tribunal2.py` : montages. `couleurs_persos.py` : une couleur de sous-titre fixe par perso.
- Étapes : dessins (810, 4 passes), style, `anime.py range`, `masque`, `foule.py fait` (décors vides déjà dans `fonds/`), montage.
- Un perso qui parle : la main ne passe jamais devant la bouche.
- `"vide":1` : toujours dans un atelier tout neuf. Sinon le dernier perso affiché reste dans le décor et coupe les gens derrière.
- Mémoire : pas plus de 3 ou 4 persos chargés à la fois (`"oublie":["moussa","arbitre"]` en tête de travail), et pas de montage complet pendant un calcul.
- `_ferme(plan)` (`gestes_parle.py`) : le même plan, bouches fermées, pour les moments où Mehdi raconte.

## Le daron en encre et points (1/01, demande de Kilyan à 10 h 55)
- Vidéo finale : `4-vendredi-daron-encre-et-points.mp4`. Mêmes voix, textes, montage et sons que `v_daron2.py`. Les plans sont dans `encre/anim_f/` : pour la remonter, `cp encre/anim_f/* anim_f/` puis `python3 v_daron2.py SORTIE.mp4` (ensuite `git checkout anim_f` pour revenir aux anciens plans).
- `encre/file.py` écrit le travail (seulement les dessins utiles au montage : 592), `encre/veille.sh` calcule et relance tout seul si un programme tombe, `encre/apres.py` range, `encre/scint.py PLAN PERSO` vérifie que les points ne clignotent pas, `encre/comp.py` fait les avant/après. Calcul en 810 et 3 passes, style en 1080 : environ 20 s par dessin.
- Options du travail : `"lumiere":[-.85,.60,.40]` (ombre nette d'un côté), `"gros":1` (points visibles dès un plan moyen), `"grain":.85`.
- Ne jamais mettre `e_banc` ou `d_banc` avant un plan large dans le même travail : le banc reste visible au fond (corrigé par `encre/banc.py`).
- Les .npz sont effacés après le style : pour changer de style plus tard, il faut recalculer. Avec `GARDE=1`, ils restent (25 Mo par dessin).
- Public : `placement.py`, `PONT` et `reagit` : chaque spectateur attend, puis son geste part au moment du petit pont (`des` : seconde du plan). À réutiliser pour tout but, tacle ou chute.

## Tribunal en encre et points (1/01)
Dessins sans public : `encre/anim/` (daron et tribunal), silhouettes du tribunal : `encre/masques/`. Plans finis, avec le public : `encre/anim_f/` (a_vu, m_score, z_enzo, k_score, a_leve, f_faute, f_pen, u_card, u_dispute, u_enzo, u_fin, t_paix, t_part, t_vide). Pour remonter : les copier dans `anim_f/`, puis `python3 v_tribunal2.py SORTIE.mp4`. Réactions du public : `TRIB` dans `placement.py` (moment fort de chaque plan, en secondes). Travail : `encre/file2.py` puis `encre/veille.sh` ; silhouettes avec `"masque":1` ; fin avec `fins_fait.py t_part 2.0`.
