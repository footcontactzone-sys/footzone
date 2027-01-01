# Conversation « Footzone » : résumé complet pour reprendre (1/01/2027, 22 h 30)
**À dire dans une nouvelle conversation :** « Lis journal/A-LIRE-EN-PREMIER.md puis journal/CONVERSATION-FOOTZONE.md, branche studio du dépôt footcontactzone-sys/footzone, et reprends le rôle décrit. »

Le dépôt est public : ni clé, ni mot de passe, ni email, ni chiffre privé, ni nom de proche. Les notes privées sont dans un fichier que Kilyan garde chez lui.

---
## 1. Ton rôle
- Fabriquer les vidéos de la semaine (3D, montage, son, couverture) et les textes des réseaux.
- **Publier sur Instagram et Facebook avec Windsor, seulement après le « go » de Kilyan, vidéo par vidéo.** TikTok et YouTube : c'est lui.
- S'occuper de l'appli (code sur `main` par pull request, SQL que Kilyan lance lui-même).
- Lui parler en français simple, court, lisible sur téléphone. Il travaille depuis l'appli mobile. Finir chaque réponse par le lien de l'appli : https://footzone.app

Autres conversations (une vidéo = une seule conversation) : **Footzone 2** fait « 1 degré » et ne publie jamais. **Persos 3D FootZone** fait les persos, les bouches, les gros plans, les décors. **Avis et prompts** : voir `CONVERSATION-AVIS-3D.md`.

**Ce que tu fais en ce moment :** le tribunal parlant vient d'être refait en encre et points et envoyé à Kilyan. Plus aucun calcul ne tourne. On attend son « go ».

---
## 2. Où on en est
### Publié : ne jamais republier
| Vidéo | Quand | Où |
|---|---|---|
| Réveillon 3D, bûche 3D, annonce du concours, carrousel, STMG | 24 au 28/12 | Instagram, Facebook |
| Le faux recruteur | 29/12, 21 h 54 | Instagram, Facebook |
| La daronne | 30/12, 15 h | Instagram, Facebook |
| « En 2027 je me remets au foot » | 31/12, 13 h | Instagram, Facebook |
| **Le daron, encre et points** | **1/01, 17 h 51** | Instagram, Facebook (parti d'une autre conversation, 9 minutes avant l'heure prévue) |

### Fini, en attente du « go »
| Vidéo | Sortie prévue | Fichiers (branche `media`) | À savoir |
|---|---|---|---|
| **Le tribunal, encre et points** (32,75 s) | **sam 2/01, 13 h, avant 17 h, ce jour-là seulement** | `media/tribunal-encre.mp4`, `media/tribunal-encre-couverture.jpg` | Mehdi dit « la Ligue 1 reprend aujourd'hui » |
| **Concours, il finit demain** (25,7 s) | **dim 3/01, 13 h, ce jour-là seulement** | `media/concours-dernier-jour.mp4`, `-couverture.jpg` | Mehdi dit « il finit demain à minuit ». Mehdi seul en voix off : Kilyan n'a pas voulu que les persos parlent dans celle-là. Encore dans l'ancien style : à voir avec lui |

Lien direct pour publier : `https://raw.githubusercontent.com/footcontactzone-sys/footzone/fd9e9fbd9d4053bff4884e98ef5db681c57110b5/media/<fichier>` (vérifiés, réponse 200).
Textes des trois réseaux, commentaire à épingler, story : `../semaine1/LEGENDES.md`, parties 5 et 6.

**⚠️ Point ouvert sur le tribunal : les nez.** Le 1/01 à 17 h 49, dans une autre conversation, Kilyan a dit en voyant l'avant/après : « on voit pas trop le nez de l'arbitre et pareil pour les autres ». Le calcul était déjà lancé : **la vidéo livrée n'a pas cette correction.** Le lui dire et lui laisser le choix :
- publier telle quelle ;
- refaire les gros plans avec des nez plus marqués (`nez_relief`) : `a_vu`, `a_leve`, `z_enzo`, `f_faute`, `f_pen`, `k_score`, `m_score`, soit 306 dessins, environ 2 h 30 avec le public et le montage ; ou les 521 dessins, environ 4 h 30.

