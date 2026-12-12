# MUVIXA Test 4.18-dev.10 — moins de gels sur le direct

Dixième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test 4.18-dev.10 si tu l'as. Rien ne change sur le canal Dev (4.17-rc8), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`f8b1d6c`](https://github.com/Julhid/muvixa-app/commit/f8b1d6c) (branche `feature/4.18`). Code de version 4410.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.10-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.10/test/MUVIXA-Test-4.18-dev.10-arm64-v8a.apk) | 29,7 Mo | `4b90ccf5e2a3454cb5aa271d833ccbceedb6c2924f6c1f1885167903e2eb156a` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.10-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.10/test/MUVIXA-Test-4.18-dev.10-armeabi-v7a.apk) | 28,5 Mo | `8a72f8a8b350600a79a30efaed9ad75480685cff2b5e27e2a6badcaeebb7bbcf` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.10-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.10-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.10-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4410' versionName='4.18-dev.10-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA).

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.9 (connexion des chaînes mesurée, lecteur gardé au zapping, objectifs de performance), plus :

| Nouveauté | Ce qui change |
|---|---|
| **Moins de gels sur le direct** | Certains serveurs coupent le flux toutes les quelques secondes et renvoient à chaque fois des mégaoctets déjà reçus (jusqu'à 600 coupures en une heure sur une Freebox Pop) : les images neuves n'arrivent plus assez vite, d'où les gels. Dès que MUVIXA le voit, la chaîne repart en HLS, un format qui ne souffre pas de ces coupures ; si ça marche, toute la source passe en HLS. Si le serveur refuse le HLS, retour au format d'avant, avec 8 s d'avance d'image pour toutes les chaînes de cette source. |

Rien à régler : c'est automatique pour les sources en format « Automatique » (le format imposé à la main est respecté). Le journal du rapport dit quand une source passe en HLS.

Pour aider : regarde une chaîne qui gelait souvent pendant une dizaine de minutes, puis envoie un rapport (Plus › Aide et MUVIXA › Envoyer un rapport).

Tests automatiques : 750, tous réussis sur la machine de build (le banc du démarrage se lance à part).
