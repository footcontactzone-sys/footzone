# « Il t'a humilié » (24,5 s) : EN ATTENTE DE VALIDATION par Kilyan (script et images fixes envoyés le 22/12)
Pas de voix ElevenLabs avant son accord. Durées estimées avec le débit mesuré de Mehdi (3,5 mots par seconde).

| Temps | Image | Voix de Mehdi |
|---|---|---|
| 0 à 4 s | scène 3D `dribble-4s-hd`, gros titre « IL T'A HUMILIÉ. TU CONNAIS MÊME PAS SON NOM. » dès la 1re image | « Wesh, y a toujours un gars au city qui te met la misère, et tu sais même pas comment il s'appelle, wallah. » (déborde jusqu'à 6,2 s) |
| 4 à 8 s | gros plan 3D de Rayan dégoûté | « Avec FootZone, c'est fini l'anonymat frère. » (FootZone à 6,6 s) |
| 8 à 14 s | vraie appli : Classement > Par terrain | « Tu choisis ton city, tu regardes le classement, et t'as les meilleurs du terrain, votés par les gars du coin. » |
| 14 à 19 s | vraie appli : podium du terrain, Mehdi 1er, Rayan 7e | « Premier, Mehdi. Voilà, ton traumatisme il a un prénom. Rayan, septième, trois votes, que ses cousins, miskine. » |
| 19 à 20,5 s | Rayan crie, poing levé | « Il demande la revanche direct. » |
| 20,5 à 24,5 s | affiche de fin inédite « MATCH RETOUR » | « Envoie ça à celui qui t'a mis un pont. Footzone point app. » |

- Sons : ceux de la scène 3D, boom sur « prénom », snipe sur « cousins », « ahhh » au cri de Rayan. Musique plus basse que la voix.
- Appli : `app.js` lance le vrai index.html du dépôt en local avec des joueurs d'exemple (rien n'est lu ni écrit dans Supabase). Le vrai classement par terrain compte les votes.
- `hum3d.py` (images 3D fixes, à lancer depuis 3d/) et `hum_img.py` (textes, téléphone, affiche).
