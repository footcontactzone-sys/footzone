# L'appli FootZone : fonctions, histoire, SQL
En ligne : https://footzone.app (GitHub Pages, domaine chez Cloudflare). Données et comptes : Supabase. Cache actuel : v85 (v86 avec la PR 65).

## Ce qu'elle fait
- **Carte** : city, clubs et terrains de toute la France (Data ES + OpenStreetMap), fiche avec éclairage, revêtement, accès, avis, photos, tchat, itinéraire. Bouton ballon : matchs à venir, en cours, passés, annulés.
- **Matchs** : créer, rejoindre, répéter chaque semaine, équipes équilibrées, rappels, score validé, points au classement.
- **Chaud ce soir** : notif de groupe dès 4 joueurs dans la zone. **Matchs proposés** : mercredi, vendredi, samedi, dimanche.
- **ClassementZone** : national, région, département, ville, terrain. Ma carte joueur. Concours du Nouvel An.
- **ZoneDébat, ZoneMessage, ZoneRoulette (clips), stories.**
- **ZoneTribune** : matchs pros, pronos, Ma compo, compo des fans, ligues de pronos entre potes, classements. Source : football-data.org (gratuit).
- **ZoneActu** : articles des sites de presse. **Assistant ✨**, visite guidée, « Quoi de neuf ».
- **Compte** : ville demandée à l'inscription, alerte si l'email a l'air mal tapé, compte privé.
- **Stores** : dossier `app-mobile/` (Capacitor, iOS et Android) prêt, pas encore publié.

## Histoire
| Date | PR | Quoi |
|---|---|---|
| 16/10 | 1 à 12 | barre du bas à glisser, réglages iPhone, tuto d'installation |
| 17 au 20/10 | 13 à 20 | conformité, page 404, passage sur footzone.app, visite guidée |
| 24 et 25/10 | 21 à 29 | nouveau logo (épingle + ballon, texte pochoir), compte privé |
| 3/12 | 30 | onglet fantôme corrigé, itinéraire sur la carte |
| 12/12 | 32, 33 | filtre et signalements pour les stores, démarrage fluide |
| 13/12 | 34 à 52 | classement, notifs façon Instagram, suggestions, ZoneTribune, Ma compo, Chaud ce soir, ligues de pronos, carte joueur, « Quoi de neuf » |
| 14 au 16/12 | 53 à 56 | Google et IA (SEO), matchs proposés, réparation de `sw.js` |
| 19/12 | 57 | bugs du 19/12 |
| 21/12 | 58 à 60 | concours du Nouvel An, égalités, paliers |
| 23/12 | 61 à 64 | ville à l'inscription, origine des inscrits, zone élargie, matchs sur la carte, bouton + déplacé, alerte email |
| 23/12 | **65, ouverte** | concours aligné sur les paliers, assistant ZoneTribune, cache v86 |

## SQL (dossier `supabase/` de main)
- À lancer : `migration-verif-2026-12-23.sql`, après la fusion de la PR 65 et avant le 26/12 à 10 h.
- Tous les autres ont été demandés à Kilyan au moment de leur PR. En cas de doute, ils peuvent être relancés : ils n'effacent rien.
- Le 23/12 : « Confirm email » coupé dans Supabase (Authentication > Sign In / Providers > User Signups), anciens comptes bloqués débloqués, message envoyé à ces joueurs.

## Concours du Nouvel An (26/12 au 4/01)
- Lien perso `?p=pseudo`. Un pote compte s'il s'inscrit pendant le concours et joue un match validé.
- Moins de 10 participants : pas de lot. 10 à 19 : 1 maillot pour le plus actif. 20 et plus : 2 maillots.
- Égalité : celui qui a atteint son score en premier. Gagnants le 5/01.
- Mention obligatoire : « Concours gratuit, sans achat, règlement dans l'appli. Ni organisé ni parrainé par Instagram, Facebook ou TikTok. »

## Idées validées, pas encore faites
- ZoneTribune : afficher « Trêve : reprise le… » et mettre en avant les championnats qui jouent.
- Matchs proposés : seulement des city gratuits.
- Proposer « Ma carte joueur » juste après un premier match validé.
- Une page par ville pour Google.
- Publier sur l'App Store et Google Play.
