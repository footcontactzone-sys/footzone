# Conversation « Footzone 2 » : résumé pour reprendre (mis à jour le 2/01/2027, 9 h 30)
**Pour reprendre dans une nouvelle conversation :** « Lis journal/A-LIRE-EN-PREMIER.md, journal/REGLES.md, puis journal/CONVERSATION-FOOTZONE-2.md, branche studio du dépôt footcontactzone-sys/footzone. Tu es « Footzone 2 » : reprends à « La prochaine étape exacte ». »

C'est un résumé, pas la copie mot à mot. Dépôt public : ni clé, ni email, ni chiffre privé, ni nom de proche.

## Mon rôle
- Je fabrique des vidéos FootZone en 3D de A à Z : images, animation, montage, son. En ce moment **une seule : « 1 degré, city blindé »**, dossier `blinde7/`. Kilyan donnera les suivantes ici.
- **Je ne publie jamais.** C'est « Footzone » qui publie, avec le « go » de Kilyan.
- Une vidéo = une seule conversation = un seul dossier. Je ne touche jamais à une vidéo de « Footzone » (daron, tribunal, concours).
- J'écris seulement dans le dossier de ma vidéo et dans `journal/`. Je ne modifie ni `semaine1/`, ni les outils communs de `3d/` : si j'ai besoin d'un changement, je le dis à Kilyan.
- Je note mes vidéos dans `CALENDRIER.md` avec « Footzone 2 » à côté.

