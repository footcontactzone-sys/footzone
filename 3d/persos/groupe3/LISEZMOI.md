# Groupe 3 (23/12/2026)
Sofiane, Samira, Aminata, Ibrahim, Nassim. Étape 1 : visages (`visages3.jpg`), EN ATTENTE de l'accord de Kilyan. Étape 2 après accord : planches complètes, puis image des 17. Pas de groupe 4 sans son accord.
- Un fichier par perso (fiche `PERSO` + coiffure). `commun3.py` : boucles en mèches fines, racines peintes. Charger : `perso('samira')` (../filles/garcons.py).
- Samira et Aminata : visage de femme (`../filles/visage.py`, clé `visage`). Les expressions s'ajoutent maintenant au visage de chaque fille ; Inès est inchangée (vérifié).
- `python3 voir3.py SORTIE.jpg 810 14 cle face profil` ; planche : images dans /tmp/g3/<cle>_v.jpg puis `python3 visages3.py`.
- `voir3.style3` : ombres plus lisses et petits points d'encre isolés retirés.
- Les tenues visibles sont des couleurs provisoires, à détailler à l'étape 2 : gants et tenue de gardien (Sofiane), brassard (Samira), tenue de travail et sac de sport (Ibrahim), sac à dos (Nassim).

## Retouches du 23/12, 21 h 41 (`retouches3.jpg`, en attente)
- Sofiane validé : ne plus y toucher.
- Samira : `plis(p)` creuse les plis du voile (en U sous le menton, en éventail vers la nuque) ; un pli ne descend jamais jusqu'à la peau.
- Aminata : 17 tresses plaquées du front à la nuque (`colle` les aplatit sur le crâne) ; bouche moins avancée (`lp`, `py`).
- Ibrahim : `crane=(hauteur, arrondi, bombé)` dans la fiche aplatit le dessus du crâne (utilisable par tous).
- Nassim : coupe très courte peinte dans la matière, `sourcil_raye` (trait rasé qui suit les expressions), `capuche_plate`.
- `python3 visages3.py samira aminata` : planche de quelques persos seulement.

## Planches complètes (24/12, en attente de validation)
- `python3 planches3.py calcul cle` puis `python3 planches3.py planche cle` : `<cle>.jpg` (4 vues, en pied face et dos, pose, 5 expressions). `essai` : quelques vues en petit.
- Accessoires dans `commun3.py` : `gants_gardien`, `sous_maillot`, `brassard_cap`, `sac_sport`. `ourlet` : bord net des manches courtes. `ras_naturel` : cheveux ras au bord doux (Nassim).
- Photo des 17 : `python3 groupe17.py calcul1|calcul2|calcul3 2300`, puis `python3 groupe17.py style groupe17.jpg`. Un rang à la fois, sinon la mémoire ne suffit pas.
