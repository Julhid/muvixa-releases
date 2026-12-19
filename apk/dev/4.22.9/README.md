# MUVIXA Test 4.22.9 — partages et favoris dans le menu

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.9 contient toute la [4.22.8](../4.22.8/README.md) (vidéos FTP à la suite, vieux NAS en SMB1, et toute la 4.22), plus la nouveauté ci-dessous.

Construite depuis le commit [`70cbe59`](https://github.com/Julhid/muvixa-app/commit/70cbe59) (branche `feature/4.22`). Code de version 4555.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.9-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.9/test/MUVIXA-Test-4.22.9-arm64-v8a.apk) | 30,1 Mo | `8297912e9254936e87c80d05abb0b3899fb9365ef35f4861ae0fea9f4cd8e8ac` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.9-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.9/test/MUVIXA-Test-4.22.9-armeabi-v7a.apk) | 28,8 Mo | `eef890ca8e9d923a2160515a5ac1c32db661884df1e47ed8ec1e1f50b3b43af2` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.9-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.9-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.9-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4555' versionName='4.22.9-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.8

| Nouveauté | Ce qui change |
|---|---|
| **Partages et Favoris dans le menu** | Deux cases dans les réglages (« Icône Partages réseau dans le menu », « Icône Favoris dans le menu »), décochées par défaut. Cochées, elles ajoutent une icône au menu de gauche, sur TV et tablette : les vidéos du NAS, de la box ou du PC, ou les favoris, en un clic. Sur téléphone, la barre du bas reste à six onglets ; « Plus » y mène toujours. |

Tests automatiques ciblés (menu, partages réseau, relais FTP, réglages à distance) : tous réussis.
