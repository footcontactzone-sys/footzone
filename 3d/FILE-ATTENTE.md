# File d'attente des rendus 3D FootZone
Statuts : EN ATTENTE DE VALIDATION → À RENDRE → EN COURS (avec l'heure) → PRÊTE, ou BLOQUÉE (avec la raison).
Une fiche par vidéo. On ne calcule que les fiches « À RENDRE » ou « EN COURS ». Rien n'est publié depuis cette file : Kilyan valide toujours avant.

---

## 1. dribble-4s-hd
- **Statut** : À RENDRE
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