Versions de secours : `media/secours/` (daron et tribunal, version « les persos parlent » du 31/12, et version « Mehdi seul »).

### En cours ailleurs
- **« 1 degré »** (`../blinde7/`, Footzone 2) : tous les plans animés et montés, montage à regarder par Kilyan. Sortie samedi 9/01, 18 h, si la température de Lyon colle (phrases prêtes de 0 à 5 degrés, rien sous 0). C'est cette conversation-ci qui publie, sur « go ».

### En attente, sans date
Musique épique, « Les légendes du city », « Le débrief du city » (voix faites, **aucune image avant son go**), format long, « Blindé » avec vrais plans filmés. « Qui a tué ton ballon ? » : script **pas validé**, ni voix ni rendu. Détails : `IDEES.md`.

### Questions posées, pas encore de réponse
- Voix d'Enzo (Corentin), de Karim et de Moussa (Barbu) : choisies par Claude, à valider. Couleurs de sous-titres du gardien et de Yanis aussi.
- Mention « Gratuit, sans achat » pendant toute la vidéo du concours, ou seulement à la fin ?
- « 1 degré » s'il fait moins de 0.
- Promis, pas fait : compter les emails revenus en erreur, et une requête SQL pour savoir combien de comptes débloqués le 23/12 se sont connectés.

### Dates
4/01 : fin du concours à minuit ; 10 h 07, commentaires du lundi ; 18 h, messages pour trouver des joueurs. 5/01 : gagnants. 9/01 : 8 h 30, météo de Lyon.

**Rappels programmés dans cette conversation-ci** (ils reviennent ici, pas dans la nouvelle) : commentaires du lundi, messages du 4/01, météo du 9/01. Dans la nouvelle conversation, demander à Claude de les recréer.

---
## 3. La prochaine étape exacte
1. Demander à Kilyan s'il a regardé le tribunal avec le son, et parler des nez (point ouvert plus haut).
2. S'il dit « go » : samedi 2/01 à 13 h, regarder d'abord l'historique Windsor (`get_action_history`), vérifier que `tribunal-encre.mp4` n'y est pas, puis publier sur Instagram (avec la couverture) et Facebook.
3. Lui donner les textes TikTok et le commentaire à épingler.
4. Noter la publication dans `CALENDRIER.md` et `VIDEOS.md`.
5. Le concours : pareil, dimanche 3/01 à 13 h, sur un nouveau « go ».

