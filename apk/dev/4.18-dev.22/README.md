# MUVIXA Test 4.18-dev.22 — son recalé après un changement de chaîne

Vingt-deuxième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev reste en 4.17-rc12.

Construite depuis le commit [`233fc01`](https://github.com/Julhid/muvixa-app/commit/233fc01) (branche `feature/4.18`). Code de version 4422.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.22-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.22/test/MUVIXA-Test-4.18-dev.22-arm64-v8a.apk) | 29,8 Mo | `a8d3c3c522b6d050993a5cc392e47f91ff731c23e5925254d8b44fab28707f30` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.22-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.22/test/MUVIXA-Test-4.18-dev.22-armeabi-v7a.apk) | 28,6 Mo | `c40650ca5f099a82fa955f3c73edc7e40515f51a1a8448514413611ef0e5861a` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.22-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.22-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.22-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4422' versionName='4.18-dev.22-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.21, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Son recalé après un changement de chaîne** | Avec le moteur VLC, sur le direct, le son pouvait rester décalé de plusieurs secondes après un zapping, sur n'importe quelle chaîne (Freebox Pop). À l'ouverture d'une chaîne, les serveurs envoient d'un coup plusieurs secondes d'avance, et VLC tolérait jusqu'à 5 s d'écart avant de se recaler. Il se recale maintenant tout de suite. Si un décalage reste, le menu Audio permet toujours de le corriger à la main. |

Tests automatiques : 777, tous réussis sur la machine de build (le banc du démarrage se lance à part).
