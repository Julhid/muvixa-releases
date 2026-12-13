# MUVIXA Test 4.18-dev.19 — moins de gels en série sur le direct

Dix-neuvième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev reste en 4.17-rc12.

Construite depuis le commit [`36ac2cf`](https://github.com/Julhid/muvixa-app/commit/36ac2cf) (branche `feature/4.18`). Code de version 4419.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.19-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.19/test/MUVIXA-Test-4.18-dev.19-arm64-v8a.apk) | 29,8 Mo | `8d906a94e78f82d23a00ae5019eb83665300c8ed1f6a53d6f322b2000ddd3c91` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.19-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.19/test/MUVIXA-Test-4.18-dev.19-armeabi-v7a.apk) | 28,5 Mo | `6b83a7a3ac3134228385460308b66d3d7fefd991e498d73a852a6b7953238866` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.19-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.19-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.19-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4419' versionName='4.18-dev.19-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.18, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Moins de gels en série** | Après un gel, la chaîne repartait avec à peine 2 s d'image d'avance, et regelait souvent aussitôt. Maintenant, dès le premier vrai gel (2 s ou plus), la reprise suivante attend 5 s d'image ; si les gels continuent (2 en 2 minutes), 10 puis 15 s, tout de suite, sans couper ni rouvrir la chaîne. La reprise prend un peu plus longtemps, mais la lecture tient ensuite. Le démarrage d'une chaîne reste rapide, et la chaîne suivante repart du réglage normal. |

Tests automatiques : 770, tous réussis sur la machine de build (le banc du démarrage se lance à part).
