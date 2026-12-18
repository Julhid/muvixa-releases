# MUVIXA Test 4.22.6 — vidéos des partages FTP à nouveau lues

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.4.

La 4.22.6 contient toute la [4.22.5](../4.22.5/README.md) (guide plus riche, partages réseau, et toute la 4.22), plus la correction ci-dessous.

Construite depuis le commit [`ddc3525`](https://github.com/Julhid/muvixa-app/commit/ddc3525) (branche `feature/4.22`). Code de version 4552.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.6-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.6/test/MUVIXA-Test-4.22.6-arm64-v8a.apk) | 30,0 Mo | `ef8e9ec86e10343893a87b96dd5ff5a3f677f54abccdcef3c7536cce623cf49a` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.6-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.6/test/MUVIXA-Test-4.22.6-armeabi-v7a.apk) | 28,8 Mo | `d6c4f9416d92fb801ff09fd8918e6fca366af19e7b3e3c8d142e10fbc8c76a65` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.6-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.6-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.6-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4552' versionName='4.22.6-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.5

| Correction | Ce qui change |
|---|---|
| **Partages FTP : plus aucune vidéo ne se lançait** (4.22.4 et 4.22.5) | Les dossiers s'affichaient, mais toute vidéo FTP échouait (« connexion impossible »). Le relais qui lit la vidéo sur le NAS écoutait sur une autre adresse que celle appelée par le lecteur. C'est corrigé, et la taille des fichiers est aussi lue sur les vieux serveurs FTP qui ne la donnent pas directement. |

Tests automatiques ciblés (relais FTP, partages réseau) : tous réussis.
