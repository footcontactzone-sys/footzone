# Base officielle des persos 3D FootZone (validée par Kilyan le 22/12/2026)
Point de départ obligatoire pour tous les persos 3D. Version validée : commit `cc1f0c6` de la branche studio, puis les 2 retouches de cheveux demandées le même jour. On ne modifie pas ce qui est validé sans son accord.

## Règle de proportions 3D (remplace, en 3D seulement, « tête un peu grande, cou court »)
- Environ 7 têtes de haut (entre 6,5 et 7), jambes longues, épaules marquées. 10,2 unités = 1,80 m.
- Tête et cou : une seule peau continue, sans rebord ni trait à la nuque.
- Cou : environ 65 % de la largeur de la mâchoire de face, environ la moitié de la profondeur de la tête de profil, légèrement penché vers l'avant.
- Mâchoire : descend sous l'oreille, angle arrondi, puis file vers le menton. Fine pour Mehdi, carrée pour Rayan.
- Profil : front, lèvres et menton presque alignés, menton rond et reculé, nez court en pente douce, yeux dans une légère orbite.

## Validé
- Visages, coupes, corps, tenues, tissus, expressions (`EXPR` dans persos.py), logo blanc sur le sweat, col de Rayan, pose de course (`course.py`).
- Style : encre + trames hexagonales, couleurs décalées au loin, city de nuit (`post.py`, `env.py`).

## Fichiers
persos.py (persos, visages, squelette) · sdf.py (formes) · env.py (city) · scene.py (lumières, caméra, rendu) · post.py (style) · course.py (pose de course) · tetes.py, planches*.py (planches de contrôle)
Installation : `pip install --break-system-packages bpy scikit-image opencv-python-headless OpenEXR scipy` (Python 3.13)

## Retouches de cheveux demandées avec la validation
- Rayan : à la nuque, les tresses finissent en pointes de longueurs différentes.
- Mehdi : à l'arrière, les boucles suivent le crâne, rétrécissent et se fondent dans le dégradé. L'avant est identique à la version validée.

## Paupières et regard (22/12, demandé par Kilyan à 21 h 43)
**Validé par Kilyan le 22/12 à 23 h 49 : paupières, regard, surprise et queue-de-cheval d'Inès. Cette version est la base officielle.** Retouche demandée au même moment : Inès surprise, sourcils levés en arc, jamais froncés (`filles/ines.py`).
Un seul système pour tous les persos (`yeux.py`), garçons et filles. La peau de la tête est percée une fois en amande, puis la paupière glisse sur le globe : ni trou, ni saut, l'iris passe toujours dessous.

### Donner des yeux à un perso
Ajouter sa forme dans `REGARDS` (`yeux.py`), puis `yeux='nom'` dans sa fiche. Chacun garde sa forme : `ex` écartement, `el` largeur, `hu`/`hb` hauteur au-dessus et au-dessous, `tilt` coin de l'oeil (+ monte, - descend), `ir` taille de l'iris.

### Animer
```python
E = p.passage('neutre', 'enerve', k)      # k de 0 à 1 : passe d'une expression à l'autre sans saut
E.update(clin=yeux.clin(n, 10), gx=-1.)   # n = numéro du dessin (12/s) ; cligne à partir du dessin 10
p.pose(dict(loc=(0,0,0), yaw=0., face=E))
```
| Réglage | Effet |
|---|---|
| `clin` 0 à 1 | clignement : 0 ouvert, .5 mi-clos, 1 fermé (`clinl` / `clinr` : un seul oeil, clin d'oeil) |
| `plisse` 0 à 1 | plissé, les deux paupières se rapprochent |
| `es` 1 à 1,2 | yeux grands ouverts |
| `gx` -1 à 1 | regard vers la gauche ou la droite de l'image ; les deux yeux bougent ensemble |
| `gz` -1 à 1 | regard vers le bas ou le haut, la paupière suit |
| `lu`, `ll`, `ls` | anciens réglages de paupières : toujours valables, donc les anciens mouvements marchent sans changement |

- Expressions : `neutre`, `enerve`, `surprise`, `content`, `decu`, plus `concentration`, `effort`, `provocation`, `joie`. Inès a en plus `determinee`, et ses expressions validées (`filles/ines.py`) ne changent pas.
- Rythme : un clignement dure 4 à 5 dessins, un changement de regard 2 à 3, un changement d'expression 5 ou plus.
- Charger un perso prêt à animer : `perso('karim')` dans `persos/filles/garcons.py` (mehdi, rayan, ancien, yanis, karim, theo, ines).
- De profil, l'oeil des garçons se corrige tout seul et progressivement (`Scene.render` s'en charge, ne pas appeler `bpy.ops.render` directement).
- Bouche : `ovale=1` arrondit l'ouverture (surprise). Sourcils levés : ils passent devant les cheveux automatiquement.
- Contrôle : `persos/filles/test_yeux.py` (vidéo) et `planche_v4.py` (planches des 7).

### Ancienne version
`persos_anciens_yeux.py` et `post_anciens_yeux.py` : base d'avant, yeux ronds, copie intacte. « Il t'a humilié » a été faite avec. Pour en recalculer une image, mettre en tête du script :
`import sys, persos_anciens_yeux, post_anciens_yeux; sys.modules['persos']=persos_anciens_yeux; sys.modules['post']=post_anciens_yeux`

