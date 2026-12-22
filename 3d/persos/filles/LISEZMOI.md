# Inès, visage féminin (22/12/2026)
**Choix de Kilyan (19 h 25)** : visage A avec les sourcils de C. **Yeux VALIDÉS : ne plus y toucher.** Corrections faites (joues et menton, mâchoire sans points, racines, queue-de-cheval, nez, profil) : EN ATTENTE DE VALIDATION. Ne faire ni les autres filles ni le groupe 2 avant son accord.
- `visage.py` tête, yeux, nez, bouche · `ines.py` réglages et expressions · `cheveux.py` coiffure · `finition.py` style des filles (cheveux sans vert, contour de la queue).
- `test_yeux.py` : TEST SEULEMENT, les yeux d'Inès sur Mehdi et Rayan (option `yeux_f`, coupée par défaut). Rien n'est appliqué tant que Kilyan n'a pas choisi.
- Refusés : `../v2/femme.py`, `../v2/ines/fiche.py`, `../v2/planches/ines_profils.jpg`. `ines_ABC.jpg` : planche du choix ; `fiches.py` et `rendu.py` ne la refont plus à l'identique.
- Images de référence envoyées : principes seulement (placement des yeux, volumes), aucun personnage existant ni vraie personne copiés.
```bash
python3 rendu_ines.py /tmp/in neutre:face,34,profil determinee:ex contente:ex enervee:ex
python3 test_yeux.py /tmp/ty mehdi,rayan && python3 trio.py /tmp/trio.jpg 1200
python3 planches_ines.py /tmp/in /tmp/ty /tmp/trio.jpg
```
