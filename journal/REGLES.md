# Toutes les règles de Kilyan (regroupées le 23/12/2026)
Il n'aime pas se répéter : relire avant chaque vidéo. Détails dans `../references/` (BASE, ACCROCHES, VRAIE-VIE, MARKETING, STYLE-VISUELS).

## Le début
- **La voix de Mehdi part à la première image.** Jamais de scène muette au début (23/12 : « il parle trop tard, on a déjà perdu l'audience »).
- 1re image = action + gros titre. Le titre = la première phrase de Mehdi, écrite en entier.
- La phrase d'accroche parle à quelqu'un qui ne connaît pas FootZone : tu, ton pote, ton groupe. Drôle, exagérée, un peu choquante. Jamais un titre d'émission.
- Pas trop rapide : environ 0,8 à 1 s par plan. Pour gagner du temps, on enlève un plan, on n'accélère pas.
- FootZone et « appli gratuite » avant 8 s. « footzone.app » visible du début à la fin.

## La voix et les textes
- Voix : Mehdi (ElevenLabs, eleven_v4), jamais de « ! » dans le texte envoyé. Les mots forts sont montés à la main au montage.
- **Les sous-titres disent exactement les mots de Mehdi**, dans l'ordre, au bon moment. Pas de phrase d'affiche pendant qu'il parle.
- La voix passe toujours devant la musique. Un peu plus forte sur les blagues.
- « Footzone point app » à la fin : musique coupée, chaque mot au même volume (le « app » sort souvent trop bas).
- Ton : faux JT, surnoms en cascade, stats absurdes, mangas et jeux vidéo, questions au public. Argot : wesh, sah, wallah, miskine, frère, hein. « Zarma » relance ou termine une phrase, jamais seul.
- Dire **city**, jamais « five ». Ne pas parler de La Réunion.
- 24 et 25 décembre : ni « wallah » ni « zarma ». Noël seulement ces deux jours-là : beaucoup de joueurs sont musulmans.
- Pas de fausse promesse. Joueurs inventés : petite mention « Exemple ».
- « Pas besoin de télécharger : tu cliques sur le lien et t'es dedans en 10 secondes. »

## L'image
- Tout passe en 3D : persos, décors, objets. Le 2D ne marche plus.
- On doit comprendre que c'est une vraie appli dans la vraie vie, pas un jeu ni un dessin animé : au moins un vrai plan filmé, un vrai téléphone, le vrai écran de l'appli.
- Téléphone grand (environ 80 % de la largeur), toujours à la même place. Rien d'écrit sur l'écran. Un seul défilement. L'élément cité est au milieu et ne bouge pas.
- Toujours prendre les derniers persos de la branche studio.
- Vrais décors variés (city, rue, snack, salon, vestiaire). Fonds abstraits réservés aux pubs. Jamais quelqu'un qui dort dehors.
- Le gros titre ne cache jamais un dribble ni un visage. La voix nomme le vrai geste.
- Quand Mehdi parle en voix off, aucun perso ne bouge la bouche. (Complété le 30/12 : voir « Les persos parlent avec leur propre voix ».)
- Vrai logo FootZone, jamais redessiné. Pas de gros contour noir autour des textes.
- Pas de visage de joueur pro, pas de logo de club ni de marque.
- Sous-titres assez hauts pour ne pas être cachés par la légende TikTok.

## La fin
- Une affiche de fin neuve pour chaque vidéo.
- **La dernière image sert de couverture** : scène forte + gros titre + logo + footzone.app, tout entre y 240 et y 1680, tenue environ 2 s.
- « Envoie ça à… » ou une question qui fait commenter.

## Le son
- Vine boom et « snipe » (avec flash blanc) sur les punchlines, « ahhh » dans un blanc. Le « ahhh » et « allez ferme ta gueule » sont deux sons séparés.
- Musique adaptée à chaque vidéo, style quartier. Pas de musique protégée.
- Chaque bruitage a un effet à l'image.

## Durée, horaires, publication
- 20 à 30 s, c'est bien. Au moins 4 h entre deux vidéos.
- 18 h en semaine. Vacances : on teste aussi 13 h.
- Toujours préparer la prochaine vidéo à l'avance.
- Donner les textes des 3 réseaux et les commentaires à épingler avec la vidéo.

## Photos et carrousels
- Style promo validé : `../references/STYLE-VISUELS.md` et `../carrousel/slides2.html`. Réservé aux images, pas aux vidéos.

## L'appli
- Chaque nouvelle fonction met à jour, dans la même PR : l'assistant (`KB_PLUS`), « Quoi de neuf » (`fz_nouveautes`) et la visite guidée si besoin.
- Monter la version du cache dans `sw.js` à chaque changement.

## Ajouté le 23/12 à 21 h 40 (course de la bûche)
- **Bras** : continu de l'épaule à la main sur toutes les images. Regarder chaque dessin d'un plan où un perso plie les bras, en grand, pas seulement une planche en petit. Lancer `3d/verif_manches.py` avant.
- **Course** : toujours le trot validé (torse à 12°, `mouvements/trot.py`). Quand il court, il souffre un peu mais il n'a jamais l'air énervé (`peine(k)` dans `buche3d/course_buche.py`).
- Quand un plan est refusé : recalculer seulement ce plan, le montrer, puis refaire la vidéo avec la même voix et le même montage.

## Ajouté le 24/12 (épaules)
- Bras levé : épaule ronde et pleine qui monte avec le bras, pour tous les persos. C'est fait dans la base commune (`3d/BASE-OFFICIELLE.md`), ne pas le refaire.
- Un seul calcul 3D à la fois.

## Ajouté le 24/12 (mains au repos)
- Pouce du côté de l'index, un peu écarté, sans petit trou noir ; 4 doigts séparés par un seul trait fin, un peu pliés. C'est fait dans la base commune (`3d/mains_repos.py`), ne pas le refaire.
- Toujours vérifier gauche et droite, paume et dos, avec de vraies photos : bras qui pend, la paume est vers la cuisse et le pouce devant.
- Poing, main ouverte et main à moitié ouverte : remis dans le bon sens le 25/12 (`3d/BASE-OFFICIELLE.md`). Ne pas les refaire. Les vidéos finies ne sont pas recalculées.

## Ajouté le 25/12 (gestes : consigne de Kilyan à 16 h 12, remplace celle de 15 h)
- **Gestes simples et fluides, pas de danse** : pieds fixes, aucun balancement des hanches ou des épaules, aucun rebond sur la musique.
- **Un seul geste clair par phrase**, avec un départ et un arrêt en douceur, puis il tient la pose. Quand il ne fait rien : une légère respiration et un clignement des yeux.
- 24 vrais dessins par seconde pour tous les persos qui bougent (s'il faut choisir faute de temps : Mehdi d'abord). Jamais de boucle courte, jamais de saut entre deux poses, jamais de flash pour cacher un changement.
- Un perso qui arrive entre en marchant dans l'image : il n'apparaît pas d'un coup, il ne saute pas.
- Ballon : toujours calé avec `mouvements/touches.py` (le pied le touche sans entrer dedans).
- Outil prêt : `concours3d/jeu.py` (trajet doux, sens des mains, respiration, `Pote` = arrivée en marchant). Avant tout calcul : tâche `"verif":1` de `atelier.py` (rien ne se traverse), puis un brouillon animé : `PETIT=540 python3 atelier.py DOSSIER style` et `monte.py … --extrait 0-5,7.33-9.38`.
- Karim qui stresse : pas de gros points sur la joue. Une étiquette ou un prix est toujours entier dans l'image.

## Ajouté le 26/12 (demande de Kilyan, images STMG) : à contrôler sur CHAQUE image avant de l'envoyer
- **Zoomer sur toutes les mains**, une par une : 5 doigts, phalanges visibles, ongles discrets, pas de tache violette, rien de mou, et le **pouce du bon côté** (main posée à plat, dos vers nous : le pouce est vers le milieu du corps).
- **Colliers, cordons, sifflets et sacs ne traversent jamais les habits**, ni une table, ni une feuille : `3d/verif_croise.py` (`liens`, appelé aussi par `verifie`), puis zoom sur le cou.
- Une main touche vraiment ce qu'elle tient : le feutre touche la feuille, les doigts pincent le paquet, les mains sont posées sur les cheveux, les coudes sur la table.
- Une main qui tient un téléphone de près n'est pas réussie pour l'instant : poser le téléphone sur une table.
- Textes : rien ne déborde du téléphone. Sur la 1re image, seulement le gros titre ; les sous-titres viennent après, au-dessus du téléphone.
- « Montre-moi » veut dire : images corrigées + zooms sur les mains et le cou, et on attend son accord avant le montage.

## Ajouté le 29/12 (demandes de Kilyan sur la semaine du 29/12)
- **Images fixes qui zooment = « c'est pas trop ça ».** Les persos bougent pour de vrai : un geste clair par phrase, entrée en marchant, vrai dribble. Outils : `../semaine1/anim.py`, `gestes*.py`, `anime.py` (voir `../semaine1/LISEZMOI.md`). Si le temps manque : gestes sur les plans importants, images fixes pour le reste.
- **Téléphone tenu par un perso : un vrai smartphone noir, caméras au dos** (`tel_main`, base commune). Le brun faisait « portefeuille ».
- **Jamais de fond vide derrière un objet** (boîte, assiette…) : un vrai décor de pièce, un peu flou (`../semaine1/flou.py`, cuisine et salon dans `decor_int.py`).
- **Avant de calculer, récupérer les corrections de « Persos 3D »** sur la branche studio (`git pull`), puis relancer le programme.
- Concours : écrire « répliques de maillot » dans les légendes, comme dans le règlement (version supporter, jusqu'à 85 €).
- Une vidéo finale = le son + la couverture, envoyée la veille au soir ; il la regarde avant de dire « go ».
- **City jamais vide** (29/12, 9 h 13 : « Je trouve le City trop vide j'ai pas fait 20 personnages pour rien ») : dans tous les plans au city, mettre les persos validés derrière la scène (joueurs, gens qui attendent, clients du snack). Outil : `../semaine1/foule.py`, places dans `../semaine1/placement.py`. Un perso de la scène n'est jamais aussi dans le fond.
- **Fin des vidéos** (30/12, 15 h) : plus de logo sur fond sombre comme dans le recruteur et la daronne. La fin se passe dans la scène, avec le logo et footzone.app bien lisibles dans le décor (« 2027 » : Kévin seul sur son canapé, feux d'artifice derrière, logo sur le dossier bleu). Une fin différente par vidéo. À refaire : daron, tribunal, concours.
- **Fin des vidéos, suite** (30/12, 20 h 36) : footzone.app écrit **une seule fois** à la fin : la petite ligne du haut (« footzone.app, appli gratuite ») disparaît quand le panneau arrive. De l'air autour du titre. Les mentions (« Gratuit, sans achat ») au-dessus de la légende TikTok (jamais sous y 1500). Un perso assis ou posé au sol a toujours son ombre dessous (`ombres_sol` dans le plan). Personne du public n'a le visage coupé par un autre. Quand on regarde un objet, tête et yeux vont sur cet objet, et on voit les yeux.
- **1re image** (30/12, pour « 2027 ») : gros plan net sur l'objet qui pose l'énigme, tout le reste flou, zoom lent, avec le gros titre ; le perso arrive au plan suivant, avant 2 s. Un seul silence de 0,7 s juste avant la chute, puis le boom.
- **Les persos parlent avec leur propre voix** (30/12, 15 h 47). Quand Mehdi est en voix off, leurs bouches restent fermées. Une voix fixe par perso (la liste validée est dans `../references/VOIX.md`), 2 ou 3 voix par vidéo, jamais deux en même temps, sous-titres d'une couleur par perso.
- **Ordre de travail en 6 étapes, avec son « go » à chaque étape** (1/01, à partir de « 1 degré ») : voir « Notre façon de travailler » dans `../references/METHODE-EGO.md`. Aucune 3D animée avant une image fixe de chaque plan validée.
- **Conseils aux créateurs, appliqués chez nous** (1/01, 10 h) : deux séries actives maximum (« Les galères du city », remakes 3D), 2 à 3 vidéos par semaine en janvier, effort sur la 1re image, le titre et la 1re phrase, phrases inutiles coupées avant la 3D, une idée par semaine hors du foot, une vidéo par lundi qui répond aux commentaires, sources notées dans `SOURCES.md`. Détail : `../references/METHODE-EGO.md`.
- **Style encre et points sur les joueurs, toujours** (1/01, 10 h 18 : « on ne voit plus le style encre et points sur les persos »). `peau='simple'` est réservé aux seconds rôles (`encrage.SECONDS` : daron, daronne, gérant, arbitre, recruteur, petit frère) ; c'est réglé tout seul dans `anim.py` et `atelier.py`. Dosage **MOYEN** par défaut (ne pas mettre `scene='calme'` sur un joueur) ; 19 ans et moins en LÉGER, tout seul (Yanis, Lucas, Nassim, Fatou, petit frère).
- **Visage en gros plan** : une ombre nette d'un côté, des petits points **seulement au bord de cette ombre**, 2 à 4 petits traits selon l'expression. Lumière dessinée de côté (`lumiere=(-.85,.60,.40)`), `grain=.7` en très gros plan. Fond peu flou (2 à 3 pixels) : on voit les points et les couleurs décalées du décor. Sourcils mats. Référence à comparer avant d'envoyer : colonne MOYEN de `../3d/encrage_essai.jpg`.
- **Daron et petit frère : encre et points aussi** (1/01, 10 h 55 ; validé à 15 h 18 : « le style me va »). Daron en MOYEN, petit frère en LÉGER, ombre de la couleur de leur peau, pas de trait foncé sur les joues, points et raies sur le visage seulement (ni mains, ni oreilles, ni habits). Peau simple : seulement daronne, gérant, arbitre, recruteur.
- **Aucun plan du city avec un terrain vide** (1/01, 15 h 18) : les autres joueurs sont derrière sur TOUS les plans, gros plans compris. Ils regardent l'action et **réagissent** quand il se passe quelque chose (petit pont : mains sur la tête, bras levés, ils crient). À vérifier sur une planche avant chaque envoi.
- Bras d'un perso de face : l'écarter sur le côté, qu'on voie l'avant-bras, le poignet et les 5 doigts. Jamais la main collée à la manche.
- **Arbitre et gérant : encre et points en MOYEN aussi** (1/01, 16 h 28), comme tous ceux qu'on voit en gros plan. LÉGER pour les 19 ans et moins. Peau simple : seulement daronne et recruteur.
- **Mains, bras et habits regardés de près AVANT de calculer** (1/01, 16 h 28). Pas de traits noirs sous les bras, pas de tache ni de bord déchiré aux manches, pas de pointe de tissu. Outil : `../semaine1/habits.py`, lancé tout seul quand le travail contient `"propres":1`. Un objet tenu (carton, téléphone) ne rentre jamais dans le maillot : regarder le geste image par image.
- **Sourcils fins, à vrais poils, pour Moussa, Karim et Enzo** (`SOURCILS` dans `habits.py`) : le sourcil levé fait un seul arc, pas une chenille.
- **Une publication = une seule conversation.** Le 1/01, le daron est parti à 17 h 51 d'une autre conversation alors qu'il était prévu ici à 18 h. Toujours regarder l'historique de Windsor juste avant de publier.
- **Nez visible sur tous les persos** (1/01, 17 h 49) : arête, bout, narines et ombre d'un côté (`nez_relief`), de face, de trois quarts et en plan large ; plus simple pour les joueurs derrière. Ni nez énorme, ni gros trait noir.
- **Nez (2/01, 12 h 02)** : les ombres du nez sont de la couleur de la peau de chaque perso, un peu plus foncées, **jamais rouges**. **Chaque perso garde sa propre forme de nez** (celui de Moussa est large). Outil : `semaine1/habits.py`, `nez_forme` (suit `machoire['nez']`) ; essai 2 : `semaine1/encre/nez-essai-2.jpg`, attend son « go ».
- **Actions animées avec Kling** (1/01, 22 h 25 : « Elle est lente, faudra faire plus rapide, et de vrai scénario, et le décor habituel de FootZone ») : action rapide (2 à 3 s, pas 5), toujours dans un vrai scénario, et dans le city habituel plein de persos, pas un décor à part.
- **Aucun crédit Kling dépensé sans un scénario validé** (2/01, 9 h 31). Sur une action : le gant touche vraiment le ballon, les deux gants ont la même couleur, on ne fête un but que si le ballon est au fond du filet et le gardien battu, et une main posée au sol montre ses doigts.
- **Format « Le dernier du classement » : expliquer le classement dès le début** (2/01, 12 h 17, enregistré à sa demande à 12 h 26). Ne jamais dire « classement FootZone » tout seul : des gens ne connaissent pas. Dire que c'est le classement des meilleurs joueurs de city, qu'il s'appelle « classement FootZone » et qu'il est sur une appli. Valable pour tous les épisodes. Modèle : « C'est le classement Footzone qui le dit, l'appli qui classe les meilleurs joueurs de city. »
