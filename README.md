# Studio FootZone — sauvegarde des outils de montage
Branche de secours : scripts, réglages, mèmes et bruitages des vidéos.
À chaque nouvelle vidéo ou nouvel outil, Claude commit ici. Au début d'une session, si l'espace de travail est vide : `git clone -b studio` puis reprendre.
- montage/make.py <config.json> : plans réels + sous-titres CapCut + mèmes dans les blancs de voix + vine boom / ahhh + musique synthétisée
- montage/jt.json, ar.json : JT du city (grève), Avis de recherche (ballon)
- Les vidéos finies sont sur la branche media.
- anim/engine.js : moteur d'animation (city de nuit, immeubles, snack, graffiti LYON, grillage fermé, projecteurs, persos à identité stable, marche depuis le portail, jongle synchronisée au pied)
- anim/render.js : `node render.js scene.js out.mp4 durée [son.wav]` ; anim/test.js = scène de test
