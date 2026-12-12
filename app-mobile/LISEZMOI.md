# FootZone en vraie appli (App Store et Google Play)

Le dossier `app-mobile` emballe FootZone dans une vraie appli iOS et Android avec **Capacitor**.
L'appli ouvre https://footzone.app en direct : chaque modif du site est dans l'appli tout de suite, sans republier sur les stores.

Ce qui est natif dans l'appli : vibrations (Haptics), partage natif, localisation avec la demande d'autorisation du téléphone,
barre d'état et écran de démarrage aux couleurs FootZone, bouton retour Android, page « Pas de réseau », icône FootZone.

## Tester tout de suite sur Android (gratuit)
1. Sur GitHub : onglet **Actions** > **Appli mobile** > la dernière exécution verte.
2. En bas, télécharge **FootZone-android-test** (un .zip avec `app-debug.apk`).
3. Envoie l'APK sur un téléphone Android et ouvre-le (autoriser « sources inconnues »).

## Google Play (25 $ une fois)
1. Créer le compte sur https://play.google.com/console (compte personnel, pièce d'identité).
2. Trouver **12 testeurs** (adresses Gmail) pour le **test fermé de 14 jours**, obligatoire pour un compte personnel.
3. Claude ajoute ensuite la version signée (.aab) au workflow : il faudra créer une clé de signature, gardée dans les « secrets » GitHub, jamais dans le code.

## App Store (99 $ par an)
1. S'inscrire à l'Apple Developer Program (particulier) : https://developer.apple.com/programs/enroll/
2. Donner à Claude l'identifiant d'équipe (Team ID) : il ajoute la signature et l'envoi vers TestFlight dans le workflow (les certificats vont dans les secrets GitHub).
3. Avant l'envoi en vérification : captures d'écran, texte de la fiche, lien de la politique de confidentialité, compte de démo pour Apple.

## Encore à faire avant la vérification Apple
- **Notifications natives** (APNs / Firebase) : les notifications web ne marchent pas dans l'appli, il faut les brancher en natif.
- **Liens universels** : pour que les liens footzone.app (et les mails de connexion) ouvrent l'appli.
- Point de vigilance : Apple peut refuser une appli qui ressemble trop au site (règle 4.2). Les fonctions natives ci-dessus et les notifications natives réduisent ce risque.
- Vérifier le risque sur le nom FOOTZONE (marque déposée en classe 09) avant de publier.

## Commandes (pour un ordinateur avec Node 22)
```
cd app-mobile
npm ci
npm run android   # ouvre Android Studio
npm run ios       # ouvre Xcode (Mac obligatoire)
```
