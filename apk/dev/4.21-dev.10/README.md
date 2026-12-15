# MUVIXA Test 4.21-dev.10 — fermetures en HLS évitées

Dixième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`b380055`](https://github.com/Julhid/muvixa-app/commit/b380055) (branche `feature/4.18`). Code de version 4530.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.10-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.10/test/MUVIXA-Test-4.21-dev.10-arm64-v8a.apk) | 29,8 Mo | `90d553dc1c1a9f68b92e2069770637a58fb8a197f22527667eb410aa2ede5902` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.10-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.10/test/MUVIXA-Test-4.21-dev.10-armeabi-v7a.apk) | 28,6 Mo | `0db11d6baefd3060bbdb0ffd4a5d06ba8706ed36247db01c3745b573493d5548` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.10-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.10-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.10-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4530' versionName='4.21-dev.10-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.9, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Plus de fermetures sur certains directs en HLS** | Sur certains serveurs, le module HLS du lecteur VLC s'arrêtait net et fermait l'appli (5 fois en 18 h sur une Freebox Pop, par exemple sur 6TER). Avec un compte Xtream, VLC lit maintenant le même direct en MPEG-TS, par le relais local qui gère déjà les coupures du serveur. |
| **Retour au HLS si besoin** | Si le serveur refuse le MPEG-TS, MUVIXA revient tout seul au HLS pour cette source jusqu'au prochain lancement. Le journal note les deux cas. |

Tests automatiques : 826 tests, tous réussis.