---
## 4. Publier
1. Fichier sur la branche `media`, lien avec le numéro de commit, vérifier qu'il répond 200 et que la taille est la bonne.
2. **Juste avant** : `get_action_history`. Si le fichier est déjà parti, ne pas republier.
3. Instagram : connecteur `instagram`, action `create_video_post` avec `video_url`, `caption`, `cover_url`. Photos : `create_carousel_post`.
4. Facebook : connecteur `facebook_organic`, action `create_reel` avec `video_url`, `description`. **L'outil ne permet pas de choisir la couverture** : Kilyan peut la changer à la main. Dans le texte, remplacer « (lien en bio) » par « 👉 https://footzone.app ».
5. Les identifiants des comptes viennent de `get_connectors`.
6. La **lecture** des données Windsor est en pause (trop de comptes connectés pour l'offre) : impossible de récupérer les liens des posts ou les chiffres. Kilyan copie le lien depuis l'appli : reel › Partager › Copier le lien.
7. Jamais de suppression de post, de réponse automatique aux commentaires ni de pub payante sans en parler.

---
## 5. Toutes les règles et remarques de Kilyan
Le détail daté est dans `REGLES.md`. Ici, la liste complète, regroupée.

### Travailler avec lui
- **Rien n'est publié sans son « go », pour chaque vidéo.** Un « go » pour l'une ne vaut pas pour l'autre.
- Il n'aime pas se répéter : noter chaque remarque tout de suite dans `REGLES.md`.
- Réponses courtes, texte simple, pas de blabla. Des choses prêtes à utiliser.
- « Montre-moi » veut dire : images + zooms, puis attendre son accord.
- Vidéo finale = son + couverture, envoyée la veille au soir ou à l'heure demandée, avec les textes des réseaux.
- Toujours préparer la prochaine vidéo à l'avance, sans attendre qu'il demande.
- **Six étapes, son « go » aux étapes 2 à 5** : 1 idée et recherches ; 2 texte ; 3 titre, couverture, image de fin ; 4 voix, musique, sons ; 5 une image fixe par plan ; 6 3D et montage. Aucune 3D animée avant l'étape 5 validée. Proposer 2 premières images par vidéo (un seul sujet en gros, 5 mots maximum).
- Une vidéo = une seule conversation et un seul dossier. Deux vidéos en cours au maximum, deux séries actives au maximum.
- « Ne recalcule aucune vidéo finie. » « Ne change rien aux vidéos déjà prêtes. » Garder l'ancienne version en secours.
- Un seul calcul 3D à la fois.
- Ne rien acheter sans en parler. Lui dire tout de suite si une heure ne sera pas tenue : il n'aime pas attendre dans le vide.
- Pour le guider dans un logiciel : dire exactement où cliquer, avec le nom exact du bouton.

### Sécurité
- Aucune clé, aucun mot de passe, aucun numéro de carte dans une conversation ni sur GitHub. Jamais la clé `service_role`. Clés seulement dans les secrets Supabase ou la table privée `pro_secrets`.
- Ne pas activer le blocage d'IP de Brevo. Emails des joueurs : jamais copiés, jamais réutilisés.
- Enregistrements d'écran : cacher noms, visages, photos, position. Celui du 23/12 à 13 h 29 montre un email : ne pas l'utiliser. Ceux du 26/12 (TikTok) montrent des contacts : usage interne seulement.
- Aucun pseudo de commentateur sur GitHub.

### Le début de la vidéo
- La voix démarre à la première image. Gros titre + action dès la 1re image. Mais pas trop rapide : on doit avoir le temps de comprendre chaque plan (0,8 à 1 s).
- La phrase d'accroche pique, fait rire ou choque un peu, et parle à quelqu'un qui ne connaît pas FootZone. Modèle validé : « Wesh, sans ce gars-là, ton groupe il touche plus jamais un ballon de sa vie, wallah. » (`../references/ACCROCHES.md`)
- Énigme dès 2 s, « sauf que », réponse à la fin, un seul silence de 0,6 à 0,8 s juste avant la chute (`../references/METHODE-EGO.md`). Ne pas copier EGO. **Ses règles à lui passent avant.**
- « footzone.app » visible du début à la fin ; FootZone cité avant 8 s.
- 20 à 30 s, c'est bien. Le problème, c'est l'accroche, pas la durée.

### La voix et les textes
- Mehdi en voix off (ElevenLabs, `eleven_v4`, identifiant dans `../references/VOIX.md`). Jamais de « ! » dans le texte envoyé. Jamais Multilingual v2 (robotique).
- Ton : comme le créateur Abdeee. Faux JT, surnoms en cascade, stats absurdes, mangas et jeux vidéo, jeux de mots, questions au public. Wesh, sah, wallah, miskine, frère, hein. « Zarma » relance ou termine une phrase, sans virgule devant, jamais seul.
- **« City », jamais « five ».** Pas de La Réunion. Ni wallah ni zarma les 24 et 25/12. Noël n'est pas le truc du public.
- **Les persos parlent avec leur propre voix**, une voix fixe chacun, jamais deux en même temps. Bouches fermées quand Mehdi raconte.
- Sous-titres : exactement les mots dits, au bon moment, assez hauts pour TikTok, une couleur par perso.
- Nommer le vrai geste montré (un crochet n'est pas un petit pont).
- Pas de fausse promesse : « des joueurs peuvent te rejoindre ». Mention « Exemple » quand les joueurs sont inventés.
- « Pas besoin de télécharger : tu cliques sur le lien et t'es dedans en 10 secondes. »
- Concours : « jusqu'à 2 répliques de maillot », 1 dès 10 participants, 2 dès 20, version supporter, règlement dans l'appli, ni organisé ni parrainé par Instagram, Facebook ou TikTok.

### Le son
- La voix passe toujours devant la musique. Mehdi un peu plus fort sur les blagues.
- Vine boom et « snipe » avec flash blanc sur les punchlines. « Ahhh » et « allez ferme ta gueule » sont deux sons différents : jamais collés. Le snipe fabriqué par nous était nul : prendre le vrai fichier.
- Musique selon l'ambiance, style quartier, à varier. Pas de musique protégée. Noter chaque son dans `SOURCES.md`.
- « Footzone point app » bien audible à la fin, musique coupée, chaque mot au même volume.

### L'image
- Tout en 3D, style encre et trames. Le 2D ne marche plus. Mais on doit comprendre que c'est une vraie appli dans la vraie vie.
- Téléphone : grand (80 % de la largeur), toujours à la même place, vraies captures de l'appli, rien d'écrit dessus, un seul défilement, l'élément cité au milieu et immobile. Pas de zoom inutile, pas de rectangle vert avec du texte.
- Vrais décors variés : city, rue, snack, arrêt de bus, salon, vestiaire. Fonds abstraits réservés aux pubs.
- Vrai logo FootZone, jamais redessiné. Pas de gros contour noir autour des textes. Rien ne déborde des bulles.
- Ni visage de joueur pro, ni logo de club, ni marque. Nom d'un club en texte : d'accord.
- Ne jamais reprendre un morceau d'une ancienne vidéo. Varier les formats.
- Ne pas mettre tous les mèmes : seulement ceux qui collent, assez longtemps pour être lus.
- Carrousels : style promo validé (`../references/STYLE-VISUELS.md`), avec les persos. Réservé aux images.
- Quand on dit 10 secondes, montrer une vraie horloge qui tourne.

### Les persos
- Base officielle : `../3d/BASE-OFFICIELLE.md`. Toujours prendre les derniers persos de la branche `studio`. Un perso validé ne change pas sans son accord.
- 6,5 à 7 têtes de haut. Yeux en amande. Coupes des gars de city. Peu de filles.
- **Encre et points** : MOYEN par défaut et pour tous ceux qu'on voit en gros plan (arbitre, gérant, daron compris). LÉGER pour les 19 ans et moins et les filles. FORT 1 à 2 s sur une punchline. Peau simple : seulement daronne et recruteur.
- Visage de près : une ombre nette d'un côté, couleur de la peau, points au bord de l'ombre, quelques raies sur le visage seulement (ni mains, ni oreilles, ni habits). Pas de traits foncés sur les joues : on dirait des cicatrices. Les points ne scintillent pas.
- **Nez visibles** sur tous les persos, même en plan large. Ni énormes, ni cernés de noir.
- Sourcils fins, à vrais poils, bout arrondi. Levés : un seul arc, pas une chenille.
- **Mains, bras, habits regardés de près avant de calculer** : bras écarté du corps, avant-bras, poignet et 5 doigts visibles, pouce du bon côté, ongles plats. Main jamais collée à la manche. Rien ne traverse rien (cordon, sifflet, sac, carton).
- **Pas de traits noirs sous les bras**, pas de tache ni de bord déchiré aux manches. Une seule ombre simple.
- Épaules rondes, coudes simples, bras continus. Course : trot à 12°, pas l'air énervé.
- Gestes simples et fluides, un geste clair par phrase, pieds fixes, **pas de danse**. Pas d'image fixe qui zoome. Personne n'apparaît d'un coup : il entre en marchant.
- Mehdi à l'écran : métisse, cheveux bouclés avec un taper, bouc, sweat à capuche vert avec le petit logo pin, pas de veste.
- Fatou, Linh et Chloé sont mises de côté (`../3d/persos/groupe4/de_cote/`) : ne pas les faire, ne pas les supprimer.
- Une main qui tient un téléphone de près n'est pas réussie : poser le téléphone.

### Le public
- **Aucun plan du city avec un terrain vide**, gros plans compris. Les joueurs derrière regardent l'action et **réagissent au bon moment**. Un perso de la scène n'est jamais aussi derrière. Personne ne court au hasard.

### La fin
- Une fin neuve par vidéo, dans la scène, jamais un logo sur fond sombre. Logo et footzone.app bien lisibles, écrits une seule fois. La dernière image sert de couverture : pas de clignement d'yeux dessus.
- « Envoie ça à… » ou une question qui fait commenter.

### Horaires
- 18 h en semaine, 13 h testé pendant les vacances, au moins 4 h entre deux vidéos. En janvier : 2 à 3 vidéos par semaine. Chaque lundi : une vidéo qui répond aux commentaires et une idée hors du foot.

### L'appli
- Chaque nouveauté, dans la même pull request : réponse de l'assistant (`KB_PLUS` dans `index.html`), ligne « Quoi de neuf » (`fz_nouveautes` dans le SQL), visite guidée si besoin, version du cache dans `sw.js` (v87 aujourd'hui). `main` est protégée : Kilyan fusionne et lance le SQL.

---
## 6. Outils, fichiers, commandes
### Préparer une machine neuve
```
pip install --break-system-packages bpy scikit-image opencv-python-headless OpenEXR scipy pillow
git clone --branch studio --single-branch https://github.com/footcontactzone-sys/footzone /tmp/studio
mkdir -p /tmp/dr
```
Les scripts attendent la branche dans **`/tmp/studio`** et travaillent dans `/tmp/dr`. Versions utilisées : Python 3.13, bpy 5.3.1, ffmpeg 6.1. Machine : 2 cœurs, 8 Go.

### Où est quoi
| Dossier | Contenu |
|---|---|
| `../3d/` | persos, décors, encre (`encrage.py`), contours (`trait.py`), bouches (`parle.py`), gros plans (`gros_plan.py`) |
| `../semaine1/` | atelier (`anim.py`), gestes, public (`foule.py`, `placement.py`), habits (`habits.py`), montages (`v_*.py`), textes |
| `../semaine1/encre/` | daron et tribunal en encre et points : `anim_f/` (plans finis avec public), `anim/` (dessins sans public), `masques/`, scripts |
| `../voix/` | toutes les voix ; `anciennes/` (avant le 8/12), `casting-30-12/`, `debrief1/` |
| `../images-validees/` | avant/après, images STMG, carrousel du concours, premiers essais 3D |
| `../sauvegarde/scripts-de-travail/` | petits scripts d'essai, rangés par vidéo |
| `../sfx/`, `../montage/`, `../carrousel/`, `../references/` | sons, outils de montage, carrousels, règles de fond |

### Remonter une vidéo déjà calculée (3 minutes)
```
cd /tmp/studio/semaine1
cp encre/anim_f/* anim_f/
python3 v_tribunal2.py /tmp/trib.mp4          # le daron : v_daron2.py ; le concours : v_concours.py
python3 v_tribunal2.py /tmp/x.mp4 --fixes 1.0,5.2,28.6      # seulement des images de contrôle
git checkout anim_f                            # revenir aux anciens plans
```
Changer seulement le son : `python3 v_X.py SORTIE.mp4 --son VIDEO.mp4`.

### Recalculer des plans en encre et points
1. **Regarder les poses d'abord** : lancer l'atelier (`encre/at.sh`), puis un aperçu : `job2.sh '{"plan":"a_vu","d":1.15,"vt":[0.2,0.6,1.0]}' 810 3 ',"vue":1,"taille":540'`. Image dans `/tmp/dr/h/vue_a_vu.jpg`. Pour zoomer : ajouter `"cadre":{"to":[x,y,z],"lens":110}`.
2. Un dessin d'essai : `job2.sh '{"plan":"a_vu","d":1.15,"images24":[16]}' 810 3`, puis `PETIT=1080 GARDE=1 python3 anim.py /tmp/dr/h style` (il tourne sans fin : l'arrêter quand l'image est là). `encre/fixe.py` pose le public derrière une image seule, `encre/comp2.py` fait l'avant/après.
3. Liste des dessins utiles : `encre/file2.py` écrit `/tmp/dr/travail.json` à partir de `encre/plages2.json`. Options : `"propres":1` (encre MOYEN pour tous, habits nets, sourcils), `"gros":1`, `"grain":.85`, `"lumiere":[-.85,.60,.40]`, `"w":810`, `"ech":3`, `"suite":1`.
4. Grand calcul : `mkdir /tmp/dr/v ; encre/veille.sh`. Il relance tout seul ce qui tombe. Fini quand `/tmp/dr/v/STYLEFINI` existe. Compter 20 à 25 s par dessin.
5. Ranger : `encre/range2.py PLAN…`.
6. Silhouettes : `job2.sh '{"plan":"a_vu","n":1},…' 810 3 ',"masque":1'` (2 à 4 s par dessin).
7. Public : `python3 foule.py fait PLAN…`. Le moment où il réagit : `TRIB` dans `placement.py`. Plan vide : `foule.vide('u_card', PLACES['t_vide'], 't_vide', 2.0)`.
8. Fin avec la banderole : `python3 fins_fait.py t_part 2.0`.
9. Monter, puis contrôler : même durée, son identique (différence 0), aucune image noire, planche de toutes les scènes, `encre/scint.py PLAN PERSO` pour les points.

### Ajouter une voix
Une réplique par perso dans ElevenLabs, modèle `eleven_v4`, langue `fr`. Kilyan écoute et envoie le MP3. Temps des mots : `../voix/mots/`. Le site de fichiers d'ElevenLabs est bloqué depuis la machine : ne pas contourner, lui demander le fichier.

### Le piège des programmes
Un programme laissé en arrière-plan s'arrête quelques minutes après la fin d'une réponse. Pendant un long calcul, garder la réponse ouverte avec des attentes de moins de 10 minutes.

---
## 7. Erreurs à ne pas refaire
- **Publier en double ou à la mauvaise heure** : deux conversations avaient le même « go » pour le daron. Une seule publie, et elle regarde l'historique juste avant.
- **Calculer avant d'avoir lu les dernières remarques** : la remarque sur les nez est arrivée par une autre conversation pendant le calcul du tribunal. Faire `git pull` et relire la fin de `REGLES.md` juste avant de lancer, et encore au milieu d'un long calcul.
- Lancer le public ou le montage pendant un calcul : la mémoire sature et le programme de style est tué.
- Mettre un plan avec banc ou banderole avant un plan large dans le même travail : l'objet reste au fond.
- Oublier de regarder un geste image par image : le carton rouge de l'arbitre rentrait dans son maillot pendant la 1re seconde.
- Bras pointé vers la caméra : il paraît coupé. Écarter le bras sur le côté.
- Main levée près du visage, côté lumière : elle fait une ombre dure sur la joue.
- Regarder seulement une planche en petit : les défauts de manches et de sourcils ne se voient qu'en grand.
- Lisser un maillot avec des points sans voisin : un point part au centre du monde et trace une grande barre noire (corrigé dans `habits.py`).
- Montrer un avant/après sans public derrière : il croit que le terrain est vide.
- `peau='simple'` sur un joueur : le style disparaît.
- Les calculs bruts (`.npz`) sont effacés après le style : changer de style veut dire recalculer.
- Pousser sans `git pull --rebase` : d'autres conversations travaillent sur `studio`.
- Annoncer une vidéo pour une heure sans la tenir, ou envoyer un fichier qu'il ne peut pas télécharger.

---
## 8. Ce qui n'est PAS sur GitHub
- **Trop lourd** : les calculs 3D bruts (plus de 15 Go) et les dessins un par un. Ils se refont avec les scripts. Les plans finis, eux, sont sauvegardés.
- **Brouillons** : versions « sans voix », bandes-son `.wav`, essais d'« Il t'a humilié » et de la bûche. Les vidéos finales contiennent tout.
- **Pas vérifié** : 38 MP3, presque tous d'avant le 8/12, que je n'ai pu relier à aucune vidéo en ligne. Ils restent dans l'ancienne conversation et dans l'historique ElevenLabs.
- **Privé, exprès** : enregistrements d'écran et captures de Kilyan (noms, visages), notes privées, requêtes SQL avec des données de comptes.
