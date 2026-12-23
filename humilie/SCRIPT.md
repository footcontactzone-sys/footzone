# v2 (23/12, 14 h 15) : « faut choquer ». Montage et mise en scène refaits, même voix
Demande de Kilyan : améliorer le montage et la mise en scène, avec les nouveaux designs. En attente de son « go ».

**v3, 16 h 50 : « ralentit un peu au début, on a même pas le temps de comprendre ».** La voix démarre 1,6 s plus tard, la vue du ciel est enlevée. Chute 1 s, foule 1,15 s, rembobinage 0,4 s avec « REGARDE BIEN. », passement 0,85 s, crochet 1,1 s, chute entière 1,15 s, visage 0,9 s. Règle à garder : au début, pas de plan de moins de 0,8 s environ, sauf une transition. Les temps du tableau sont ceux de la v2 : ajouter 1,6 s après 5 s.

| Temps | Image | Pourquoi |
|---|---|---|
| 0 à 0,4 s | la chute, vue du dessus : Rayan s'écrase tête en bas vers nous | on voit enfin l'humiliation, dès la 1re image |
| 0,4 à 1,1 s | les gars du city explosent (Jordan, Yanis, Karim, Kévin, l'Ancien, Lucas) : « DEVANT TOUT LE MONDE. » | la honte, c'est le public |
| 1,1 à 3,6 s | rembobinage, passement, crochet sur « misère », chute entière | on comprend ce qui s'est passé |
| 3,6 à 4,9 s | étalé vu du ciel, puis son visage au sol, il ferme les yeux | silence, oreilles qui sifflent |
| 4,9 à 7,2 s | vrai plan filmé : un gars sur son téléphone, « une vraie appli, gratuite » | règle VRAIE-VIE |
| 7,2 à 18 s | vraie appli, coupée toutes les 3 s au plus : vote des gars du coin, visage de Mehdi, flashback rouge sur « traumatisme », Rayan au sol sur « miskine » | plus jamais 11 s de téléphone figé |
| 18 à 23,9 s | cri, affiche « Match retour », « Appli gratuite » | |

Fabriquer : `3d/chute6.py` (chute), `3d/foule6.py` (foule et vote), `3d/neuf.py video5.py` (dribble), `3d/neuf.py humilie5.py` (cri, affiche), puis `montage2.py` (image) qui appelle `son2.py` (son). Instants partagés : `decoupe.py`. Les photos du classement sont les nouveaux persos (`app.js`).
Piège : avec les nouveaux yeux, un décor calculé à part garde des morceaux de visage au sol. `3d/nettoie_decor.py` les efface (déjà branché dans `video5.py`).

---
# v1 : « Il t'a humilié » (24 s) : VALIDÉ par Kilyan le 22/12 à 14 h 26, avec corrections
Sortie visée : mercredi 23/12 à 18 h. Si ce n'est pas prêt : 27/12, en refaisant la capture (`app.js`), car le bandeau du concours change le 26/12. Rien n'est publié sans son « go » après visionnage.

## Voix (une seule prise, générée le 22/12)
ElevenLabs eleven_v4, voix ELBUhw2Z1b7OUu3aGSX5, 23,4 s, génération rQrmpBIcRZusuT6EcTub (flow KyeDArbh9JNaYcUNGNUT). Mots calés dans `hu_w.json`. Fichier : `voix.mp3`.

Blancs entre les phrases raccourcis de 1,06 s au total (`coupes.json`, uniquement dans les silences), demandé le 22/12 à 15 h 12. Durée : 23,9 s.

| Temps | Image | Voix de Mehdi |
|---|---|---|
| 0 à 4 s | scène 3D `dribble-4s-hd`. Gros titre jusqu'à 1,5 s, donc parti avant le passement | « Wesh, y a toujours un gars au city qui te met la misère, et tu sais même pas comment il s'appelle, wallah. » |
| 4 à 7,2 s | plan 3D 2 : Rayan dégoûté | « Avec Footzone, c'est fini l'anonymat frère. » (Footzone à 5,3 s) |
| 7,2 à 12 s | vraie appli : National > Par terrain. Sur « les meilleurs du terrain », le bandeau du concours sort et le podium se place au milieu | « Tu choisis ton city, tu regardes le classement, et t'as les meilleurs du terrain, votés par les gars du coin. » |
| 12 à 18 s | podium immobile jusqu'à « prénom » (la photo de Mehdi grossit sur le boom), puis une seule descente jusqu'à Rayan, dont la ligne s'éclaire sur le snipe | « Premier, Mehdi. Voilà, ton traumatisme il a un prénom. Rayan, septième, trois votes, que ses cousins, miskine. » |
| 18 à 20,1 s | plan 3D 4 : cri (0,6 s sans voix), puis bouche immobile | « Il demande la revanche direct. » |
| 20,1 à 23,9 s | affiche de fin « Match retour » dans le city de nuit | « Envoie ça à celui qui t'a mis dans le vent. Footzone point app. » |

## Fabriquer la vidéo (dans `humilie/`)
1. `node app.js` : captures de la vraie appli (podium, photo de Mehdi, descente, ligne de Rayan) (index.html du dépôt servi sur localhost:8765) avec des joueurs inventés validés. Rien n'est lu ni écrit dans Supabase. Mention « Exemple » sous le téléphone.
2. Clips 3D : `3d/pretes/dribble-4s-hd.mp4` et `3d/pretes/humilie/` (plan2, plan4, mehdi).
3. `python3 montage.py sortie.mp4 ../3d/pretes/dribble-4s-hd.mp4 ../3d/pretes/humilie voix.mp3` (appelle `son.py`).
- Téléphone : 864 px de large (80 %), à la même place du début à la fin. Un seul défilement de la liste.
- Sons : scène 3D, boom sur « prénom », snipe et flash sur « cousins », « ahhh » sur le cri. Musique drill à partir de 4 s, sous la voix. Aucune saturation.

## Règle sous-titres (Kilyan, 23/12 17 h 14 : « les sous-titres collent pas avec la voix »)
- Dès que Mehdi parle, le texte à l'écran = ses mots exacts, dans l'ordre, sans en sauter. Pas de phrase d'affiche inventée pendant la voix.
- Les gros titres (« IL T'A HUMILIÉ. ») sont permis seulement quand il ne parle pas : donc à la fin, jamais au début.
- Info en plus (« appli gratuite ») : petite mention à côté de l'adresse, jamais au format sous-titre.
- Liste des sous-titres : `J_` dans montage2.py, calée sur les numéros de mots de voix.json. Comparer mot à mot avant d'envoyer.

## Règle fin + couverture (Kilyan, 23/12 17 h 39)
- La dernière image de chaque vidéo = sa couverture (miniature du profil) : scène forte qui résume l'histoire + gros titre d'accroche + logo + footzone.app. Une scène neuve par vidéo.
- Tout tient entre y 240 et y 1680 (la grille du profil coupe le haut et le bas).
- « Footzone point app » : musique coupée pendant la phrase, chaque mot au même volume (le « app » d'ElevenLabs sort souvent 8 dB trop bas), un peu ralenti. Prise nette réutilisable : humilie/point-app.wav (même voix de Mehdi).
- Scène 3D de la couverture : 3d/couv6.py (mode --atelier : les persos restent chargés entre deux réglages), retouches 3d/couv6_retouche.py.

## Règle début (Kilyan, 23/12 18 h 38 : « il parle trop tard, on a déjà perdu l'audience »)
- La voix part à la 1re image (0,03 s). Jamais de scène muette au début.
- Le gros titre de la 1re image = la 1re phrase de Mehdi, écrite en entier (lisible sans le son).
- Garder quand même des plans d'environ 0,8 à 1 s : pour gagner du temps on enlève un plan, on n'accélère pas.
- Un blanc court (0,7 s) après la punchline est permis si l'image et le son explosent (la foule), sans texte dessus.
