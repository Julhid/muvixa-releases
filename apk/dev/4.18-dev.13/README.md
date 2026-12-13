# MUVIXA Test 4.18-dev.13 — moins de gels avec les grosses listes, plus d'installation par l'appli

Treizième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev passe en 4.17-rc10.

Construite depuis le commit [`aaf6927`](https://github.com/Julhid/muvixa-app/commit/aaf6927) (branche `feature/4.18`). Code de version 4413.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.13-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.13/test/MUVIXA-Test-4.18-dev.13-arm64-v8a.apk) | 29,8 Mo | `177b9eda0f187dcf3169004d4280c3a4fa6cdac75b56258781e1639919829c62` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.13-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.13/test/MUVIXA-Test-4.18-dev.13-armeabi-v7a.apk) | 28,5 Mo | `26341f86d2cea217b146482b34cdcf73796eb3ee5657f912a3cd780586e4d479` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.13-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.13-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.13-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4413' versionName='4.18-dev.13-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.12 (fin des allers-retours entre sources, partages réseau SMB et FTP), plus les corrections de la 4.17-rc10 :

| Nouveauté | Ce qui change |
|---|---|
| **Plus d'appli figée avec les très grosses listes** | Les sélections du direct (écran Catégories) et le tri des catégories par pays sont calculés une seule fois et en arrière-plan (une TV avec 264 000 chaînes se figeait puis était fermée par Android). |
| **Refus « trop de connexions »** | Un refus HTTP 407 n'écarte plus ta source que 1 minute au lieu de 10. |
| **Fluidité mesurée au bon rythme** | L'écran passe à 50 Hz pendant la vidéo : les images ne sont plus comptées à tort en retard (la ligne Fluidité des rapports devient fiable). |

Tests automatiques : 755, tous réussis sur la machine de build (le banc du démarrage se lance à part).
