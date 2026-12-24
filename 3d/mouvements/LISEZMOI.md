# Mouvements 3D validés par Kilyan le 22/12/2026
Un fichier par mouvement, utilisable par tous les persos 3D. On ne modifie pas sans son accord.

| Fichier | Mouvement | Durée |
|---|---|---|
| `course.py` | course balle au pied, nombre d'appuis au choix, version légère (Mehdi) ou lourde (Rayan) | 4 images par appui |
| `touches.py` | touches de balle : le ballon est calé sur la surface réelle de la chaussure | - |
| `passement.py` | passement de jambes, regard et buste du mauvais côté | 12 images |
| `crochet.py` | crochet extérieur puis accélération | 12 images |
| `feinte_ratee.py` | le défenseur arrive, se jette du mauvais côté, se retourne surpris | 36 images |

```python
from mouvements import enchainer, miroir, course, passement, crochet, feinte_ratee, touches
plan = enchainer([course.clip(3), passement.clip(), crochet.clip()])   # poids=1.55, H0=-.40 pour un perso lourd
acteur = Acteur(perso, (0,22), plan)
ballon, rapport = touches.ballon(acteur, plan['touches'])
```
`miroir(clip)` fait le mouvement de l'autre pied, `cap=` change la direction. Temps en images à 12/s.
Contrôle : `python3 verif_biblio.py` compare avec la scène validée, puis teste les rôles inversés, le miroir et une course en biais (contacts, glissements, traversées).

## Retouche du 22/12 (vidéo 4 s), validée par Kilyan à 13 h 19
Au ralenti, on voyait deux défauts entre deux images clés : le pied traversait le ballon de 4 à 5 cm. Corrigé dans `passement.py` (le pied passe un peu plus haut) et `crochet.py` (le ballon part plus vite). Les images clés validées ne bougent pas. `verif_biblio.py` affiche donc un écart avec la scène d'origine sur ces deux moments, c'est voulu.

## Trot et sprint (trot validé par Kilyan le 23/12 à 19 h 01)
- `trot.py` : course normale. Buste à 12° en tout, tête droite, épaules relâchées, mains à demi ouvertes (`'demi'`), visage neutre.
- `trot.clip` = nouveau trot, validé par Kilyan le 24/12 à 14 h 30, pour tous les persos. `trot.ancien` : seulement pour les vidéos déjà finies.
- `course.sprint(n)` : pour les sprints seulement, buste à 25° au maximum. `course.clip()` ne change pas (vidéos déjà finies).
- Film : `ALLURE=trot` pour le calcul, puis `python3 course2.py film SORTIE.mp4 lucas` dans `persos/groupe2/`.

## Gestes du quotidien (24/12, EN ATTENTE de l'accord de Kilyan) : 2 s chacun, 12 images par seconde
Film de contrôle : `gestes_mehdi.mp4`. Testés sur Mehdi seulement ; les autres persos après son accord.

| Fichier | Geste | Ce qui bouge |
|---|---|---|
| `marche_ballon.py` | marche normale, ballon sous le bras | jambes, bras libre ; boucle de 12 images (2 pas) |
| `arret_net.py` | s'arrête d'un coup, se fige, les épaules tombent | jambes jusqu'à l'image 10, puis épaules, buste, tête |
| `regard_sourire.py` | le regard part, la tête suit, puis il sourit | yeux, tête, bouche ; `clip(sens=-1)` pour l'autre côté |
| `telephone_poche.py` | sort son téléphone de la poche et le regarde | un bras, tête, yeux |
| `attente_bras_croises.py` | attend bras croisés, change de jambe d'appui | bassin, buste, regard ; les pieds ne bougent pas |

```python
from mouvements.geste import Geste
from mouvements import regard_sourire, telephone_poche
g = Geste(perso, regard_sourire.clip(), loc=(0,0,0), yaw=0).simule()   # simule : cordons et tissus suivent
g.poser(t, scene)          # t = image, 0 à 23
g.pose_fixe(t)             # True : rien n'a bougé, on peut recopier l'image d'avant
```
- `loc` et `yaw` placent le perso. Les deux gestes marchés avancent vers le devant (-y) : `loc` = point de départ, sans `yaw` pour l'instant.
- Téléphone : avant `Geste`, faire `c=telephone_poche.clip(); tel=c['prepare'](perso, B, 'carte-lyon.png')`. L'écran montre toujours une vraie capture : après le style, `tel.coller(...)` si l'écran est visible.
- Ballon : `clip(ballon_=False)` pour marcher les mains libres.
- Nouveau réglage de pose, utilisable partout : `epaules` (+ monte, - tombe).
- Film court (360p, fond uni, encrage moyen) : `python3 gestes_mehdi.py calcul mehdi arret regard telephone`, puis `python3 gestes_mehdi.py film mouvements/gestes_mehdi.mp4 mehdi arret regard telephone`.
- 24/12, 10 h 23, VALIDÉS par Kilyan le 24/12 à 11 h 17 : `arret_net` (ballon sous le bras, épaules et tête qui tombent), `regard_sourire` (sourire à la moitié du geste, dents visibles, jamais de bouche noire), `telephone_poche` (poche du jogging, poignet dans l'axe de l'avant-bras).
- Téléphone : 7,7 x 15,8 cm, taille d'un vrai grand smartphone. On règle le bras (`_bras`) et l'avant-bras (`_avant`) ; la main et le téléphone suivent, donc le poignet reste droit.
