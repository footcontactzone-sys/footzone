# Contrôler gauche et droite des mains
Détecteur MediaPipe (appris sur de vraies photos). Note > 0,5 = main droite, < 0,5 = main gauche, image non retournée.
1. `pip download mediapipe==0.10.21 --no-deps --python-version 3.12 --platform manylinux_2_28_x86_64 --only-binary=:all: -d /tmp/mpw`, puis dézipper `*hand*` et `*palm*` dans `/tmp/mpw/u` ; `pip install ai-edge-litert`.
2. Copier `detecteur.py` en `/tmp/mpw/mains.py`, `sens.py` dans `/tmp/mpw/`, `poses.py` et `main_seule.py` dans `/tmp/rv/`.
3. `python3 /tmp/rv/poses.py apres` (4 poses : salut, bras croisés, trot, ballon sous le bras), puis `python3 /tmp/rv/isole.py apres` (= `main_seule.py`, chaque main sans rien devant).
