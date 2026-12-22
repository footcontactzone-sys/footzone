# File d'attente des rendus 3D FootZone
Statuts : EN ATTENTE DE VALIDATION → À RENDRE → EN COURS (avec l'heure) → PRÊTE, ou BLOQUÉE (avec la raison).
Une fiche par vidéo. On ne calcule que les fiches « À RENDRE » ou « EN COURS ». Rien n'est publié depuis cette file : Kilyan valide toujours avant.

---

## 1. dribble-4s-hd
- **Statut** : EN COURS (depuis le 22/12 à 14 h 41, tâche programmée ; fiche mise à jour à 15 h 13). Cette session ne peut pas écrire sur GitHub : Kilyan envoie la vidéo et les images, puis la fiche passera à PRÊTE. Ne pas recalculer.
- **Validé par Kilyan** : persos, mouvements (passement et crochet retouchés compris), 5 plans, flash BD, blanc des yeux au plan 2. Corrections du 22/12 (13 h 19) faites sur les plans 4 et 5 et sur le son, contrôlées sur images fixes en 540p.
- **Qualité** : HD, règle B.3 : calcul en 720×1280, agrandi en 1080×1920, trait, trames et textes ajoutés en 1080p. 12 dessins par seconde dans une vidéo à 24 images par seconde.
- **Durée** : 4 s, 48 dessins (0 à 47).
- **Temps estimé** : 45 à 70 min au total (environ 50 s par dessin, 3 à 4 min par décor, 5 décors, puis 5 s de style par dessin). Chiffres déduits du 540p, à remplacer par la mesure des 2 premiers dessins.

### Commandes exactes (à lancer dans `3d/`, au premier plan, une par une)
```bash
# 0. installation (Python 3.13)
pip install --break-system-packages bpy scikit-image opencv-python-headless OpenEXR scipy pillow
mkdir -p hd pretes

# 1. reprise : remettre les dessins déjà faits (rien à faire la première fois)
git fetch -q --depth 1 origin rendus-3d && git -C .. archive FETCH_HEAD dribble-4s-hd | tar x --strip-components=1 -C hd || echo "rien à reprendre"

# 2. contrôles avant calcul (contacts, glissements, traversées, tailles)
python3 verif5.py

# 3. chronométrer 2 dessins
python3 video5.py hd 720 "[12,13]" --minutes 8

# 4. calculer le reste : relancer LA MÊME commande jusqu'à lire « FINI »
#    elle s'arrête seule avant 9 min et saute les dessins déjà faits
python3 video5.py hd 720 "range(48)" --minutes 8

# 5. après chaque passage : style en 1080p, JPEG qualité 95 + masques des persos
python3 montage5.py hd --jpg
#    puis enregistrer hd/s*.jpg et hd/m*.png dans le dossier dribble-4s-hd/ de la branche rendus-3d

# 6. quand les 48 dessins sont là : son, assemblage, planche de contrôle
python3 assemble5.py hd pretes/dribble-4s-hd.mp4
#    regarder hd/controle.jpg avant de passer la fiche en PRÊTE
```
- **Fichiers** : `plans5.py` (plans, caméras, regard de Rayan), `temps5.py` (temps du plan 4, partagé image et son), `film5.py`, `video5.py`, `montage5.py`, `son5.py`, `assemble5.py`, `signe5.py` (place de « footzone.app »), `polices/`, `logo_*.png`. Aucun fichier extérieur au dossier.
- **Son** : fabriqué par `son5.py`, aucune musique, aucune voix. Impact baissé et sans saturation : mélange linéaire, crête à −4 dB, silence de 0,15 s juste avant le crochet, impact à 2,833 s pile sur le flash.
- **À vérifier sur la planche** : flash une seule image (dessin 34) au contact pied-ballon ; Mehdi et le ballon à droite de Rayan jusqu'au dessin 47 ; Rayan ferme les yeux (dessin 44) puis tourne la tête ; « footzone.app » jamais sur un visage ni des cheveux.
- **Ne pas toucher** : persos, mouvements, plans, textes. Pas de voix, pas de publication.
- **Notes** : cette scène ouvre la vidéo « IL T'A HUMILIÉ » (20 à 25 s) en cours de préparation. Garder les 48 dessins et les masques `m*.png` : le montage s'en sert pour poser le gros titre sans couvrir un visage. La vidéo de 4 s n'est pas à publier seule.
- **Date et heure de sortie prévues** : mercredi 23/12 à 18 h, dans la vidéo « Il t'a humilié » (calcul le 22/12 à 14 h 41).
- **Avancement** : 0/48

---

## 2. humilie-plans-2-4
- **Statut** : EN COURS (22/12, 15 h 13, calculé dans la conversation principale, pas par la tâche de 3 h 41). Ne pas recalculer.
- **Plans validés par Kilyan le 22/12 à 15 h 12** : ne plus rien changer.
- **Validé par Kilyan** (22/12, 14 h 26) : script, visage dégoûté et cri de Rayan, affiche « Match retour » dans le city de nuit.
- **Qualité** : HD, règle B.3 : calcul en 720×1280, style en 1080×1920, 12 dessins par seconde, caméra fixe, un seul décor par plan.
- **Durée** : 80 dessins. Plan 2 `d0` à `d41` (3,5 s, Rayan dégoûté), plan 4 `r0` à `r25` (2,17 s, Rayan demande la revanche), affiche `m0` à `m11` (1 s, Mehdi).
- **Temps estimé** : 60 à 75 min (mesuré en 540p : 24 s par dessin et 54 s par décor ; en 720 compter environ 40 s par dessin, 1 min 40 par décor, 3 décors, puis 3 à 4 s de style par dessin). À remplacer par la mesure des 2 premiers dessins.

### Commandes exactes (à lancer dans `3d/`, au premier plan, une par une)
```bash
# 0. installation (Python 3.13)
pip install --break-system-packages bpy scikit-image opencv-python-headless OpenEXR scipy pillow
mkdir -p hd_humilie pretes/humilie

# 1. reprise : remettre les dessins déjà faits (rien à faire la première fois)
git fetch -q --depth 1 origin rendus-3d && git -C .. archive FETCH_HEAD humilie-plans-2-4 | tar x --strip-components=1 -C hd_humilie || echo "rien à reprendre"

# 2. chronométrer 2 dessins
python3 humilie5.py hd_humilie 720 d0,d1 --minutes 8

# 3. calculer le reste : relancer LA MÊME commande jusqu'à lire « FINI »
#    elle s'arrête seule avant 9 min et saute les dessins déjà faits
python3 humilie5.py hd_humilie 720 --minutes 8

# 4. après chaque passage : style en 1080p, JPEG qualité 95
python3 humilie5.py hd_humilie style --jpg
#    puis enregistrer hd_humilie/d*.jpg, r*.jpg et m*.jpg dans le dossier humilie-plans-2-4/ de la branche rendus-3d

# 5. quand les 80 dessins sont là : les 3 clips sans son + la planche de contrôle
python3 humilie5.py hd_humilie clips pretes/humilie
#    regarder hd_humilie/controle.jpg avant de passer la fiche en PRÊTE
```
- **Contrôles à faire à la place de verif_anim.py et sauts.py** : la planche `controle.jpg`. Pas d'image noire, bouche de Rayan fermée dans tout le plan 2, bouche ouverte et immobile à partir de `r6`, poing entier, visage jamais coupé.
- **Son** : aucun ici. La voix et les bruitages sont ajoutés au montage. Pas de crédit ElevenLabs.
- **« footzone.app »** : absent de ces clips, c'est normal. Il est posé au montage (`humilie/montage.py`), visible du début à la fin.
- **À livrer** : `3d/pretes/humilie/plan2.mp4`, `plan4.mp4`, `mehdi.mp4`. Ce sont des morceaux, pas une vidéo à publier : ne pas ajouter de son ni de texte.
- **Ne pas toucher** : persos, expressions, cadrages, durées. Ils sont calés sur la voix (`humilie/hu_w.json`).
- **Date et heure de sortie prévues** : mercredi 23/12 à 18 h (vidéo « Il t'a humilié », montage le matin du 23/12). Si ce n'est pas prêt : 27/12, en refaisant la capture de l'appli (`humilie/app.js`), car le bandeau du concours change le 26/12.
- **Avancement** : 30/80 à 15:36 (branche rendus-3d)
