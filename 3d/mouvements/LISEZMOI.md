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
- `course.sprint(n)` : pour les sprints seulement, buste à 25° au maximum. `course.clip()` ne change pas (vidéos déjà finies).
- Film : `ALLURE=trot` pour le calcul, puis `python3 course2.py film SORTIE.mp4 lucas` dans `persos/groupe2/`.
