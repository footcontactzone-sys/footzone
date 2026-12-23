# Visages v4 : Inès, paupières mobiles et regard (22/12/2026)
**Validé par Kilyan (21 h 43)** : regards des 6 garçons, visage et expressions d'Inès (NE PLUS LES CHANGER), image de groupe.
**Validé par Kilyan (23 h 49)** : paupières et regard, surprise, queue-de-cheval. Retouche demandée : sourcils d'Inès surprise en arc (faite, `v4_ines_surprise.jpg`).
**Interdit sans son accord** : commencer le groupe 3 ou les autres filles.
- Mode d'emploi des paupières et du regard : `3d/BASE-OFFICIELLE.md`. Anciens yeux : `3d/persos_anciens_yeux.py` et `../v2/`.
- `garcons.py` : `perso(cle)` charge n'importe lequel des 7, prêt à animer. `test_yeux.py` : vidéo test. `planche_v4.py` : planches de contrôle.
- `queue_ines.py` : 18 mèches de tailles différentes, affinées vers la pointe ; `finition.py` met l'encre seulement là où une mèche passe nettement devant une autre.
- `visage.py` tête, yeux, nez, bouche · `ines.py` réglages et expressions · `cheveux.py` coiffure · `finition.py` style des filles (cheveux sans vert, contour de la queue).
- Refusés : `../v2/femme.py`, `../v2/ines/fiche.py`, `../v2/planches/ines_profils.jpg`. `ines_ABC.jpg` : planche du choix ; `fiches.py` et `rendu.py` ne la refont plus à l'identique.
- Images de référence envoyées : principes seulement (placement des yeux, volumes), aucun personnage existant ni vraie personne copiés.
```bash
python3 test_yeux.py calcul mehdi && python3 test_yeux.py calcul ines && python3 test_yeux.py film
python3 planche_v4.py calcul mehdi,rayan,ancien,yanis,karim,theo,ines && python3 planche_v4.py queue && python3 planche_v4.py planches
```
