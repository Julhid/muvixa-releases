# MUVIXA Test 4.18-dev.7 — objectifs de performance dans les rapports

Septième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test 4.18-dev.7 si tu l'as. Rien ne change sur le canal Dev (4.17-rc8), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`85d3fea`](https://github.com/Julhid/muvixa-app/commit/85d3fea) (branche `feature/4.18`). Code de version 4407.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.7-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.7/test/MUVIXA-Test-4.18-dev.7-arm64-v8a.apk) | 29,7 Mo | `c3a7dc32f0a48330ed66f70f485dc7eef94460b9759781388fbccc34bbf6d2ba` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.7-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.7/test/MUVIXA-Test-4.18-dev.7-armeabi-v7a.apk) | 28,5 Mo | `df9f3e855e3b9c3fc7e5ba873b7fee6b77a3d148d01aacc9d835310be61965dd` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.7-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.7-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.7-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4407' versionName='4.18-dev.7-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA).

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.6 (zapping mesuré étape par étape, accueil plus tôt après une actualisation, actualisations plus légères), plus :

| Nouveauté | Ce qui change |
|---|---|
| **Objectifs de performance** | En tête du rapport de diagnostic, une ligne « Objectifs » dit ce qui est atteint sur ta box : zapping médian en 1 s au plus, 95 % des zappings en 2 s au plus, accueil en 2 s au plus, 5 % d'images en retard au plus. Un objectif n'est jugé qu'avec assez de mesures (5 zappings, 20 pour les 95 %, 3 ouvertures). |

Pour aider : ouvre l'appli trois fois, zappe une vingtaine de fois sur tes chaînes habituelles, puis envoie un rapport (Plus › Aide et MUVIXA › Envoyer un rapport). Rien n'est envoyé sans toi.

Tests automatiques : 745, tous réussis sur la machine de build (le banc du démarrage se lance à part).
