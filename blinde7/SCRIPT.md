# « Blindé 7 » : samedi 9/01 à 18 h, 30 s maximum (demande du 1/01, 0 h 08)
Refaire en 3D la vidéo la plus vue, « 1 degré, city blindé » (`blinde-6.mp4`). **Tout est neuf : aucun morceau de l'ancienne.** Le « Blindé » filmé (`../blinde3d/`) reste à part.

Titre dès la 1re image : « 1 DEGRÉ, CITY BLINDÉ »
- MEHDI : Wesh, il fait un degré, et le city il est blindé, frère. Le gardien, il joue en doudoune.
- GARDIEN (capuche serrée, il grelotte) : Je plonge pas, moi. Si je tombe, je casse.
- MEHDI : Lui, il est venu en claquettes-chaussettes.
- YANIS (très fier) : C'est des crampons d'hiver.
- MEHDI : Et eux, ils font des passes avec un bonnet. Toi, t'as fait trente minutes de tram, sauf que t'as touché zéro ballon.
- (Un seul silence, 0,7 s.)
- MEHDI : Même le bonnet, il a plus joué que toi, miskine.
- MEHDI : Sur Footzone, c'est gratuit, tu vois les city autour de toi. Envoie ça au pote qui joue même quand il gèle. Footzone point app.
- GARDIEN : Fermez la cage, y'a un courant d'air.

## Consignes
- Visage du gardien à l'écran dès qu'il parle. City plein avec les persos, buée, givre, lumières de nuit. Tram inventé, sans logo. Vraie capture de l'appli dans le téléphone.
- footzone.app visible dès la 1re seconde. Mehdi en parle plus tard que d'habitude : c'est un test, comme dans l'originale.
- Fin dans la scène : le gardien en boule dans sa cage, panneau FootZone bien lisible accroché au filet.
- **Le matin même, vérifier la météo de Lyon : la température dite et affichée doit être vraie.** Première phrase prête pour 0, 1, 2, 3, 4 et 5 degrés. S'il fait plus doux, on décale. Rien n'est enregistré pour moins de 0.

## Où on en est
- **Ordre de travail (1/01) : les 6 étapes de `../references/METHODE-EGO.md`.** Texte : donné par Kilyan. **Étape 3 en cours** : titre et 2 couvertures envoyés le 1/01 (`couvertures/` : 1, le gardien gelé ; 2, Yanis en claquettes-chaussettes ; même titre sur les deux). Titre YouTube proposé : « 1 degré et le gardien joue en doudoune » (38 caractères). **Couverture 1 et titre YouTube validés le 1/01 à 10 h 18.** Style encre et points remis sur les persos (`couvertures/couverture-1-avant-apres.jpg`) : on attend son « go » sur ce rendu avant les images fixes. L'image de fin montrée le 1/01 n'est pas encore validée. Aucune 3D animée avant une image fixe de chaque plan validée. « 1 degré » passe après le daron, le tribunal et le concours.
- Voix : faites et reçues (`voix/blinde-7-toutes.mp3`, temps des mots dans `voix/mots.json`). Dialogue de 0 à 29,3 s, puis les débuts 0°, 2°, 3°, 4°, 5° à partir de 30,8 ; 36,9 ; 42,9 ; 48,8 ; 55,0 s. Silence mesuré : 0,69 s.
- Trois images montrées (`images/`) : le début, le gardien, la fin. Elles datent d'avant la correction du style : à remettre en style à l'étape 5. **Rien d'autre avant le « go » de Kilyan.**
- Après le « go » : animer ces trois plans, puis Yanis en claquettes-chaussettes (`tenues5.claquettes`), les passes avec un bonnet (objet à créer), le tram, le téléphone.

- **1/01, 10 h : Kilyan garde les voix et les images déjà faites, rien n'est recommencé.** Après son choix du titre et de la couverture : une image fixe des plans qui manquent (Yanis en claquettes-chaussettes, les passes avec le bonnet, le tram, le téléphone), son « go », puis la 3D animée.

