# Conversation « Persos 3D FootZone » : résumé pour reprendre (mis à jour le 2/01/2027, 9 h 30)
**À dire dans la nouvelle conversation :** « Lis journal/A-LIRE-EN-PREMIER.md, journal/REGLES.md, 3d/BASE-OFFICIELLE.md puis journal/CONVERSATION-PERSO-3D.md, branche studio du dépôt footcontactzone-sys/footzone, et reprends le rôle "Persos 3D". »

C'est un résumé, pas la copie mot à mot. Dépôt public : aucune clé, aucun email, aucun chiffre privé, aucun nom de proche.

## 1. Mon rôle
- Je fabrique et je corrige les **persos 3D**, leurs bouches, leurs gros plans, les mains, les décors, les objets et le style encre et points. Les autres conversations s'en servent.
- Je ne fais **ni montage ni publication** : Footzone (vidéos de la semaine) et Footzone 2 (« 1 degré ») s'en occupent. Une autre conversation donne les avis et écrit les prompts (`CONVERSATION-AVIS-3D.md`).
- Kilyan écrit sur téléphone : réponses courtes, en français simple, avec les images envoyées, et le lien de l'appli à la fin : https://footcontactzone-sys.github.io/footzone/
- Je montre une image ou un petit essai, j'attends son « go », puis seulement je continue. « Rien d'autre avant mon go » est à prendre au mot.

## 2. En ce moment : essai « reprise de volée » (demandé le 1/01 à 21 h 42)
Demande complète de Kilyan :
1. Deux images fixes verticales 1080×1920, même décor et même lumière : Yanis lève le ballon du pied, puis Yanis en pleine reprise de volée. City au coucher du soleil, public en ombres derrière, style encre et points. Les montrer et **attendre son go**.
2. Après son go : animer entre les deux avec **Kling 4 sur ElevenLabs** (`kling-4`, image de début et image de fin, 5 s, 1080p, 9:16). **Demander d'abord le prix. Un seul essai, 7 500 crédits maximum.**
3. Au montage : un flash d'encre noir et blanc de 3 ou 4 images à l'impact, et une traînée de couleur derrière le ballon.
4. Vérifier image par image le visage, les mains, les pieds, le numéro et le ballon, et dire ce qui change.
5. Ne rien publier. « 1 degré » et le tribunal ne changent pas. Aucun joueur réel, aucun perso d'anime.

