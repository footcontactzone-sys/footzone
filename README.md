# Studio FootZone — sauvegarde des outils de montage
> **Nouvelle conversation ? Commencer par `journal/A-LIRE-EN-PREMIER.md`** : état du projet, règles, calendrier, tout ce qu'on a fait.

Branche de secours : scripts, réglages, mèmes et bruitages des vidéos.
À chaque nouvelle vidéo ou nouvel outil, Claude commit ici. Au début d'une session, si l'espace de travail est vide : `git clone -b studio` puis reprendre.
- montage/make.py <config.json> : plans réels + sous-titres CapCut + mèmes dans les blancs de voix + vine boom / ahhh + musique synthétisée
- montage/jt.json, ar.json : JT du city (grève), Avis de recherche (ballon)
- Les vidéos finies sont sur la branche media.
- anim/engine.js : moteur d'animation (city de nuit, immeubles, snack, graffiti LYON, grillage fermé, projecteurs, persos à identité stable, marche depuis le portail, jongle synchronisée au pied)
- anim/render.js : `node render.js scene.js out.mp4 durée [son.wav]` ; anim/test.js = scène de test

## Règles de Kilyan (à appliquer à TOUTES les vidéos)
- Passage en 3D : lire `references/VRAIE-VIE.md` avant chaque script. La 3D raconte la galère, le filmé montre l'appli. On doit comprendre que c'est une appli dans la vraie vie, pas un jeu ni un dessin animé.
- Storytelling et montage : `references/METHODE-EGO.md` (analyse du youtubeur EGO : structure, voix, zooms, silences, et comment l'appliquer à FootZone, ArcVerse VI et Corbuse).
- Voix de Mehdi devant : musique basse (mgain 0.16) + ducking fort sous la voix.
- Mots qui auraient eu un « ! » : volume monté au montage (bgain 1.9) — liste `boost` dans chaque config, à remplir à chaque vidéo.
- Vine boom à l'arrivée de chaque mème ; « ahhh » en entier dans un blanc de 2 s.
- Animation (anim/engine.js) dans chaque vidéo, mélangée aux vrais plans.
- Une affiche de fin DIFFÉRENTE par vidéo (anim/sc/end_*.js : texte, couleur, persos, caméra) — jamais la même.
- Quand l'appli montre des messages, notifs ou joueurs qui rejoignent : ils doivent être VISIBLES à l'image (cf. anim/sc/join.js), pas seulement entendus.
- montage/fixfilm.py : remonter la voix d'un film déjà monté + remplacer l'affiche de fin.
- Les 3 films de lancement (match, débat-messages, roulette-actu) d'origine sont LA référence validée pour les vidéos qui montrent l'appli : faux messages, notifs et joueurs qui rejoignent visibles DANS le téléphone. Ne pas les retoucher.

## anim2/ = moteur ACTUEL (07/12 soir) — c'est lui qu'on utilise
- engine.js : décor 3D (immeubles en volume, balcons, lampadaires, snack à store rayé, arrêt C17, grillage, projecteurs, nuit sans lumière via DARK)
- toon.js : persos détaillés façon ép. 14, distribution FIXE (CAST : yanis, karim, presentateur, ilyes, rayan, lina, sofiane)
- ep.js : habillage ép. 14 (pastille, accroche Anton, sous-titres avec mot surligné, note en pastille, VUE APPLI, téléphone + carte dessinés, notifs, mèmes avec vine boom), affiche de fin avec le VRAI logo (logo_pin.png, logo_word.png)
- build.py <config> <scenes.js> <out.mp4> (audio.py = son : voix devant, mots montés, boom/ahhh, musique ElevenLabs)
