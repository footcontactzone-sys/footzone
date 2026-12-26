# Style visuel validé : images / carrousels FootZone (21/12/2026)

> Validé par Kilyan (« J'aime celle-là ») à partir du carrousel du concours v2. C'est le **modèle à réutiliser pour tous les futurs visuels** : concours, annonces, nouveautés, promos.
> Fichiers de base : `carrousel/slides2.html` (modèle HTML) et `carrousel/shot2.js` (export PNG 1080×1350 avec Playwright).
> Exemple final : branche media, `media/concours-v2/concours-v2-1..5.png`.

## Inspiration
Les posts promo de Decathlon et Intersport : **un seul message par image**, peu de texte, un mot clé dans un bloc de couleur, des étapes numérotées, la valeur du lot bien visible et de petites mentions légales en bas.

## Couleurs (FootZone + promo)
- **Base FootZone** : noir nuit `#0c0f14`, vert `#22c55e` (numéros, validations, « gagnants »), vrai logo posé sur fond sombre et jamais recoloré.
- **Promo / gratuité** : dégradé rouge-orange `#f97316 → #ef4444 → #dc2626` sur la couverture et l'appel à l'action, jaune `#fde047` pour surligner.
- **Contraste** : cartes et étiquettes en blanc `#fff` avec du texte noir nuit.

## Typo
- Titres : **Inter Display Black (900)**, interlettrage négatif (-2px), en MAJUSCULES courtes.
- Texte : Inter 500, avec du **gras 800** sur les mots clés.
- Mentions légales : Inter 500, 22-26px, en semi-transparent.

## Composants
- **Bloc surligné** sur le mot clé (`.blk.red / .wh / .yl`), comme leur « 19 DÉCEMBRE ».
- **Étiquette blanche penchée** (-1,5°) avec une ombre rouge décalée pour les questions (« Comment participer ? »).
- **Étapes numérotées** : rond vert avec le chiffre, phrase courte.
- **Encart « ! »** jaune pour la condition importante.
- **Cartes blanches** (rayon 30px) pour comparer (Prix 1 / Prix 2).
- **Jauge** dégradé jaune → rouge avec des paliers en ronds verts.
- **Puces sombres** pour les barèmes (« But +2 »).
- **Vraies captures de l'appli** dans un téléphone penché (noms et visages floutés).
- **Pastille de page** « 1 / 4 » en haut à droite.

## Structure type d'un carrousel (5 images)
1. **Couverture** : promesse plus visuel (« À GAGNER 2 MAILLOTS »), fond promo en diagonale sur blanc, logo en haut, dates, « 100 % GRATUIT », astérisque légal.
2. **Comment ça marche ?** : 3 étapes, une capture réelle, l'encart « ! ».
3. **Ce que tu gagnes / ce que ça t'apporte** : cartes.
4. **Conditions / calendrier** (jauge, dates, égalité).
5. **Appel à l'action** : « footzone.app » en bloc blanc penché, « Lien en bio », « Tague 3 potes », logo, mentions.

## Règles
- Toujours partir de **ce que le joueur y gagne** (voir MARKETING.md).
- Aucune fausse promesse ; conditions écrites (astérisque et règlement).
- Pas de logo de club, pas de visage de pro, pas de noms de proches.
- Pas de thème de Noël en dehors du 24 et du 25/12.

## Usage (21/12/2026)
Testé en vidéo motion design (motion/m.html) : **on préfère ce style en photo** (posts, carrousels). Les vidéos restent sur le format animé avec Mehdi et des galères.

## Ajouté le 26/12 (Kilyan) : les persos 3D font partie de l'image de marque
- **Toujours mettre nos persos 3D validés dans les photos et carrousels**, un différent par photo quand c'est possible, avec une expression qui colle au message (Mehdi fier avec les maillots, Karim pas convaincu devant « Comment participer ? », toute la bande pour « Plus on est »).
- Modèle à jour : `carrousel/slides3.html` + `node shot3.js DOSSIER`. Persos détourés prêts : `carrousel/persos/` (transparents). Pour en détourer d'autres : `carrousel/decoupe.py` (image finale + masque « Object Index » recalculé en 1 échantillon, environ 1 min).
- **Toujours deux formats** (Kilyan, 26/12) : 1080 x 1350 pour Instagram et Facebook, **1080 x 1440 (3:4) pour les photos TikTok**. PAS du 9:16 : TikTok rogne les photos 9:16 au centre en 3:4 (240 px perdus en haut et en bas, mesuré sur ses enregistrements d'écran du 26/12). Modèle : `carrousel/slides3-tiktok.html` (`node shot3.js DOSSIER 1440 slides3-tiktok.html`).
- **Zone sûre des photos TikTok** (sur 1080 x 1440) : textes entre y = 122 et 1372, à gauche de x = 945 sous y = 900 (boutons), rien en haut à droite entre y = 145 et 215 (TikTok y met « 1/5 », donc pas de compteur à nous).
