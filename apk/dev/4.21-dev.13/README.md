# MUVIXA Test 4.21-dev.13 — retour au HLS plus prudent

Treizième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`00eb3a8`](https://github.com/Julhid/muvixa-app/commit/00eb3a8) (branche `feature/4.18`). Code de version 4533.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.13-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.13/test/MUVIXA-Test-4.21-dev.13-arm64-v8a.apk) | 29,9 Mo | `a6da0a32ff2443b44f5ae1fd2b6dd5a1d229d8e66d9faeeda1c4358c0cd48244` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.13-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.13/test/MUVIXA-Test-4.21-dev.13-armeabi-v7a.apk) | 28,6 Mo | `c20e88f09e7600f99cba91139a837310f9e7da276146bef5ccba224864ae9cec` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.13-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.13-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.13-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4533' versionName='4.21-dev.13-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.12, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Retour au HLS plus prudent** | Sur les petites box (Freebox Pop…), MUVIXA lit les directs HLS en MPEG-TS avec VLC. Elle ne repasse au HLS que si le serveur refuse vraiment le MPEG-TS, ou après 2 échecs rapprochés (moins de 10 minutes d'écart). Une coupure isolée, même plusieurs heures plus tard, ne fait plus abandonner le MPEG-TS, qui tient mieux sur ces box. La dev.12, sur laquelle elle repose, a tenu une nuit sur une Freebox Pop : plus de 4 h de lecture sans plantage ni image figée. |

Tests automatiques : 834 tests, tous réussis.
