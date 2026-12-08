# MUVIXA 4.17-dev.7 — canal Dev (essais)

Version d'essai, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4306, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

| Appareil | Fichier | SHA-256 |
|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.7-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.7/MUVIXA-4.17-dev.7-arm64-v8a.apk) | `5d171ad8bbad013f2e2228405a033854c41ceaf059c10f55973f01756d027936` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.7-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.7/MUVIXA-4.17-dev.7-armeabi-v7a.apk) | `ae97b1976a5169aef51352d7445277619b9ae222e248d9c3c0fbb3373561c12d` |

## Version Test (s'installe à côté de MUVIXA, ne touche à rien)

Appli séparée « MUVIXA Test » (`app.muvixa.player.test`, icône TEST) : sources et réglages à ajouter (ou à reprendre avec le code de synchronisation), pas de mise à jour intégrée, connexion Google Drive / OneDrive possiblement refusée. Construite désormais avec `./gradlew -PmuvixaTest assembleRelease`, sans rien modifier dans le code ; identifiant et nom vérifiés sur les fichiers ci-dessous.

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.7-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.7/test/MUVIXA-Test-4.17-dev.7-arm64-v8a.apk) | `3af97d6beb6f84ed86c26e1852f523c070188c43cd7606e8affb436ac280158f` |
| 32 bits | [MUVIXA-Test-4.17-dev.7-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.7/test/MUVIXA-Test-4.17-dev.7-armeabi-v7a.apk) | `3f5d32b3b677f9cb37fbbf76974ed2ec976ca9a93189f9060cde33588534c3a8` |

## Nouveautés par rapport à 4.17-dev.6

- Remplacement d'abonnement : l'annulation remet aussi les catégories écartées et les favoris présents dans les deux abonnements ; une annulation qui échoue est retentée au démarrage suivant au lieu d'être perdue.
- Catégories réglées depuis Mon espace : une commande annulée ne revient plus, une relance n'écrase plus ce qui a changé depuis, et une horloge fausse (navigateur ou appareil) ne bloque plus l'expiration.
- Ajout d'une source : il continue même si tu quittes l'écran pendant l'import.
- Message clair quand le fournisseur refuse avec « HTTP 407 » (souvent trop d'appareils connectés).
- Petits appareils avec de très grosses listes : MUVIXA propose de n'importer que ce que tu regardes.
- Petites box : logo fixe au démarrage (moins de blocages pendant le chargement).
- Android 7 : plus de fermeture quand Android refuse de lancer un enregistrement.
- Sauvegardes et données chiffrées : fichiers malformés refusés tout de suite.

Version précédente : [4.17-dev.6](../4.17-dev.6/README.md).
