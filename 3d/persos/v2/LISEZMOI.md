# Groupe 1, version 2 (22/12/2026)
**Validé par Kilyan (17 h 26)** : les tenues, les nouveaux yeux pour tous (Mehdi et Rayan compris), les visages de l'Ancien, Karim et Théo.
**EN ATTENTE DE VALIDATION** : Inès (profil et trois quarts refaits), la mâchoire de Yanis, le liseré du pantalon de Karim. Groupe 2 : ne pas commencer sans son accord.

## Base de visage féminin : `femme.py`
Construite à part, à partir de courbes (profil, arrière de mâchoire, largeur de face). Aminata, Linh, Chloé, Fatou et Samira partent de `femme.traits(**femme.TRAITS['cle'])`, jamais du visage des hommes ; leurs traits sont des points de départ, pas validés. Photos de joueuses : seulement pour les proportions et le tombé des cheveux, jamais pour la ressemblance.
Contrôle : `python3 profils.py DOSSIER ines`, puis `python3 planche_profils.py DOSSIER ines "INÈS LA SNIPER" planches/ines_profils.jpg`.

Validé avant cette version : les 20 silhouettes, les corps et les couleurs des tenues du groupe 1. La version 1 reste intacte dans le dossier parent, la base officielle (`3d/persos.py`, `post.py`, `scene.py`) n'est jamais modifiée. Groupe 2 non commencé.

## Ce qui change
- **Visages** : bas du visage en ovale (`ov`), joues et angle de mâchoire arrondis, nez en un seul volume (`NEZ`), barbe fondue sans bord droit (`BARBE`).
- **Yeux** (`IRIS`) : même forme, taille, contour et reflet ; blanc légèrement teinté, iris brun foncé à 67 % de la largeur. Fonctionne aussi sur Mehdi et Rayan sans toucher à leurs fiches.
- **Inès** : cou plus court (`cou_z`), racines irrégulières, petits cheveux, queue visible de face. **Théo** : `texture_taper`, lunettes fines sans contour d'encre (index I*10).
- **Tenues** : `tenues.py`, motifs calculés dans le tissu. Règles : aucun logo, écusson ni sponsor, jamais trois bandes parallèles, pas de copie d'un vrai maillot.

## Commandes (dans ce dossier)
```bash
python3 tetes_calc.py /tmp/tt ancien yanis ines karim theo mehdi rayan          # après
python3 tetes_calc.py /tmp/tt --avant ancien yanis ines karim theo mehdi rayan  # avant
python3 avant_apres.py /tmp/tt planches ancien yanis ines karim theo mehdi rayan
python3 tenues_image.py planches/tenues.jpg
```
Ne pas ajouter de `__init__.py`.
