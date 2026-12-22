# Inès, visage refait de zéro (22/12/2026) : Kilyan doit choisir A, B ou C
Refusés et à ne plus utiliser : `../v2/femme.py` (base féminine), `../v2/ines/fiche.py` et `../v2/planches/ines_profils.jpg` (yeux de caméléon, bouche en bec).
- `visage.py` : nouvelle tête. Yeux en amande dans de vraies orbites, un oeil de largeur entre les deux ; bouche posée sur le visage. `fiches.py` : A, B, C (mêmes couleurs, tenue, corps, queue-de-cheval).
- Expressions pas encore branchées sur ce visage : à faire après le choix. Ne faire ni les autres filles ni le groupe 2 avant son accord.
- Images de référence envoyées : principes seulement, aucun personnage existant ni vraie personne copiés.
```bash
python3 rendu.py /tmp/f A,B,C face,34,profil && python3 planche.py /tmp/f ines_ABC.jpg
```
