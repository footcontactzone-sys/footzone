# « Il t'a humilié » (24 s) : VALIDÉ par Kilyan le 22/12 à 14 h 26, avec corrections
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
