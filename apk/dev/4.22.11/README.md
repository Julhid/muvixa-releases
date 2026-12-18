# MUVIXA Test 4.22.11 — retour au dossier après une vidéo

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.5.

La 4.22.11 contient toute la [4.22.10](../4.22.10/README.md) (zapping sans blocage, partages et favoris dans le menu, vidéos FTP à la suite, vieux NAS en SMB1, et toute la 4.22), plus la nouveauté ci-dessous.

Construite depuis le commit [`ced1e34`](https://github.com/Julhid/muvixa-app/commit/ced1e34) (branche `feature/4.22`). Code de version 4557.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.11-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.11/test/MUVIXA-Test-4.22.11-arm64-v8a.apk) | 30,1 Mo | `9cbcd8845f2a2bf331fcf4cd540c4396a491aeceb50635101bd4329a0ea2e37f` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.11-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.11/test/MUVIXA-Test-4.22.11-armeabi-v7a.apk) | 28,8 Mo | `f98e52d8346e3cbfda2205ffb8b361f576b7c784fab17c949903375638e045bf` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.11-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.11-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.11-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4557' versionName='4.22.11-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.10

| Nouveauté | Ce qui change |
|---|---|
| **Retour au dossier après une vidéo** | En quittant une vidéo d'un partage réseau (ou d'une fiche), MUVIXA pouvait revenir à l'accueil au lieu du dossier où l'on était. Android recrée parfois l'écran principal pendant la lecture (télécommande qui se reconnecte, changement d'affichage) et la navigation repartait de zéro. Elle est maintenant gardée dans ce cas, et l'écran principal encaisse lui-même ces changements. Un vrai nouveau lancement de l'appli repart toujours de l'accueil. |
| **Icônes du menu plus faciles à trouver** | Les cases « Icône Partages réseau dans le menu » et « Icône Favoris dans le menu » étaient rangées dans Lecture : elles sont maintenant dans **Apparence › Menu de gauche (TV et tablette)**. |

À vérifier sur un vrai Chromecast : si l'accueil revient encore, un rapport juste après dira ce qui se passe (le journal note maintenant quand Android recrée l'écran).

Tests automatiques ciblés (menu, profils, touche Retour, bandeau de panne) : tous réussis.
