# Les voix des persos (liste validée)

**Choix de Kilyan, 30/12/2026, 16 h 16**, après le casting. Une voix fixe par perso : on n'en change pas sans son accord.

| Perso | Voix | Identifiant ElevenLabs | Type |
|---|---|---|---|
| Voix off | Mehdi | `ELBUhw2Z1b7OUu3aGSX5` | bibliothèque |
| Gérant (snack) | Nathan Doré (Chill & Casual) | `Ayvd8fDj52DfUWXZeAFe` | bibliothèque |
| Arbitre | Hugo from Paris (Serious and Professional) | `DbbNuBL7lf62XwY7arQb` | bibliothèque |
| Petit frère | Gustave (Funny French Cartoon Character) | `hVuyNYwcPvLM72slAVa0` | bibliothèque |
| Recruteur | Gaspard, version A (Witty Parisian Entertainer) | `9oexI4FTYRXeSkQumTuH` | bibliothèque |
| Joueur, attaquant | Zak (Young & Natural French Male) | `xU6On3LjUXqeTQyn96xT` | bibliothèque |
| Gardien | Max Doré (Charismatic & Friendly) | `Xy5q4w05TJGcKXPWeWoz` | bibliothèque |
| Daron | Daron 1, voix créée (grave, posée, pince-sans-rire) | `Es8qIytOZvrPk8HgYeTe` | créée pour FootZone |
| Daronne | Daronne 2, voix créée (ronde, douce, très léger accent) | `fyijMhlrWdwa9m0HZFel` | créée pour FootZone |

Pas retenus : Gaspard B, Ruben, Daron 2, Daronne 1. Casting complet : flow ElevenLabs `zOq96h5BAuqLyShBuE14`.

## Réglages
- Modèle `eleven_v4`, langue `fr`, jamais de « ! » dans le texte. Mehdi : sans balise de ton. Les persos peuvent en avoir une si la scène le demande.
- Gardien (Max Doré) dans « Le débrief du city » : `[talking with his mouth full of food] [slowly]`, avec des points de suspension entre les mots.
- Une réplique = une génération par perso. On assemble au montage, même volume pour tous (environ -16 LUFS).

## Règles (30/12, 15 h 47)
- Les persos parlent avec leur propre voix. Quand Mehdi est en voix off, leurs bouches restent fermées.
- 2 ou 3 voix par vidéo, jamais deux en même temps.
- Sous-titres d'une couleur par perso (couleurs à fixer avec « Le débrief du city », épisode 1, puis à noter ici).

## À surveiller
- Max Doré (gardien) est presque aussi grave que Mehdi (hauteur médiane mesurée : 105 et 109 Hz ; Zak : 171 Hz). Ne pas enchaîner Mehdi et le gardien sans montrer qui parle : visage du gardien à l'image, bouche qui bouge, couleur de sous-titre différente.

## Voix proposées le 31/12, À VALIDER par Kilyan
- Enzo : Corentin `IHngRooVccHyPqB4uQkG`. Karim : `ma0VAF0g0SUBIfA6Hu3t`. Moussa : Barbu `z7CsRcSt1mjWPk2rlNTR`.
- Une réplique trop courte sort souvent trop aiguë : générer toutes les répliques d'un perso en une seule prise, avec « [calm, deep voice, deadpan] ».

## Couleurs des sous-titres (31/12)
Mehdi : blanc et jaune. Daron : vert menthe. Petit frère : orange. Arbitre : lilas. Enzo : bleu ciel. Karim : corail. Moussa : rose. Gardien : vert citron. Yanis : bleu pervenche (les deux ajoutées le 1/01 pour « Blindé 7 », à valider). Le code : `semaine1/couleurs_persos.py`.
