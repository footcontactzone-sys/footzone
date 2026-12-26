# « Le STMG a réveillé le groupe du city » : dimanche 27/12, 18 h
**BROUILLON, à valider par Kilyan (script, voix, images). Rien n'est publié sans son « go ».** Demande du 25/12, 21 h 32 : style mème TikTok, images fixes de nos persos 3D, petits zooms, gros textes, aucun extrait d'anime, de film ou de streamer. Ton gentil : le STMG gagne à la fin.

## Voix (Mehdi, eleven_v4, script de Kilyan mot pour mot)
> Wesh, le groupe du city il est mort depuis deux mois, et c'est le STMG qui l'a réveillé, wallah. Le gars en général, il a fait un sondage, un tableau, trois graphiques. Zéro match. Le STMG, lui, il a colorié le terrain. Et après, il a ouvert Footzone. Un match, dix joueurs, dix-huit heures. Terminé. Alors, c'est qui le génie maintenant, hein ? Footzone point app.

Flow ElevenLabs `oquu3tSYt1hrtfTMhMQ5` : prise 1 `L02MUcGMkR72qI3fpTu7` (20,88 s, un vrai blanc avant « Zéro match »), prise 2 `h6B9BUpVHncHxuUi9fzh` (20,32 s, plus enchaînée). Les temps des mots se relisent gratuitement avec le statut du flow. `cadence.py` est calé sur la prise 1.

## Étapes de l'appli : toutes vérifiées dans index.html le 25/12
Fiche d'un city → Matchs → « Créer un match ici » → date et heure, nombre de joueurs (10 par défaut) → « Créer le match » → « Match créé. Partage-le pour compléter l'équipe » → « Inviter » (le message de Kévin dans le groupe est le vrai texte de ce bouton) → les joueurs rejoignent, 1/10 jusqu'à 10/10. Captures : `node app.js` avec `VH=874` (serveur local, port 8765). Joueurs inventés : mention « Exemple ».

## Refaire
`atelier.py DOSSIER --atelier` (plans A, B, C0 à C4, D0, D1, F en 1080, 4 échantillons, environ 4 min en tout), `atelier.py DOSSIER style`, `node chat.js` (écran du groupe, aucune marque), `monte.py SORTIE.mp4 DOSSIER --fixes …`, `planche.py`.

## Commentaire à épingler (Kilyan)
Tag le STMG de ton groupe, il mérite des excuses 😭

## Images corrigées (26/12)
Dans `rendus/` (1080 x 1920, déjà stylées, prêtes pour `monte.py`) : `python3 monte.py SORTIE.mp4 rendus --fixes 0.6,1.8,4.9`.
Changé à la demande de Kilyan : cordon du sifflet, téléphone posé sur la table (la main ne réussissait pas), mains de Hugo dans les cheveux, coudes de Kévin sur la table, feutre et main à plat, paquet de chips pincé, textes au-dessus du téléphone.
Montage complet : `python3 monte.py SORTIE.mp4 rendus` (appelle `son.py`, 22,4 s, environ 2 min). Titre « MON CITY » décalé à gauche le 26/12 pour qu'on le lise en entier. Son : grillons quand le groupe est mort, notif, vine boom sur « wallah », « zéro match » et la fin, « ahhh » dans un blanc, feutre, snipe sur « terminé », chips qui croque après « hein ». Textes : `LEGENDES.md`.
