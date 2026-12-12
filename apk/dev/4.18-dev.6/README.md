# MUVIXA Test 4.18-dev.6 — zapping mesuré étape par étape

Sixième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test 4.18-dev.6 si tu l'as. Rien ne change sur le canal Dev (4.17-rc8), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`574a73d`](https://github.com/Julhid/muvixa-app/commit/574a73d) (branche `feature/4.18`). Code de version 4406.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.6-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.6/test/MUVIXA-Test-4.18-dev.6-arm64-v8a.apk) | 29,7 Mo | `e91281aa8e339ab863ca54563d2c62d5956418a8cd01b06ead220e583f2c1aae` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.6-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.6/test/MUVIXA-Test-4.18-dev.6-armeabi-v7a.apk) | 28,5 Mo | `5185da00d71985df6849314831da8bcb0c9858ddffbb6bc14a009d328b108d07` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.6-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.6-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.6-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4406' versionName='4.18-dev.6-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA).

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.5 (accueil plus tôt après une actualisation, actualisations plus légères), plus :

| Nouveauté | Ce qui change |
|---|---|
| **Zapping mesuré étape par étape** | Le rapport de diagnostic a une nouvelle ligne « Zapping » : temps de chaque changement de chaîne, et pour ExoPlayer où il part (appli, arrêt de la chaîne précédente, création du lecteur, connexion au serveur, première image). C'est ce qui dira quoi accélérer en priorité sur chaque box. |
| **Essai Premium** | Message clair si la connexion internet a déjà servi à plusieurs essais ce mois-ci. |

Pour aider : zappe une vingtaine de fois sur des chaînes habituelles, puis envoie un rapport (Plus › Aide et MUVIXA › Envoyer un rapport). Rien n'est envoyé sans toi.

Tests automatiques : 744, tous réussis sur la machine de build (le banc du démarrage se lance à part).