## Où on en est : « 1 degré » (sortie prévue samedi 9/01, 18 h)
| Quoi | État |
|---|---|
| Publié | rien (cette vidéo n'est pas sortie) |
| Texte et voix | validés. Ne pas recommencer |
| Couverture 1 (gardien gelé) | **validée et finie** (12 h 55) : `blinde7/couvertures/couverture-1-gardien-gele.jpg` |
| Titre YouTube | **validé** : « 1 degré et le gardien joue en doudoune » |
| Images fixes 2, 5, 7 | validées (12 h 55) |
| Images fixes 1, 3a, 3b, 4 | refaites ; « Azy fait tout » à 17 h 45 = « go » pour les animer et finir la vidéo |
| Plans animés finis | `a_debut`, `a_gard0`, `a_gardien`, `a_claq`, `a_yanis`, `a_bonnet`, `a_tram`, `a_bonnet2`, `a_yanis2`, `a_fin` |
| En calcul | rien |
| Téléphone, textes, musique, bruitages | faits, dans `montage7.py` |
| Vidéo complète | **finie et contrôlée** (29,6 s) : branche `media`, `media/footzone-1-degre-09-01.mp4` et `media/footzone-1-degre-couverture.jpg`, commit `5238dbba54fdd25442fef33f53ace721ae29ec83`. Envoyée à Kilyan le 1/01 au soir. **Pas publiée** |
| **Attend son avis** | les plans animés, la musique, les bruitages, la vidéo complète. Puis son « go » pour que « Footzone » publie |
| Attend quelque chose de lui | une capture plus nette de la carte (« Image 6 : je t'envoie une capture plus nette », pas reçue). En attendant : `reveillon3d/cap/carte-lyon.png` |

Légendes des réseaux et commentaires à épingler : écrits dans `blinde7/LEGENDES.md`, à valider.

**Deuxième vidéo : « Le dernier du classement »** (`dernier3d/SCRIPT.md`). Étapes 1 et 2 seulement : texte du pilote envoyé le 1/01 à 23 h 12, **attend son « go »**. Proposé aussi : dire « le dernier de la ville » pour garder la France entière pour une saison 2. Aucune voix, image ni 3D avant.

### Le film (29,6 s), plan par plan
| Début | Plan | Ce qu'on voit | Voix |
|---|---|---|---|
| 0 | `a_debut` | Karim dribble Nassim et sort à gauche ; Nassim se retourne, choqué ; le gardien grelotte au fond | « Wesh, il fait un degré. Et le city, il est blindé, frère. » |
| 3,75 | `a_gard0` | le gardien en doudoune regarde à gauche, à droite, puis nous | « Le gardien, il joue en doudoune. » |
| 6,15 | `a_gardien` | il parle | « Je plonge pas, moi. Si je tombe, je casse. » |
| 9,25 | `a_claq` | gros plan des claquettes, deux coups au sol | « Lui, il est venu en claquettes-chaussettes. » |
| 11,00 | `a_yanis` | Yanis bras croisés, fier | « C'est des crampons d'hiver. » |
| 12,62 | `a_bonnet` | Moussa passe le bonnet à Jordan | « Et eux, ils font des passes avec un bonnet. » |
| 14,85 | `a_tram` | Théo sur le quai, tram inventé « LE CITY 30 MIN » | « Toi, t'as fait trente minutes de tram, sauf que t'as touché zéro ballon. » |
| 17,90 | `a_bonnet2` | silence (17,80 à 18,44), puis vine boom ; le bonnet roule vers nous | « Même le bonnet, il a plus joué que toi, miskine. » |
| 20,35 | `tel` | vraie carte de Lyon ; les ronds verts s'allument un par un | « Sur FootZone, c'est gratuit. Tu vois les city autour de toi. » |
| 23,45 | `a_yanis2` | Yanis hoche la tête, lève un sourcil, frissonne, bouche fermée | « Envoie ça au pote qui joue même quand il gèle. » |
| 25,62 | `a_fin` | le gardien en boule dans sa cage, panneau FootZone au filet | « Footzone point app. » puis le gardien : « Fermez la cage, y'a un courant d'air. » |

Texte exact des voix : `voix/TEXTES.md` et `blinde7/voix/mots.json`. Après 30,8 s, le MP3 contient les premières phrases pour 0, 2, 3, 4 et 5 degrés (30,8 ; 36,9 ; 42,9 ; 48,8 ; 55,0 s).

## La prochaine étape exacte
1. Attendre l'avis de Kilyan sur la vidéo complète. Défaut connu, dit à Kilyan : **le nez de Yanis se voit à peine de face** (plans à 11,0 s et 23,45 s), alors que sa règle du 1/01 à 17 h 49 demande un nez visible. S'il veut la correction : appliquer `nez_relief` à Yanis, recalculer seulement `a_yanis 1.62` et `a_yanis2 2.17` (environ 1 h), puis relancer `montage7.py`.
2. Corriger ses remarques plan par plan, sans refaire le reste. Remettre la vidéo sur `media`.
3. Faire valider les légendes (`blinde7/LEGENDES.md`).
4. « Le dernier du classement » : sur son « go », étape 3 (titre, couverture, image de fin), rien de plus.
- **Samedi 9/01, 8 h 30** : vérifier la météo de Lyon à 18 h. Si ce n'est pas 1 degré : changer le premier mot (voix et gros titre, voir `SCRIPT.md`). S'il fait plus de 5 degrés, on décale.
- Ensuite seulement : « go » de Kilyan, puis « Footzone » publie.
- Pour une nouvelle vidéo : les 6 étapes de `references/METHODE-EGO.md`, avec son « go » à chaque étape. **Aucune 3D animée avant une image fixe validée de chaque plan.** Proposer 2 premières images.

## Ses règles et remarques, dites ici
Toutes ses règles générales sont dans `REGLES.md` et `references/` : les relire avant chaque vidéo. En plus, dans cette conversation :
- « Messages courts, en français simple. » Il lit sur son téléphone : peu de texte, le résultat d'abord. Finir par le lien de l'appli.
- « Aucune 3D animée avant mon go sur les images. » « Ne publie rien. »
- « Fais git pull --rebase avant chaque envoi sur studio. »
- Zoomer sur mains, bras, cous et habits : « rien de coupé, rien qui se traverse ».
- **Buée** : petit nuage court et léger devant la bouche, qui disparaît vite. Jamais un filet de fumée (on dirait une cigarette).
- **Gants du gardien** : bleus et blancs, les mêmes dans tous les plans. En rose, on dirait de la peau.
- **Manches** : pas de bord déchiré. **Cordons** : pas de trait noir derrière.
- **Lumière** : jamais de vert sur un visage ou des habits (Théo sur le quai).
- **Habits** : ombre douce, pas de carré noir sur un numéro.
- **Visage** : pas de traits noirs entre les mèches du front, pas de gros traits entre les yeux.
- **Torses** droits (Karim était trop penché). Pas de bosse dans le dos ou le cou (Yanis).
- Bonnet : 25 % plus petit qu'au premier essai. Main de Jordan bien ouverte et entière.
- Claquettes : d'abord un gros plan des pieds, puis Yanis coupé à la taille, menton levé, sourire fier.
- Tram : inventé, sans logo ni vraie ligne.
- Téléphone : vraie capture, aucun texte ajouté sur l'écran, sous-titres au-dessus.
- footzone.app en haut dès la première image ; à la fin, écrit une seule fois, sur le panneau.
- Un seul silence, juste avant « Même le bonnet ». Bouches fermées quand Mehdi parle.
- Nez visible sur tous les persos (règle du 1/01, 17 h 49, donnée dans une autre conversation) : à contrôler aussi ici.
- Pas de snipe ni de « ahhh » dans cette vidéo : droits inconnus (`SOURCES.md`).

## Refaire ou reprendre la vidéo
Tout est dans `blinde7/`.

**Juste changer un texte, un son ou l'ordre (rapide, sans 3D).** Les plans finis sont dans `anim/` (sans texte ni son) : `montage7.py` les prend tout seul.
```
git clone -b studio https://github.com/footcontactzone-sys/footzone /home/claude/footzone
ln -sfn /home/claude/footzone /tmp/studio ; mkdir -p /tmp/b7/fi /tmp/b7/film /tmp/b7/froid /tmp/b7/out /tmp/b7/at /tmp/b7/st
cd /tmp/studio/blinde7
python3 montage7.py /tmp/b7/out/essai.mp4 --fixes 0,4.5,19      # quelques images pour contrôler
python3 montage7.py /tmp/b7/out/1-degre.mp4                     # la vidéo complète
python3 montage7.py /tmp/b7/out/v2.mp4 --son /tmp/b7/out/1-degre.mp4   # même image, son refait
python3 son_seul.py                                             # écoute ou mesure du son seul
```
**Refaire un plan en 3D** (long : 20 à 40 s par image, 24 images par seconde de film, puis environ 10 s de style) :
```
ln -sfn /tmp/studio/blinde7/plans_b7.py /tmp/b7/plans.py ; cp *.sh /tmp/b7/ ; chmod +x /tmp/b7/*.sh
touch /tmp/b7/fi/FINI
fallocate -l 8G /swapb7 ; chmod 600 /swapb7 ; mkswap /swapb7 ; swapon /swapb7      # 7 Go de mémoire ne suffisent pas
/tmp/b7/at.sh city          # l'atelier 3D (un seul à la fois) ; « bus » pour le tram
/tmp/b7/pa.sh 540 'a_claq 1.75'                         # aperçu rapide, à regarder AVANT le calcul
nohup setsid bash /tmp/b7/chaine7.sh > /tmp/b7/ch3.log 2>&1 &      # calcul, style, givre et foule ; saute les plans qui ont un fichier film/<plan>.ok
./clips7.sh a_claq          # range le plan fini dans anim/
```
| Fichier | Rôle |
|---|---|
| `plans_b7.py`, `plans_b7b.py`, `plans_b7t.py` + `tram.py`, `plans_couv.py` | plans fixes : gardien et fin, Yanis et bonnet, tram, couvertures |
| `plans_b7a.py` | **les plans animés** (gestes, regards, bouches) |
| `froid_b7.py`, `sourcils_b7.py` | doudoune corrigée, sourcils (copies pour cette vidéo seulement) |
| `froid2d.py` | givre, foule, buée, goutte au nez |
| `style7.py` | encre et points |
| `film7.py` | images d'un plan sans texte |
| `cheville7.py` | retouche de la tache rouge de la fin : à relancer si `a_fin` est recalculé |
| `musique7.py` | fabrique `musique-glacons.mp3` (drill lente, clochettes), aucun extrait |
| `montage7.py` | montage complet : ordre, sous-titres, téléphone, bruitages, mixage |
| `images_b7.py`, `couvertures.py`, `mont_couv1.py` | images fixes et couvertures |

Réglages : 1080 x 1920, 24 images par seconde, caméra fixe, qualité 3 (`ECH=3` : aussi propre que 6, presque deux fois plus rapide). Son : voix -17,5 dB, musique -29 dB sous la voix, silence de 17,80 à 18,44 s.

## Erreurs à ne pas refaire
- Dans les fichiers JSON de mots, écrire `0.2` et pas `.2` : l'atelier plante.
- Un seul atelier 3D à la fois (mémoire). Après un redémarrage : `swapon /swapb7`.
- Une commande normale s'arrête à 10 minutes : lancer les calculs avec `nohup setsid … &`. Les programmes s'arrêtent quelques minutes après la fin d'une réponse : rester dans la réponse jusqu'au bout, et sauvegarder avant.
- Toujours un aperçu de chaque plan avant le calcul : Nassim cachait tout dans le premier début, le bonnet finissait hors de l'image.
- Regarder les vérifications « VERIF » : les chasubles de Théo étaient traversées par le maillot (corrigé par `ecarte_chasubles`).
- Un clin d'œil d'un seul œil n'existe pas dans les visages : lever un sourcil à la place.
- Un accent sur une majuscule (« MÊME ») peut toucher la ligne footzone.app : descendre le texte.
- Ne pas écrire dans `semaine1/` ni `3d/`. `style1.sh` et `style_b7.sh` servent aux images fixes, `style7.py` aux films.
- Chaque son et chaque image utilisés ont leur ligne dans `SOURCES.md` avant le montage.

## Pas sauvegardé (trop lourd), mais refaisable
- Calculs bruts 3D (environ 50 Mo par image) et images sans perte (environ 1,3 Go) : remplacés par les vidéos de `anim/`, en bonne qualité.
