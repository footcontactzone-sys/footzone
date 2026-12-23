# Groupe 2 (nuit du 22 au 23/12/2026) : EN ATTENTE DE VALIDATION
Enzo (3), Kévin, Lucas (22), Moussa (5), Jordan (7). Aucune vraie personne, aucun logo, écusson ni sponsor ; le paquet de chips est inventé.
- `enzo.py`, `kevin.py`, `lucas.py`, `moussa.py`, `jordan.py` : fiche `PERSO`, coiffure, tenue, accessoires, et `SITU` (pose fixe de caractère).
- `commun.py` : outils partagés (mèches colorées, racines, détails de peau au pixel, manches). Formes des yeux : `REGARDS` dans `3d/yeux.py`.
- `<nom>.jpg` : planches. `groupe12.jpg` : les 12 persos.
```bash
python3 voir2.py /tmp/x.jpg enzo face q profil dos face=douleur pied      # aperçu rapide
python3 planches2.py calcul enzo && python3 planches2.py planche enzo
python3 groupe12.py calcul 2200 && python3 groupe12.py style groupe12.jpg  # en deux temps : sinon la mémoire déborde
```
Poser une main sur le corps : `vers=dict(r=(('k',1),(x,y,z)))` dans une pose (voir `attrape` dans voir2.py, exemple d'Enzo).
