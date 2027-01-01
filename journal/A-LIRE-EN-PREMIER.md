# FootZone : à lire en premier (sauvegarde du 23/12/2026, 21 h)
Ce dossier sert à reprendre le projet dans n'importe quelle nouvelle conversation, même si la mémoire de Claude est pleine.
**À dire à Claude dans une nouvelle conversation :** « Lis le dossier journal/ de la branche studio du dépôt footcontactzone-sys/footzone, puis reprends. »

| Fichier | Contenu |
|---|---|
| `REGLES.md` | toutes les règles de Kilyan (vidéos, voix, persos, textes, publication) |
| `APPLI.md` | ce que fait l'appli, son histoire (PR 1 à 65), les SQL, ce qui reste |
| `VIDEOS.md` | toutes les vidéos, publiées ou prévues, avec leurs fichiers |
| `CALENDRIER.md` | ce qui sort et quand, avec les textes prêts à copier |
| `IDEES.md` | projets en attente, sans date (musique épique, « Les légendes du city », format long) |
| `SOURCES.md` | d'où vient chaque son et chaque image, et ce qui reste à vérifier |
| `3D.md` | persos, décors, objets, outils 3D et temps de calcul |
| `TACHES-PROGRAMMEES.md` | ce qui tourne tout seul |
| `CONVERSATION-AVIS-3D.md` | résumé de la conversation d'avis et de prompts 3D : décisions, leçons, prompts prêts |
| `CONVERSATION-PERSO-3D.md` | résumé de la conversation « Persos 3D » : persos, bouches, gros plans, essai de la reprise de volée |
| `CONVERSATION-FOOTZONE-2.md` | résumé de « Footzone 2 » : « 1 degré », ses règles, ses commandes, la prochaine étape |
| `CONVERSATION-FOOTZONE.md` | **résumé complet de la conversation « Footzone »** (vidéos de la semaine, publication, appli) : rôle, état, toutes les règles, commandes, prochaine étape |
| `../images-validees/`, `../voix/anciennes/`, `../sauvegarde/scripts-de-travail/` | images, voix et scripts rangés le 1/01 au soir |
| `CONVERSATION-*.md` | pour les autres conversations FootZone, quand elles auront écrit leur résumé (voir en bas) |
| `../voix/TEXTES.md` | toutes les voix de Mehdi et leur texte exact |
| `../references/METHODE-EGO.md` | méthode du youtubeur EGO (structure, voix, zooms, silences) et comment l'appliquer ; script « Qui a tué ton ballon ? » en attente de validation |
| `../references/VOIX.md` | **la voix fixe de chaque perso** (choix de Kilyan, 30/12) et les règles pour les faire parler : à lire avant toute vidéo où un perso parle |

## Le projet en 5 lignes
- FootZone = appli web gratuite de foot amateur : https://footzone.app. Carte des city, matchs, classements, messages, débats.
- Dépôt : `footcontactzone-sys/footzone` (public). Appli = `index.html` + `sw.js` + SQL dans `supabase/`.
- Cible : gars de 17 à 34 ans qui jouent au city, France, d'abord Lyon.
- Vidéos : voix off de Mehdi, drôle, persos 3D, publiées sur TikTok, Instagram et Facebook.
- Lancement en novembre 2026. Plus de 100 inscrits depuis le 13/12.

## Les branches
| Branche | Rôle |
|---|---|
| `main` | l'appli en ligne. Protégée : une pull request, puis Kilyan clique sur Merge |
| `studio` | outils vidéo, 3D, voix, règles, ce journal |
| `media` | les vidéos finales, avec un lien direct pour les publier |
| `rendus-3d` | images de calcul temporaires |

Toujours `git pull --rebase` avant de pousser sur `studio` : plusieurs conversations y travaillent.

## Qui fait quoi
- Claude publie sur Instagram et Facebook (outil Windsor) **seulement après le « go » de Kilyan, vidéo par vidéo**.
- Kilyan publie sur TikTok, poste les commentaires et les épingle.
- Kilyan fusionne les pull requests et lance les SQL dans Supabase.

## Sécurité, sans exception
- Aucune clé, aucun mot de passe, aucun numéro de carte dans une conversation ni dans ce dépôt (il est public). Les clés vont dans la table privée `pro_secrets` ou les secrets Supabase.
- Jamais la clé `service_role`. Ne pas activer le blocage d'IP de Brevo.
- Les emails des joueurs ne se copient nulle part et ne servent ni à la pub ni au concours.
- Rien n'est acheté sans en parler avant.
- Enregistrements d'écran : cacher noms, visages, photos et position.

## À faire bientôt
1. Concours : PR 65 fusionnée et SQL lancé (Kilyan, 23/12). La notif du 26/12 à 10 h annonce « jusqu'à 2 maillots » avec les paliers. Dans tous les contenus : **« jusqu'à 2 maillots »**, 1 dès 10 participants, 2 dès 20. Règlement (vérifié dans l'appli le 29/12) : **réplique de maillot, version supporter**, du club ou de la sélection de son choix, dans la limite des modèles disponibles, **valeur jusqu'à 85 €**. Dans les légendes, écrire « répliques de maillot » (demande de Kilyan, 29/12).
2. 24/12 13 h : réveillon en 3D (`../reveillon3d/LEGENDES.md`). 25/12 13 h : la bûche en 3D (`../buche3d/LEGENDES.md`). 26/12 : concours.
3. 26/12 : regarder combien des comptes débloqués le 23/12 se sont connectés.
4. 4/01 : messages sur les réseaux pour trouver des joueurs à Lyon. 5/01 : gagnants du concours.
5. Vidéo « Blindé » 3D + vraie vie : script dans `../blinde3d/SCRIPT.md`, attend la validation de Kilyan (idée : 29/12 18 h).
6. En 3D : pouce et trot validés, images finales du city faites (voir `CONVERSATION-AVIS-3D.md`). Groupe 3 après le Réveillon et la bûche.

## Pour que chaque conversation se sauvegarde
À coller dans chaque autre conversation FootZone :
> Écris un résumé complet de cette conversation (décisions, règles, ce qui est validé, ce qui attend mon avis, ce qui reste à faire, prompts utiles) dans journal/CONVERSATION-NOM.md, branche studio du dépôt footcontactzone-sys/footzone. Le dépôt est public : aucune clé, aucun email, aucun chiffre privé, aucun nom de proche. Fais git pull --rebase avant de pousser.