- **1/01, conversation « Footzone 2 » : couverture 1 finie et 7 images fixes faites (`images_fixes/`, une par plan), EN ATTENTE du « go » de Kilyan.** Aucune 3D animée avant. Le tram : Théo sur le quai, tram inventé « LE CITY 30 MIN ». Les passes : Moussa et Jordan. L'appli : vraie capture de la carte de Lyon (480 pixels de large : une capture plus nette serait mieux ; citer Esri et OpenStreetMap dans la légende, la mention est hors de l'image).

- **1/01, 12 h 55, Kilyan :** couverture 1 VALIDÉE et finie (traits du front adoucis). « Go » pour animer 2 (gardien), 5 (tram) et 7 (fin) : `plans_b7a.py`, `plans_b7t.py` (`a_tram`), `anime7.sh`, `film7.py`. **Plans 2, 5 et 7 animés le 1/01** (`anim/a_gardien.mp4`, `a_tram.mp4`, `a_fin.mp4` : sans texte ni son, pour le montage ; temps de départ dans la voix : 6,15 ; 14,85 ; 25,62 s, voir `film7.py`), envoyés, EN ATTENTE de son avis. Images fixes refaites, EN ATTENTE de son avis : 1, 3a (gros plan claquettes), 3b (Yanis bras croisés), 4.
- **Règles de cette vidéo (1/01, 12 h 55) :** buée = petit nuage court et léger devant la bouche, qui disparaît vite, jamais un filet de fumée (`nuage` dans `froid2d.py`) ; gants du gardien bleus (en rose, on dirait de la peau) ; aucune lumière verte sur les visages (`lumiere_froide`, `style7.py`) ; ombre douce sur les maillots, pas de carré noir ; pas de traits noirs entre les mèches du front ; torse des joueurs droit (`pose_droit`).
- Image 6 : Kilyan envoie une capture plus nette de la carte.

- **1/01, 17 h 45 : « Azy fait tout »** = « go » pour animer 1, 3a, 3b et 4 et finir la vidéo. Plans : `plans_b7a.py` (`a_debut`, `a_gard0`, `a_claq`, `a_yanis`, `a_bonnet`, `a_bonnet2`, `a_yanis2`). Montage : `montage7.py SORTIE.mp4` (29,6 s). Musique `musique-glacons.mp3` (`musique7.py`). `cheville7.py` : tache rouge à la cheville. L'appli : ancienne capture, la plus nette n'est pas arrivée.

## Refaire les images (1/01)
- `ln -sfn DEPOT /tmp/studio`, créer `/tmp/b7/at`, `/tmp/b7/st`, `/tmp/b7/cv2`, lier `plans_b7.py` en `/tmp/b7/plans.py`, copier les `.sh` dans `/tmp/b7/`.
- City : `at.sh city`, puis `calc.sh b_debut b_gardien b_yanis b_bonnet b_fin` (environ 3 min par plan). Couverture : `calc.sh k_gele`, puis `mont_couv1.py`.
- Tram : atelier à part, `at.sh bus`, `apercu_t.sh 1080`, arrêter l'atelier, `style_b7.sh b_tram`.
- Textes, givre, foule, téléphone : `images_b7.py /tmp/b7/st SORTIE`.
- `plans_b7b.py` (Yanis, bonnet), `plans_b7t.py` et `tram.py` (tram), `sourcils_b7.py` (sourcils fins, copie pour cette vidéo seulement).

## Outils
- `../3d/persos/froid.py` : doudoune et capuche serrée, posées par-dessus Sofiane. Le perso validé ne change pas.
- `plans_b7.py` : plans 3D (filet, glaçons, panneau). `froid2d.py` : givre au sol, brume, buée, foule. `images.py DOSSIER SORTIE 3` : titres et vrai logo ; le dernier nombre est la température.
- `plans_couv.py` et `couvertures.py` : les deux couvertures (le dernier nombre est la température).
- Lumière dessinée de côté (`lumiere=LUD` dans le plan) : une ombre nette d'un côté du visage. La capuche ne jette plus d'ombre sur les yeux ni la bouche (`encrage.py`, `capuche`).
