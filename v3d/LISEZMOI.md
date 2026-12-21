# Style 3D « Encre & Pelouse » (test du 22/12/2026, en attente de validation par Kilyan)
Persos du charadesign modélisés en 3D (Blender/bpy, python3.13), rendu puis stylisé :
trame en hexagones (motif du ballon), encre qui vibre, couleurs décalées au loin, persos animés à 12 i/s, caméra à 24 i/s sur les plans rapides.
Installation : `pip install --break-system-packages bpy scikit-image opencv-python-headless OpenEXR`
Lancer : `python3 run.py` (images 3D, ~16 s chacune) → `python3 fin.py 0 312` (style) → `python3 son.py` (son) → ffmpeg à 24 i/s.
Fichiers : chars.py (persos + squelette), env.py (city), shots.py (plans et poses), post.py (style + textes).
Inspirations (mélange, pas de copie) : cinématiques Fortnite pour le volume, Spider-Verse pour le côté imprimé.