**Où on en est (1/01, 22 h 35) :** les deux images ont eu son go, l'essai Kling 4 est fait (un seul, 7 120 crédits) : `essais/volee/volee-kling-brute.mp4`. Son avis : **« Elle est lente, faudra faire plus rapide, et de vrai scénario, et le décor habituel de FootZone. »** Montage accéléré (5 s -> 2,2 s, flash d'encre, traînée, ballon vers la caméra) : `volee-rapide.mp4`, fait avec `montage_rapide.py` et `son.sh`. Scénario proposé, pas encore validé : `SCENARIO.md`.
- Corrigé le 1/01 à 22 h 30, à la demande de Kilyan : ombre nette, points au bord et raies sur les deux visages ; quatre mains avec 5 doigts bien séparés ; pied visible sous le ballon (image 2) ; taches sur l'oreille et le menton et crochets noirs du maillot enlevés. Réglages dans `CAM_` (`plans_volee.py`) : `perso=dict(gros_force=.9, visage_seul=1, …)` garde l'encre du gros plan sur un visage plus petit.
- Vidéo de référence envoyée par Kilyan (TikTok d'un fan, duel au coucher du soleil) : on prend seulement l'ambiance (soleil bas, public en ombres, ballon en gros plan, flash d'encre, traînée de couleur). Elle n'est **pas** sur GitHub : elle n'est pas à nous, et elle montre des persos qui ressemblent à un vrai joueur et à un anime.

## 3. Fini, en attente
### Fini et validé
- **22 persos et 6 seconds rôles** dans la base (`3d/persos/`). Yanis est l'attaquant (voix Zak), **Sofiane est le gardien** (voix Max Doré), confirmés.
- Base commune corrigée, à ne pas refaire : épaules, mains au repos, gauche et droite des mains, ballon sous le bras, bras croisés, cheveux qui ne rebondissent pas, trot, moustaches, main sur le genou, pointes noires, ombres des vestes.
- **3 images du faux recruteur** (27/12), utilisées par Footzone dans la vidéo.
- **Bouche qui parle** (`3d/parle.py`) : 9 formes et calage validés le 31/12.
- **Gros plan des joueurs** (`3d/gros_plan.py`) : style validé le 1/01 à 17 h 48 pour tous les joueurs. Images : `3d/scenes/images/gros_plan_yanis.jpg`, `gros_plan_yanis_details.jpg`, `gros_plan_sofiane.jpg`.
- Dernières retouches de Yanis envoyées le 1/01 au soir (sourcil arrondi, ligne du cou enlevée, traits sous le menton fondus). Kilyan n'a pas fait de remarque dessus.
### Publié
- Rien depuis cette conversation. Les publications sont suivies dans `CALENDRIER.md` et `CONVERSATION-AVIS-3D.md`.
### En attente
- **Son avis sur l'arrêt, le but et la défense corrigés, et sur le scénario « Il a visé la voiture »** (point 7). L'essai de la volée est terminé.
- Les deux essais vidéo `bouche_essai_attaquant.mp4` et `bouche_essai_gardien.mp4` gardent l'ancien visage : **il ne veut pas les recalculer**. Le mouvement se juge dans « 1 degré ».
- Autres joueurs en gros plan : seuls Yanis et Sofiane ont été contrôlés par moi. Une image fixe de chaque autre joueur avant de l'animer.
- Jamais validés clairement : les planches du groupe 3 et l'image des 17 persos. **Pas de décors « lot 2 » sans son accord.** Fatou, Linh et Chloé : gardées de côté, ne pas les supprimer.

## 4. Ses règles pour les persos (en plus de `REGLES.md`)
- **Aucune vraie personne, aucun logo de marque ou de club, aucun sponsor.**
- Ne plus changer : le visage d'Inès, les mouvements validés de Mehdi et Rayan, les vidéos terminées, « Il t'a humilié ».
- Base : Mehdi et Rayan validés. Taille humaine, 6,5 à 7 têtes de haut. Yeux en amande. Visages naturels, pas « alien ».
- Mehdi : métisse, cheveux bouclés aérés avec un taper, bouc, sweat à capuche vert avec seulement le pin FootZone en petit.
- Coiffures de gars de city (tresses, dégradé, taper), barbes et moustaches. Plus de gars que de filles.
- Mains : 5 doigts, pouce naturel du bon côté, ongles plats. Zoomer sur chaque main. Coudes pas trop gros, épaules sans pointe. Jamais de jambes sans corps. Vrais crampons, vrai smartphone.
- Rien ne se traverse. Cordons, colliers et sacs restent par-dessus les habits.
- **Encre et points** : MOYEN par défaut, LÉGER pour les 19 ans et moins et les filles, FORT 1 à 2 s sur une punchline. Contours fins (-50 %), jamais sous 2 px en 1080p. Une seule grande ombre simple sur les habits.
- **Gros plans de joueurs** : MOYEN, même pour Yanis. Une ombre nette d'un seul côté, couleur de peau plus foncée, qui ne passe jamais sur le nez ni la bouche. Points seulement au bord de l'ombre, quelques raies dedans. Traits fins au front et au coin de l'œil, **jamais sur les joues** (« cicatrices »). Peau lisse réservée aux seconds rôles, sauf daron, petit frère, arbitre et gérant.
- Points accrochés au visage : ils ne bougent pas et ne scintillent pas quand il parle.
- Nez bien dessiné et visible sur **tous** les persos, même de loin. Intérieur des oreilles visible. Cheveux mats, mèches fines (sinon « ça fait plastique »).
- Sourcil levé : une seule courbe douce, jamais un crochet, jamais collé au bord du visage. Mâchoire sans creux sous l'oreille.
- Cou : aucune ligne en bas (« on dirait que la tête est posée sur le corps »), aucune raie sous le menton, juste une ombre fondue.
- Barbe : de petits poils et un bord progressif, pas une tache unie.
- Bouche pleine : la joue gonfle et dégonfle en mâchant, pli doux, pas « une boule collée ».
- **Parler** : chaque perso a sa voix. M, B, P lèvres fermées ; F, V dents sur la lèvre ; le son ne part jamais avant les lèvres. Sourcils, yeux et tête bougent un peu. **Pas de danse.** Environ 30 % plus ouvert sur les mots forts. Bouche fermée pour celui qui écoute et pendant la voix off de Mehdi.
- City plein sur chaque plan, même en gros plan, et les joueurs réagissent à l'action.
- Persos éloignés : visages et numéros nets (`loupe.py`).
- Un seul gros calcul à la fois. Ne rien recalculer de terminé.

## 5. Outils, fichiers, commandes
| Fichier | Rôle |
|---|---|
| `3d/BASE-OFFICIELLE.md` | tout l'historique technique et ce qui est validé |
| `3d/persos.py`, `3d/persos/` | moteur et fiches des persos |
| `3d/gros_plan.py` | visage en gros plan : `p=gros_plan.visage(P_(c,**gros_plan.reglages(c)))` |
| `3d/parle.py` | bouche calée sur la voix |
| `3d/encrage.py`, `3d/trait.py`, `3d/post.py` | encre, points, contours, couleurs |
| `3d/mains_poses.py`, `3d/objets/tacos.py`, `telephone.py` | mains qui tiennent, objets |
| `3d/verif_croise.py`, `3d/verif_perso.py` | contrôles avant calcul |
| `3d/scenes/parle_essai.py` | plans `p_parle` (Yanis) et `p_gardien` (Sofiane) |
| `semaine1/anim.py` | l'atelier : calcule les plans, puis le style |
| `voix/debrief1/` | voix du débrief, avec `mots.json` et `LISEZMOI.md` ; voix fixes dans `references/VOIX.md` |
| `essais/volee/` | l'essai en cours |
| `3d/outils_persos/` | mes petits scripts (`brouillons/` : anciens essais, sans garantie) |

**Machine neuve :** dépôt dans `/home/claude/footzone`, puis `bash 3d/outils_persos/preparer.sh` (installe les outils, crée 8 Go de mémoire d'échange, copie les scripts dans `/tmp`). Rhubarb (secours pour la bouche, pas obligatoire) : version 1.13.0 sur son GitHub, chemin dans `parle.py`.

**Calculer un plan :**
```bash
bash /tmp/calc.sh /tmp/essai '{"plan":"p_parle","tout24":1,"images24":[30,66],"w":1080,"d":3.0,PLUS}'   # quelques images ; sans images24 : tout le plan
bash /tmp/sty.sh /tmp/essai                    # style encre -> /tmp/essai_s/*.jpg
bash /tmp/monte.sh /tmp/essai_s p_parle VOIX.wav 3 SORTIE.mp4   # ajoute la voix (à 0,35 s) et vérifie le calage
```
- `PLUS` est remplacé par le fichier de plans `3d/scenes/parle_essai.py` ; pour un autre fichier, changer `V=` dans `calc.sh`.
- Gardien : ajouter `"voix":"/tmp/parle_gardien.json"` et `"d":4.2`.
- Aperçu rapide : `"vue":1,"vt":[0.1,0.9]` -> `vue_<plan>.jpg`. Reprise après une coupure : `"suite":1`.
- Temps : environ 45 s par image en gros plan 1080 avec le style. 3 s ≈ 55 min, 4,2 s ≈ 1 h 20.

**Refaire les images de la volée :** `bash /tmp/vv.sh` (aperçu des poses), puis `bash /tmp/vf.sh` (calcul, style et décor, environ 4 min).
- `plans_volee.py` : poses, caméra et lumière. `decor_volee.py` : ciel, immeubles, public, sol. `compose.py` : pose Yanis sur le décor. `silhouettes.npz` : ombres de nos vrais persos.

**Envoyer sur GitHub :** `git add`, commit, `git pull --rebase origin studio`, `git push origin HEAD:studio`. `/tmp/push.sh` n'ajoute que le dossier `3d`.

## 6. Erreurs à ne pas refaire
- Pas de mémoire d'échange active = le calcul est coupé sans message. Toujours vérifier `swapon`.
- `anim.py … city` reste ouvert après le calcul : attendre le fichier `fait`, puis l'arrêter. Le relancer après chaque changement dans les persos ou le style.
- Chaque travail doit avoir `"d"` (durée), même pour une seule image.
- Une main spéciale (`ecartee`, `tacos`, `tendue`…) doit être ajoutée avec `mains_poses.ajoute`, sinon la main disparaît.
- `persos/moteur.py` et `persos/v2/moteur.py` remplacent des morceaux de texte de `persos.py` : changer une de ces lignes arrête tout.
- Ne décaler le son qu'une fois au montage.
- Garder une copie des images en cours avant de relancer : `calc.sh`, `vf.sh` et `go.sh` effacent `/tmp/pb`.
- Avant d'envoyer des images, récupérer le travail des autres conversations : le 1/01, j'ai montré des visages lisses alors que la règle « encre et points » venait d'arriver.
- En cas de conflit Git, garder les deux versions, puis recalculer une image pour vérifier.
- Regarder l'image finale en grand (visage, mains, cou, col) avant de dire que c'est bon.
- Ne pas dire « validé » tant que Kilyan ne l'a pas dit.

## 7. Prochaine étape exacte
0. **Réserve d'actions** (`essais/actions/`, voir `LISEZMOI.md`) : dribble, frappe, contrôle et passe VALIDÉES le 2/01 à 9 h 31, gardées en réserve. Arrêt, but et défense corrigées le 2/01, attendent son avis. **Aucun crédit Kling sans scénario validé.** Scénario « IL A VISÉ LA VOITURE » (`essais/volee/SCENARIO.md`) : pas encore validé.
1. Kilyan regarde `essais/volee/volee-rapide.mp4` et le texte de `essais/volee/SCENARIO.md`.
2. À son go : images fixes de chaque plan, dans le **city habituel** (`3d/decors/city.py`, de nuit, plein de persos), pas le décor peint au coucher du soleil.
3. À son go sur les images : Kling pour le plan d'action seulement (demander le prix avant), le reste en 3D. Dans la consigne Kling : action rapide, 3 s, un seul enchaînement. Accélérer encore au montage si besoin.
4. Ne rien publier sans son go.

## 8. Ce qui n'est pas sur GitHub
- Les données brutes de calcul (environ 5 Go : couches 3D, profondeur) : trop lourdes, on les refait avec les commandes ci-dessus.
- Les images une par une des deux essais vidéo : les mp4 sont dans `3d/scenes/images/`.
- La vidéo de référence TikTok : pas à nous.
- Aucune vidéo finale n'a été faite ici, donc rien à ajouter sur la branche `media`.
