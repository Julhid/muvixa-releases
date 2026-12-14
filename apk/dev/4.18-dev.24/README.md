# MUVIXA Test 4.18-dev.24 — son de VLC corrigé sur les petites box

Vingt-quatrième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev est en 4.17-rc14.

Construite depuis le commit [`ff753dc`](https://github.com/Julhid/muvixa-app/commit/ff753dc) (branche `feature/4.18`). Code de version 4424.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.24-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.24/test/MUVIXA-Test-4.18-dev.24-arm64-v8a.apk) | 29,8 Mo | `ffdf1d5704eee3c55feef9f8c5b358d29bbafd3583f51ac3b2186a892a5de78b` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.24-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.24/test/MUVIXA-Test-4.18-dev.24-armeabi-v7a.apk) | 28,6 Mo | `caf9e4292e5d91cffe37de52fd3008e37904f839b62b357efc20c8f8deac320f` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.24-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.24-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.24-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4424' versionName='4.18-dev.24-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.23, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Son de VLC corrigé** | Quand MUVIXA décode le son elle-même, VLC passait par une sortie son (OpenSL ES) qui, sur la Freebox Pop, laissait perdre plus de la moitié du son et le décalait. VLC garde maintenant sa sortie habituelle ; l'ancienne reste pour les Fire TV et le réglage « Son compatible pour VLC ». |

Tests automatiques : les 780 de la dev.23, et les 75 tests du lecteur relancés après ce changement, tous réussis.