## Groupe 2 : validé par Kilyan le 23/12 à 9 h 30 (persos, numéros, accessoires, Inès surprise)
Enzo, Kévin, Lucas, Moussa, Jordan : `persos/groupe2/` (mode d'emploi dans son LISEZMOI). Ils se chargent comme les autres : `perso('enzo')`. Pas de groupe 3 pour l'instant.
- Nouvelles expressions utilisables par tous : `douleur`, `blase`, `timide`, `mur`, `mdr`.
- Une fiche peut ajuster une expression pour son perso : `expressions=dict(content=dict(...))`.
- `gabarit=(largeur, hauteur)` dans une fiche : perso plus trapu ou plus fin (Kévin 1,13).

## Retouches, coudes et course (23/12) : retouches d'Enzo, Kévin et Lucas VALIDÉES à 13 h 32 ; coudes et course à refaire (voir plus bas).
- Coudes : l'avant-bras se retournait d'un demi-tour quand le bras se pliait à fond. Corrigé dans `persos.py` (`charniere`, puis `coudes`), pour tous les persos. Contrôle : `python3 verif_coudes.py` (épaisseur gardée : 96 % au pire, 29 % avant). Les mouvements validés de Mehdi et Rayan sont inchangés.
- Faire courir n'importe quel perso : `Coureur` dans `persos/groupe2/course2.py`. `poids=1.45` pour un perso lourd.
- Cheveux longs qui suivent le mouvement : `longueurs=('locks',)` dans la fiche. Le ventre de Kévin suit aussi, avec un léger retard.
- Cheveux fins (presque pas d'encre entre les mèches) : `teintees(..., fin=True)`.
- Maillot + short : ajouter `sous_manche`, `sous_short`, `doublure` aux accessoires, sinon la peau ou la doublure peut dépasser en pleine course.

## Bras simples (`bras.py`) : VALIDÉS par Kilyan le 23/12 à 14 h 47, appliqués aux 12
- `perso(cle)` donne les nouveaux bras à tous (réglage à part, plus large, pour les sweats et vestes : `manche_longue`). `perso(cle, bras=None)` : anciens bras. Les vidéos terminées ne sont pas touchées.
- Une ligne qui s'affine de l'épaule au poignet, un angle doux dehors, un petit pli dedans, ni os ni muscle ; manche environ 1,3 fois le bras.
- Bandes de manche : dans le motif du tissu (`tenues.py`, `haut_karim`), jamais un objet posé dessus.
- Course : coude et main écartés quand le bras part devant (`course2.py`), pour toujours voir un avant-bras ou un poing de dos. Test : `course_lucas_moussa.mp4`, en attente de son avis.
- Main qui tient le téléphone (`objets/telephone.py`) : pouce à base large et articulation, ongles plats creusés dans la peau (couleur, pas un objet), doigts qui s'arrêtent au bord de l'écran.
- City blindé (`decors/match.py`) : 6 contre 6, chasubles orange, regards vers le ballon, 10 qui attendent. BROUILLON envoyé le 23/12 : ne pas lancer le rendu final avant son accord sur les places.
- Pas de lot 2 ni de groupe 3 sans son accord.

## Retours du 23/12, 16 h 51
- Validés par Kilyan : bras des 12, manche de Karim, ongles.
- Demandés, en attente de validation : pouce régulier de la base au bout avec un simple pli ; trot pour la course normale (buste 10 à 15°), sprint à 25° au maximum ; city filmé de plus haut et de plus loin ; Mehdi ne joue pas dans le match.
- Bande dorée de Moussa : cran corrigé (l'ourlet suit maintenant les vrais poids du bras dans `persos.py`).

## Validés le 23/12, 19 h 01
- Pouce, trot, bande dorée de Moussa, places du city.
- City vide et city blindé : images finales dans `decors/images/`. Pas de lot 2 ni de groupe 3 sans l'accord de Kilyan.

## Validés le 23/12, 19 h 54
- `decors/images/city_blinde.jpg` et `city_vide.jpg` : VERROUILLÉS, ne plus les changer.
- Groupe 3 lancé : Sofiane, Samira, Aminata, Ibrahim, Nassim. D'abord les 5 visages (face et profil), accord de Kilyan, ensuite planches et image des 17.

## CORRECTION À REPRENDRE : avant-bras qui disparaissent en course (23/12, 21 h 41)
**Vu dans la bûche :** quand Mehdi court, l'avant-bras de son sweat disparaît et une main flotte.
**Cause :** la base commune, réglage des manches longues (`bras.py`, fonction `poser`), pas la vidéo. Le bas de la manche suivait le bassin au lieu du buste : dès que le buste tourne ou se penche, la manche se repliait loin de la main.
**Corrigé** dans `bras.py` pour tous les persos en manches longues : Mehdi, Karim, Kévin (et déjà Nassim, Ibrahim). Écart manche-main mesuré pendant un sprint : jusqu'à 1,83 avant, 0,19 partout après. Preuve : `persos/groupe3/manches_longues.jpg`.
**À faire côté vidéos :** rien à changer dans les scripts. Récupérer la branche `studio`, puis recalculer les plans où un perso en manches longues court (pour la bûche : `python3 course_buche.py DOSSIER LARGEUR`, dessins C0 à C27, après avoir effacé les anciens `C*.pkl` du dossier). Les images déjà calculées gardent le défaut.
Les maillots à manches courtes ne changent pas.
**Contrôle avant tout rendu avec une manche longue :** `python3 verif_manches.py` (écart manche-poignet : 0,17 = parfait, 0,30 = maximum).

## Groupe 3, 23/12, 21 h 41
- VALIDÉS : Sofiane ; visages de face de Samira et d'Aminata.
- Retouchés, en attente de validation (`persos/groupe3/retouches3.jpg`) : voile de Samira, tresses plaquées et profil d'Aminata, crâne d'Ibrahim, coiffure et capuche de Nassim. Pas de planche complète avant l'accord de Kilyan.

## Validés le 23/12, 22 h 37
- Les 5 visages du groupe 3 et la correction des manches longues.
- Groupe 3, EN ATTENTE de l'avis de Kilyan : planches complètes `persos/groupe3/{sofiane,samira,aminata,ibrahim,nassim}.jpg` et photo des 17 `persos/groupe3/groupe17.jpg`.
- Pas de rendu HD ni de planche du groupe 4 sans son accord.

## ÉPAULES CORRIGÉES, NE PAS REFAIRE (24/12, 2 h, demande de Kilyan)
- **Bras levé** : l'épaule reste ronde et pleine et elle monte avec le bras, sans creux, sans partie plate ni trou, en manches courtes comme en manches longues.
- **Où** : `bras.py`, fonction `epaule`. Elle s'applique toute seule à tous les persos dès que le bras approche de l'horizontale. Rien à changer dans les scripts des vidéos.
- **Bras baissés** : la fonction ne fait rien. Course, trot, bras le long du corps et bras croisés sont identiques au point près (écart 0,0000 mesuré sur Mehdi, Rayan, Karim, Kévin et Théo).
- **Preuve** : `persos/epaules.jpg` (Mehdi et Aminata : un bras levé, salut, deux bras levés, mains derrière la tête, bras à l'horizontale ; face, trois quarts, dos). Refaire la planche : `python3 planche_epaules.py SORTIE.jpg [cle …]`.
- **Images déjà calculées** avec un bras levé : elles gardent l'ancien défaut, il faut recalculer ces plans.

## MAIN AU REPOS CORRIGÉE, NE PAS REFAIRE (24/12, 17 h 20, demande de Kilyan)
- **Ce qui change** : pouce du côté de l'index, le long de la main, un peu écarté, son bout ne touche rien (plus de petit trou noir) ; 4 doigts un peu pliés, séparés par un seul trait fin ; ongles posés dans la peau ; dos arrondi et deux lignes légères dans la paume.
- **Sens** : avant, la main gauche était sur le bras droit et l'inverse. Bras qui pend : paume vers la cuisse, pouce devant. Contrôlé avec un détecteur de mains entraîné sur de vraies photos : gauche et droite, paume et dos, reconnues à chaque fois.
- **Où** : `mains_repos.py` (une seule forme, la droite est le miroir de la gauche), appelé par `persos.py`. Elle s'applique toute seule à tous les persos dès que `mainl` ou `mainr` vaut `'relax'` (valeur par défaut). Rien à changer dans les scripts.
- **Pas touché** : poing, main ouverte, main à moitié ouverte (`demi`), main qui tient le téléphone. Écart 0,0 mesuré sur les trois premières.
- **Suite** : poing, main ouverte et `demi` remis dans le bon sens le 25/12, voir la partie juste en dessous.
- **Preuve** : `persos/mains_repos.jpg` (gros plan des deux mains) et `persos/mains_repos_persos.jpg` (Moussa, Enzo, Jordan, Lucas, Nassim : leur pose, puis bras qui pendent). Refaire la planche : `python3 planche_mains.py SORTIE.jpg [cle …]`.
- **Images déjà calculées** : elles gardent l'ancienne main, il faut recalculer ces plans.

## GAUCHE ET DROITE DE TOUTES LES MAINS CORRIGÉES, NE PAS REFAIRE (25/12, 11 h 30, demande de Kilyan)
- **Ce qui change** : poing, main ouverte et main à moitié ouverte (`demi`) sont maintenant sur le bon bras, pour tous les persos. Quand un perso salue, paume vers nous, son pouce est du côté de sa tête.
- **Forme** : aucune main ne change, écart mesuré 0,0. Les deux mains ont seulement changé de bras (`persos.py`, fin de `mains()`).
- **Téléphone** : la main qui le tient (`objets/telephone.py`) était déjà une vraie main gauche. Pas touchée.
- **Bras croisés** (`mouvements/attente_bras_croises.py`) : la main cachée est un peu tournée, son pouce traversait la manche.
- **Contrôle** : détecteur de mains entraîné sur de vraies photos, 4 poses (salut, bras croisés, trot, ballon sous le bras), 8 mains, 24 angles. Bon côté reconnu sur 141 vues sur 167, contre 53 sur 171 avant les corrections du 24 et du 25/12. Outils : `outils_mains/`. 14 persos regardés en plus dans leur pose.
- **Preuve** : `persos/mains_gauche_droite.jpg` (avant et après) et `persos/mains_gauche_droite_persos.jpg` (14 persos).
- **Dans les scripts** : rien à changer. `handxl` et `handxr` donnent toujours la direction de la paume. Ne plus tourner une paume pour cacher un pouce du mauvais côté.
- **Vidéos finies** : pas recalculées, elles gardent les anciennes mains.

## BALLON SOUS LE BRAS ET BRAS CROISÉS CORRIGÉS, NE PAS REFAIRE (25/12, 12 h 55, demande de Kilyan)
- **Ballon** : `mouvements/ballon_main.py`, commun à tous. La paume, les doigts et le pouce touchent le ballon et le portent par-dessous ; il est calé contre la hanche. Le tissu s'écrase contre lui, rien ne le traverse. Contrôlé sur Mehdi, Nassim, Kévin, Karim et Moussa : main à moins de 1 mm, rien dans le ballon (Kévin : 3 mm de poignet de manche).
- **Pour s'en servir** : `P.update(ballon_main.prise(p)[0])`, `p.pose(P)`, puis `ballon_main.placer(p,s.E.ball)`. Déjà branché dans `marche_ballon.py`, `arret_net.py` et `chemin.ballon_sous_le_bras` (les anciennes valeurs `BRAS_BALLON2` et `CENTRE2` ne servent plus).
- **Bras croisés** : `attente_bras_croises.croises(p)` donne la bonne pose. Manches longues : la main cachée n'est pas dessinée, donc aucun bout de peau ne dépasse. Manches courtes : elle se voit, c'est normal.
- **Preuve** : `persos/ballon_bras_croises.jpg`.

## Réglage « encrage » du style : CHOISI PAR KILYAN LE 24/12, 10 h 23. OBLIGATOIRE POUR TOUTES LES PROCHAINES VIDÉOS
- **MOYEN** : réglage normal, partout.
- **LÉGER** : scènes calmes ou de jour, et toujours pour les filles et les jeunes (19 ans et moins).
- **FORT** : seulement une punchline ou un moment de tension, 1 à 2 secondes. Fille ou jeune sur une punchline : MOYEN (confirmé le 24/12).
- **Dans un script** : après chaque `p.pose(P)` et le calcul, `cc.update(encrage=dict(scene='nuit'), persos=[encrage.infos(p,P['face'])], recul=distance)`. Le dosage suit la scène (`calme`, `jour`, `nuit`, `tension`, `punchline`) et le perso, sans rien d'autre à régler.
- **Vêtements** : une seule grande ombre simple, sur le buste, sous le bras. Jamais de taches sur le ventre ou la manche.
- **Vidéos déjà finies** : ne pas les recalculer. Sans la clé `encrage`, l'ancien style reste identique.

### Détail du réglage
- **Demande** : moins de points, plus d'ombres, plus de variété. Trois dosages comparés dans `encrage_essai.jpg` (image du choix, avant la retouche des vêtements).
- **Où** : `encrage.py`, appelé par `post.py` seulement si `cc['encrage']` existe. Sans cette clé, l'image est identique au pixel près à l'ancien réglage (vérifié sur Mehdi, Aminata et le tonton). Aucune vidéo finie n'est à recalculer.
- **Règles** : au moins 70 % de la peau sans motif (mesuré : `cc['mesure']={}` avant le style, lire `libre`) ; points seulement le long de l'ombre ; ombre nette d'un côté, sous les cheveux, le menton et les bras ; raies fines dans la partie la plus sombre ; 2 à 4 traits selon l'expression, aucun sur un visage calme, très légers avec `doux=True` (filles et jeunes) ; tissu : raies ou points, jamais les deux.
- **Distance** : réglée toute seule d'après la taille de la tête à l'image. **Scène** : `calme`, `nuit`, `tension`, `punchline`.
- **En animation** : motifs accrochés à la tête et aux os. Garder `cc['lumiere']` et `cc['recul']` fixes pendant un plan.
- Refaire l'essai : `python3 essai_encrage.py calcul`, puis `python3 essai_encrage.py planche encrage_essai.jpg`.

## Trait FIN (-50 %) : CHOISI PAR KILYAN LE 24/12, 11 h 49. OBLIGATOIRE AVEC L'ENCRAGE MOYEN POUR TOUTES LES PROCHAINES VIDÉOS
- Validé en mouvement par Kilyan le 24/12, 13 h 01.
- **Réglage** : contour de 3 pixels en moyenne en 1080p (6 avant), jamais moins de 2, même de loin ou dans une foule. Ballon et téléphone : même trait.
- **Automatique** : il se met tout seul dès que `cc['encrage']` existe. Rien à ajouter dans les scripts. `cc['trait']=None` : ancien contour.
- **Règles** : plus épais côté ombre, plus fin côté lumière ; visage, plis et doigts toujours plus fins que le contour ; noir teinté par la matière d'à côté ; liserés rose et vert discrets.
- **En mouvement** : contrôlé sur `mouvements/essai_trait_marche.mp4` (marche avec ballon, 18 dessins, city de nuit, 1080p) : aucun trou dans le contour, épaisseur stable à 0,04 pixel près. Le trait ne dépend plus du numéro de l'image.
- **Cordons du sweat** : ils ne rentrent plus dans le tissu pendant la marche (`mouvements/geste.py`).
- **Vidéos déjà finies** : ne pas les recalculer. Sans `encrage`, l'ancien style reste identique.
- Où : `trait.py`. Comparaison du choix : `trait_essai.jpg`. Refaire le contrôle : `python3 essai_marche.py calcul`, puis `python3 essai_marche.py style SORTIE.mp4`.

## CHEVEUX QUI NE REBONDISSENT PLUS, OMBRES DU JOGGING (demande du 24/12 à 13 h 01, validé par Kilyan le 24/12 à 14 h 00)
- **Cause du rebond** : le réglage « cheveux » de `mouvement.py` était à son maximum dès la marche ; toute la coiffure se décalait de 1,7 cm.
- **Courts, bouclés, dégradés, rasés, tresses plaquées, casquette, voile** : fixés au crâne. En sprint ou en saut, seules les pointes des boucles bougent (moins de 0,3 cm).
- **Locks, tresses longues, queue-de-cheval, nuque longue** : racine fixe, les longueurs suivent en douceur (2 cm au plus), sans rebond. Fiche du perso : `longueurs=(noms)`, `souplesse` (plus court = plus petit), `racine` (queue-de-cheval).
- **Contrôle OBLIGATOIRE** pour chaque nouveau perso et avant un rendu où un perso marche ou court : `python3 verif_cheveux.py [cle]`. Les 17 persos validés sont OK en marche, trot et sprint.
- **Jogging et short** (`encrage.py`, fonction `jambes`) : une seule bande d'ombre par jambe, de la hanche à la cheville, qui suit l'axe de la jambe. Chaussures en aplat.
- **Trous entre les locks** : le décor n'y clignote plus (`encrage.py`, fonction `bouche`). Cordons fins : plus de pointillés.
- Test : `mouvements/essai_cheveux_jogging.mp4`. Vidéos déjà finies : ne pas les recalculer.

## TROT DE TOUS LES PERSOS (validé par Kilyan le 24/12 à 14 h 30)
- `mouvements/trot.py` : `clip` = le nouveau trot, pour tous les persos. Bras depuis l'épaule, coude vers 90°, jambe arrière presque tendue à la poussée, talon qui remonte, foulée +30 %, tête calme, bas du maillot calme.
- Mains écartées du maillot (demande du 24/12) : 24 cm du milieu du corps au lieu de 17 (sur Jordan).
- L'ancien trot s'appelle `ancien` : seulement pour les vidéos déjà finies (la bûche). Ne pas les recalculer.
- Contrôle : `python3 verif_foulee.py [cle …]` (tous les persos par défaut).

## GROUPE 4 : 5 GARS (décision de Kilyan, 24/12 à 14 h 30 : 85 % du public est masculin)
- Wei, Mathis, Hugo (26 ans, l'ailier), Bilal (21 ans, le dribbleur), Ravi (27 ans, le milieu). Fiches : `persos/groupe4/`.
- Fatou, Linh et Chloé : fiches gardées dans `persos/groupe4/de_cote/`. NE PAS les faire, NE PAS les supprimer.
- Visages des 5 validés par Kilyan le 24/12 à 15 h 50, ainsi que les coiffures de Bilal et Ravi.
- Coiffures de Hugo, Mathis et Wei validées par Kilyan le 24/12 à 16 h 46 (`coiffures4.jpg`). Mèches des tempes de Hugo refaites ensuite, plus fines et plus souples.
- Bord des cheveux jamais droit (golfes aux tempes) : `persos/groupe4/commun4.py`, pour éviter l'effet casque ou bonnet.
- Planches complètes de Bilal (`bilal.jpg`) et Ravi (`ravi.jpg`) dans `persos/groupe4/` : validées par Kilyan le 24/12 à 16 h 46, puis retouchées à sa demande (barre jaune de Ravi dans le tissu, d'une manche à l'autre ; bords de manches de Bilal unis). Outil : `planches4.py` (style normal).
- Tenues : Bilal n° 17, moitié crème moitié noir, éclair vermillon ; Ravi n° 6, vert olive, facettes crème, traits safran. Aucun logo.
- Planches complètes de Hugo (n° 14, chocolat et bleu glacier), Mathis (n° 4, bleu nuit et corail) et Wei (n° 20, gris acier et rouge) : `hugo.jpg`, `mathis.jpg`, `wei.jpg`, avec la main au repos corrigée. VALIDÉES par Kilyan le 25/12 à 11 h 07, puis petites taches noires de trois quarts enlevées (Hugo, Wei).
- Mèche de tempe ou branche de lunettes derrière le visage : marquer l'objet `o['cote']=-1` ou `1`, `yeux.py` le cache tout seul. Décor vu dans un verre de lunettes : `trait.py` (`verres`) n'encre pas autour.
- Moustache en poils : `commun4.suit_la_levre`, elle suit la lèvre dans toutes les expressions.
- Short clair : `encrage.py` adoucit tout seul la bande d'ombre entre les jambes (elle ressemblait à une tache).
- Motif de manche : utiliser `ourlet(x,y,z)` (commun3) et non `TE.manche` pour les bords, sinon la doublure se mélange au revers.

## PHOTO DES 22 PERSOS (refaite le 25/12 à la demande de Kilyan : BROUILLON, rendu final seulement avec son accord)
- `persos/groupe4/groupe22_brouillon.jpg` (nouvelle version). `groupe22.jpg` : ancienne version, refusée (des bras se traversaient, contour trop gros).
- Bras le long du corps devant, espace visible entre voisins, rangs reculés, contour fin : `trait=.13`, `finesse=.42` pour une image de 3300 pixels.
- Outil : `python3 groupe22.py geo` (volumes), `verif` (rien ne se traverse), puis `rang R 2300` (R = 1 à 4) et `style SORTIE.jpg`. `LARG=2200` : brouillon.
- Planches de Bilal et Ravi : NE PAS les refaire pour la nouvelle main (Kilyan, 25/12).

## VÉRIFICATION OBLIGATOIRE POUR TOUTE SCÈNE À PLUSIEURS (demande de Kilyan, 25/12) : `verif_croise.py`
- AVANT le calcul : aucun corps, bras, vêtement ou ballon ne doit en traverser un autre. `G[nom]=VC.capture(p)` pour chaque perso posé, `VC.boule(...)` pour chaque ballon, puis `VC.exige(G)` : le script s'arrête s'il y a un croisement. Mode d'emploi en tête du fichier.
- Ballon sous le bras : `BRAS_BALLON2` et `CENTRE2` (`decors/chemin.py`). L'ancienne pose faisait entrer le ballon de 6 cm dans le sweat.

## CITY BLINDÉ ET CITY VIDE, NOUVEAU STYLE (demande du 25/12 à 11 h 07 : BROUILLONS, rendu final seulement avec l'accord de Kilyan)
- `decors/images/city_blinde_brouillon.jpg` et `city_vide_brouillon.jpg`, même cadrage qu'avant. `city_blinde.jpg` et `city_vide.jpg` restent les anciennes versions jusqu'à son accord.
- Plus aucun double : 21 persos et un figurant de dos (`persos/groupe4/figurant.py`, jamais de face). Mehdi n'est PAS dans l'image : il arrive dans la vidéo. Le figurant prend sa place au premier plan.
- Outil : `decors/match22.py` (mode d'emploi en tête) : `geo`, `verif` (rien ne se traverse), `couche` 0 à 4 et `vide`, puis `style`. Final : `couche K 1 20`, `vide 1 20`.
- Points du décor réduits dans le nouveau style : `cc['trames']=.35`. Sans cette clé, rien ne change.

## 25/12 : photo des 22 et city vide validés, persos éloignés nets
- **Finales** : `persos/groupe4/groupe22.jpg` (3300 × 2100) et `decors/images/city_vide.jpg` (1080 × 1920).
- **RÈGLE pour toutes les scènes avec des persos éloignés** : passer par `loupe.py`. Chaque perso est calculé seul, 4 fois plus grand, mis en style comme un perso proche, puis réduit. Lissage baissé, yeux, sourcils et bouche repris du calcul, même couleur de peau sur les deux bras, liserés de couleur très discrets, contour fin inchangé. Exemple complet : `decors/match22.py` (`couche`, `loupe1`, `monte`).
- `bras_clairs` (encrage) : enlève l'ombre brune sur un seul bras. Utilisé aussi dans la photo des 22.
- **City blindé** : en attente de l'accord de Kilyan sur l'essai (`decors/images/essai_net_normal.jpg`, `essai_net_zoom.jpg`). Ne pas calculer l'image complète avant. Inès et Enzo courent (trot validé), regard vers le ballon ; la main de Moussa est loin du short de Jordan ; la montre du 22 est à son poignet (elle flottait sur le short de Jordan).

## 25/12 (après-midi) : groupe 5, seconds rôles
- Dossier `persos/groupe5/` : `daronne`, `daron`, `petit_frere`, `recruteur`, `arbitre`, `gerant` (`perso('daronne')`, comme les autres). Outils communs : `commun5.py` (cheveux peignés, moustache qui suit la lèvre, `rides`, `anneaux`).
- `visages5.py` : planche des visages, `visages5_brouillon.jpg`. **En attente de l'accord de Kilyan : ne pas faire les corps ni les tenues avant.** Les hauts visibles sont provisoires.
- L'essai net du city blindé, la photo des 22 et le city vide sont validés (25/12, 15 h).
- **City blindé final** : `decors/images/city_blinde.jpg`, les 22 places calculées avec `loupe.py`, y compris le fond ; main droite de Moussa ouverte ; menton de Karim relevé pour voir ses yeux. Contrôle « rien ne se traverse » passé.
- **25/12, 16 h** : city blindé validé ; visages du daron et de l'arbitre validés. Les 4 autres retouchés (`groupe5/visages5_brouillon.jpg`) et les 6 corps avec leurs tenues (`groupe5/corps5_brouillon.jpg`) : **en attente de l'accord de Kilyan, pas de planches finales avant**.
- **Peau** (demandé pour les seconds rôles) : `commun5.style_propre(st)` + `encrage=dict(scene=…,peau='simple')` : plus de taches vertes des projecteurs, ni points ni raies sur la peau, seulement une ombre simple.
- `groupe5/tenues5.py` : claquettes, costume trop grand, maillot trop grand, tablier, torchon, téléphone, carnet, stylo, carton. `tete_corps` (petit frère) : tête plus grande par rapport au corps, comme un enfant. `corps5.py controle` : rien ne se traverse, mains et ballon compris.

## LISTE DE VÉRIFICATIONS POUR TOUT NOUVEAU PERSO (demande de Kilyan, 25/12)
Outil : `verif_perso.py`, `rapport(p,im,cc)` après le calcul (déjà branché dans `groupe5/corps5.py`). Ne rien montrer tant qu'une ligne dit « À CORRIGER ».
1. **Épaules** : du col au bout de l'épaule, la ligne ne fait que descendre. Aucune pointe, aucune bosse (remontée de 0,8 cm au plus). Enfant : épaules petites, rondes, tombantes.
2. **Nez** : visible de face, de trois quarts et de loin. Bout, narines, ombre d'un côté (`commun5.nez_relief`). Écart de lumière d'au moins 14.
3. **Rien ne se traverse** : corps, habits, mains, objets, ballon (`verif_croise.py`).
4. **À l'œil** : aucun trait noir isolé (sous les bras surtout), bandes des vêtements continues, objets vraiment tenus, aucune tache sur la peau.

- **25/12, 17 h** : tenues, tailles et expressions des 6 seconds rôles validées. Corrections en brouillon (`groupe5/corrections5_brouillon.jpg`) : **attendre l'accord avant les planches finales**.
- Ballon : toujours la taille d'un vrai ballon (rayon .64). Deux mains : `commun5.deux_mains`. Maillot trop grand : `tenues5.trop_grand`. Bandes droites sur une veste : `tenues5.bandes_droites`.

## 25/12 (soir) : LES 6 SECONDS RÔLES SONT DANS LA BASE OFFICIELLE (validés par Kilyan, 25/12, 19 h)
Planches finales : `persos/groupe5/recruteur.jpg`, `daronne.jpg`, `petit_frere.jpg`, `daron.jpg`, `gerant.jpg`, `arbitre.jpg`.

| Perso | Clé | Taille, âge | Tenue | Son expression |
|---|---|---|---|---|
| Le faux recruteur | `recruteur` | 1,76 m, 40 ans | costume trop grand, chemise, cravate rouge, lunettes noires, carnet, stylo | `LOUCHE` |
| La daronne | `daronne` | 1,62 m, 48 ans | veste matelassée rose, claquettes-chaussettes, téléphone | `JUGE` |
| Le petit frère | `petit_frere` | 1,38 m, 10 ans | maillot n° 10 trop grand, ballon | `DEFI` |
| Le daron | `daron` | 1,72 m, 52 ans | survêtement blanc et vert, moustache | `AIE` |
| Le gérant du snack | `gerant` | 1,78 m, 38 ans | tablier rouge noué derrière, torchon | `TRANQUILLE` |
| L'arbitre | `arbitre` | 1,83 m, 45 ans | maillot jaune et noir, sifflet, carton rouge | `SERIEUX` |

- Appel : `perso('recruteur')`, comme les autres. Chaque fiche a `CORPS` (pose de base avec les objets), `SITU` (pose en situation) et son expression.
- Tous inventés : aucune vraie personne, aucun logo.
- Rendu : `commun5.style_propre(style3(cle))` et `encrage=dict(scene=…,peau='simple')`. **En pied : `cc['trait']=.30`, `cc['finesse']=.5`** (contour aussi fin que sur les 22).
- Planches : `groupe5/planches5.py` (`calcul cle`, `planche cle`, `essai cle sortie.jpg vues…`). Les croisements, les épaules et le nez y sont contrôlés.
- Corrigés le 25/12 au soir : oreille du petit frère sans traits (`oreille_douce`), col ajusté à son cou ; vrai col de chemise à deux pointes et veste lisse du recruteur (`tenues5.costume`) ; nuque couverte (`tenues5.nuque`) ; nez de l'arbitre plein de profil (`nez=dict(pont=1)`) ; crâne du daron sans traits entre les cheveux fins (`commun5.meme_encre`).


## 25/12, 21 h 30 : planches des 6 seconds rôles VALIDÉES. Vidéo 1 : « Le faux recruteur »
- 3 images en brouillon : `scenes/images/recruteur1_{bus,main,carnet}_brouillon.jpg`, script `scenes/recruteur1.py` (`bus|main|carnet SORTIE.jpg [div] [ech]`). **Ne pas lancer les images finales sans l'accord de Kilyan.**
- Nouveau décor, à valider avec les images : `decors/bus.py` (bus inventé, ligne « 12 LE CITY », aucun réseau réel).
- Veste du recruteur : `tenues5.veste_libre`, elle passe par-dessus la cuisse quand il lève le genou. `ecrire()` : pose la pointe du stylo sur le carnet.
- Pour les finales : persos éloignés avec `loupe.py` (Enzo, Karim, Moussa, petit frère).

## 26/12 : CORDON, MAINS QUI TIENNENT, PEAU SANS VIOLET (demande de Kilyan ; images envoyées, à valider)
- **Cordon du sifflet** (Kévin et l'arbitre) : `persos/v2/cordon.py`. À chaque pose, le cordon tombe vraiment sur le tissu : il fait le tour du cou, passe par-dessus le col et repose sur la veste. Rien à régler dans les scènes. `p.cordons[0].marge` > 0 = aucun croisement. Pour un badge ou une médaille : `cordon.Cordon(s, couleur, longueur, bout=(objet, épaisseur))`.
- **Contrôle** : `verif_croise.liens(capture)` compare cordons, sifflets, chaînes et sacs avec les habits. Debout, en situation, bras levé : Kévin et l'arbitre OK. La chaîne de Jordan touche son col de 0,5 cm (déjà là avant, perso validé, pas modifié).
- **Mains à la demande** : `mains_poses.py`, même dessin que la main au repos validée. `ecartee` (dans les cheveux), `posee` (à plat), `ecrit` (tient un feutre, `objet_feutre`), `sachet` (pince un paquet ou une chips), `tel`. `ajoute(p,'sachet')` puis `mainl='sachet'`. `oriente(doigts, paume)` donne l'orientation. Sens gauche/droite contrôlé : `hand[1]` (à droite de l'image, de face) = main gauche du perso.
- **Aides de pose** dans `../stmg3d/plans.py` : `bras` (poignet et coude placés dans la scène), `sur_tete` (mains posées sur les cheveux), `tient_paquet`.
- **Peau** : `style_peau.chaude` enlève les ombres violettes sur la peau, après le style.
- `objets/telephone.py` : `main_fine` existe mais les doigts font encore « orteils » de près : ne pas l'utiliser en gros plan.

## 27/12 : vidéo « Le faux recruteur », 3 images FINALES (validées par Kilyan)
- Images : `scenes/images/recruteur1_{bus,main,carnet}.jpg`, zooms : `…_zooms.jpg` (outil `scenes/zooms.py`). Il aime les scènes, le bus et les décors.
- **Manches de veste** : `tenues5.manches_veste`, une seule surface souple de l'épaule au poignet, trois plis au coude, ourlet et poignet de chemise fermés. Cause de l'ancienne cassure : `costume` écrasait aussi le bas des manches.
- **Mains** : `mains_poses.py`, deux positions en plus : `tendue` (serrer la main) et `porte` (carnet posé sur la paume). Stylo : `ecrit` + `objet_feutre`, la pointe est calée sur la page (`recruteur1.ecrit`).
- **Ombre de la veste** : `infos['ombre_douce']` dans `encrage.py` et `veste_egale` dans la scène : petite, fondue, sans bord droit. Contour du bras redessiné quand il passe devant la veste.
- **Traits du visage** : `sans_traits` (sourcils, bouc, cou).
- **Bras plus épais** pour ces images seulement : `GROS` dans `scenes/recruteur1.py` (petit frère, Enzo). Leurs fiches ne changent pas.
- Persos du fond calculés avec `loupe.py`.

Versions finales du 27/12 : `scenes/images/recruteur1_bus.jpg`, `recruteur1_main.jpg`, `recruteur1_carnet.jpg` (1080×1920).
- Calcul final : `python3 scenes/recruteur1.py bus|main|carnet SORTIE.jpg .5 10` (tout en double puis réduit : bords lisses). Ajouter `garde` pour refaire seulement le style.
- Moustache et bouc du recruteur dans une scène : `poils_nets` les redessine à l'encre, fins et nets (jamais les poils bruts, qui font des taches de loin).
- Stylo : carnet dans la main proche de la caméra, stylo dans l'autre, pour voir le pouce et les doigts qui le pincent (`ecrit`).
- En double, les traits intérieurs (doigts, cravate, col) sont cherchés à la taille normale (`double`), sinon ils disparaissent.

## 29/12 : corrections de la base commune (avant/après : `scenes/images/base_28-12_avant_apres.jpg`, montré à Kilyan)
Rien à changer dans les plans ni les montages : **il suffit de relancer le programme (nouveau `anim.py` ou `atelier.py`) et de recalculer le plan**. Les dessins et les vidéos déjà calculés gardent l'ancien aspect.
- **Moustaches** (`persos/groupe4/commun4.py`, `suit_la_levre`) : elles bougent d'un seul bloc avec la lèvre, jamais coupées. Recruteur : `poils_nets` suit la vraie ligne de la moustache (`axe`, transmis par `encrage.infos`).
- **Main sur le genou** (`mains_poses.py`, position `genou`) : doigts longs et séparés, posés sur le pantalon. Le daron l'a toute seule : une main « ouverte » qui arrive sur un genou devient « genou » (`tenues5.main_genou`). Dans `CORPS`, il est un peu plus penché, sinon son bras était trop court pour toucher le genou. Vérifié sur `e_genou` : le geste s'enchaîne bien.
- **Pointes noires** (`trait.py`) : chaque perso a son propre contour, plus de pointes là où deux persos se touchent.
- **Ombres des vestes et sweats** (`encrage.py`, `souple`) : ombre fondue sous le bras, plus de bloc foncé. Les maillots ne changent pas.

## 30/12 : la bouche qui parle, commune à tous les persos (TECHNIQUE VALIDÉE le 31/12 : on garde les 9 formes et le calage)
L'attaquant est Yanis, confirmé le 31/12. Son visage de gros plan est validé (01/01, 17 h 48).
Essai : `scenes/images/bouche_essai_attaquant.mp4` (Yanis le Solo, voix de Zak, réplique 4 du débrief). Plan : `scenes/parle_essai.py`.
- **Outil** : `parle.py`, mode d'emploi en haut du fichier. `Voix(son, mots=…)` lit le fichier son et le temps des mots, `parle(t)` donne le visage de celui qui parle, `ecoute(t)` celui qui écoute, bouche fermée.
- **9 formes** : repos, M/B/P (lèvres fermées), F/V (dents sur la lèvre), S, I, È, A, O, OU. Réglages existants, plus `fv` (dents posées sur la lèvre) et `lie` (lèvres qui s'ouvrent sans saut) dans `persos.py`. Sans `lie`, rien ne change pour les autres scènes.
- **Calage** : phonèmes du texte recalés sur la vraie voix (espeakng-loader et librosa, à installer avec pip) ; Rhubarb en mode phonetic sert de secours sans texte (chemin dans `RHUBARB`). `controle()` vérifie les fermetures et l'avance des lèvres sur le son.
- **Calcul** : dans `semaine1/anim.py`, mettre `"tout24":1` (24 dessins par seconde, obligatoire quand un perso parle). Environ 45 s par dessin en gros plan 1080 px.
- **Montage** : poser le son à `Voix.debut` et ne le décaler qu'une fois.

## 01/01 : gros plan et jeu d'acteur (STYLE VALIDÉ par Kilyan le 01/01 à 17 h 48, pour les gros plans de TOUS les joueurs)
Essais : `scenes/images/bouche_essai_attaquant.mp4` (Yanis, réplique 4) et `scenes/images/bouche_essai_gardien.mp4` (Sofiane, réplique 2). Plans `p_parle` et `p_gardien` dans `scenes/parle_essai.py`.
- **`gros_plan.py`** : `p=gros_plan.visage(P_(c,**gros_plan.reglages(c)))`, la même ligne pour TOUS les persos en gros plan. Nez dessiné, intérieur des oreilles, cheveux mats à mèches fines (Yanis : `espagnol_fin`, frange courte, sourcils toujours visibles). Une seule ombre douce sur le côté du visage, jamais sur le nez ni la bouche (`encrage.py`). Sans ces réglages, rien ne change pour les autres scènes.
- **`parle(…)`** : `fort=((t0,t1,1.3),…)` ouvre plus la bouche sur les mots forts ; `tient=1` garde le sourire à la fin ; `plein=1` articule la bouche pleine.
- **Visage** : réglage `joue` (de -1 à 1), une joue gonflée.
- **Tacos** : `objets/tacos.py`, main `tacos` dans `mains_poses.py`. `tacos.dans_la_main(p,1)`, puis `mainr='tacos'`. Aucune marque.
- **Mémoire** : activer 8 Go de swap avant un calcul long, sinon l'atelier est coupé ; `"suite":1` reprend où il s'est arrêté.
- **Retouches du 01/01** (images : `scenes/images/gros_plan_yanis.jpg`, `gros_plan_sofiane.jpg` ; les 2 mp4 datent d'avant) : sourcil levé en courbe douce, mâchoire sans creux sous l'oreille, pli de la joue pleine adouci, cheveux mats pour tous, barbe faite de petits poils avec un bord progressif (rien sur les oreilles ni le cou). Tout est dans `gros_plan.visage`.
- **Mâcher** : `gros_plan.mache(t, ouverture)` fait gonfler et dégonfler la joue au rythme de la mâchoire.
- **Le gardien est Sofiane**, confirmé le 01/01.
- **Encre en gros plan : dosage MOYEN, demandé par Kilyan le 01/01 à 11 h 07** (Yanis compris ; les filles restent en léger). Ombre nette d'un côté, d'un ton plus foncé que la peau ; petits points au bord de l'ombre, quelques raies dedans ; traits fins selon l'expression (front, coin de l'oeil), jamais sur les joues (« on dirait des cicatrices »). Réglé tout seul par `gros_plan.visage`. La peau lisse est réservée aux seconds rôles.
- **Stabilité** : points et raies sont accrochés à la tête, pas à l'écran, et s'effacent là où ils se tassent (`serre` dans `encrage.py`). Contrôle du 01/01 sur 20 images pendant qu'ils parlent : décalage nul, 97 à 99 % identiques d'une image à la suivante.

### Pour Footzone et Footzone 2 : mode d'emploi du gros plan (01/01, 17 h 48)
1. `import gros_plan` puis `p=gros_plan.visage(P_(c,**gros_plan.reglages(c)))`. Tout le reste (encre MOYEN, ombre, points, traits, sourcils, cou, barbe) se règle tout seul.
2. Ne pas mettre `scene='jour'` ni `'calme'` sur un joueur. Les filles restent en léger ; la peau lisse est réservée aux seconds rôles.
3. Seuls Yanis et Sofiane ont été contrôlés : regarder une image fixe de chaque autre joueur avant de l'animer.
4. Corrigé à 17 h 48 : sourcil levé en un seul arc arrondi (`persos.py`) ; plus de ligne entre le cou et la peau du col (`cous` dans `trait.py`) ; ombre du cou fondue, sans raies (`encrage.py`). Un plan déjà commencé avec `gros_plan` doit être fini avec la même version, sinon le cou change en cours de plan.
5. **Les deux mp4 `bouche_essai_*` gardent l'ancien style : Kilyan ne veut pas les recalculer.** Le mouvement (points stables, sourcil, joue) se vérifie dans « 1 degré ».
Images : `scenes/images/gros_plan_yanis.jpg`, `gros_plan_yanis_details.jpg` (avant / après), `gros_plan_sofiane.jpg`.
