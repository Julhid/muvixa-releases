# MUVIXA Test 4.22.41 — l'écran ne reste plus bloqué par les mesures

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.41 contient toute la [4.22.40](../4.22.40/README.md) (son coupé rattrapé en deux temps, fréquence d'écran après un film, et toute la 4.22), plus le changement ci-dessous.

Construite depuis le commit [`271724e`](https://github.com/Julhid/muvixa-app/commit/271724e) (branche `feature/4.22`). Code de version 4587.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.41-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.41/test/MUVIXA-Test-4.22.41-arm64-v8a.apk) | 31,7 Mo | `80c54e28c8a46d1d396ec4ca07c37cdbf9e7f60314ca252122983edce65a56f4` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.41-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.41/test/MUVIXA-Test-4.22.41-armeabi-v7a.apk) | 30,3 Mo | `2d617b3194dfd8742fd9b53a3748573aaf137d38fe71809ae697c6b330f00169` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.41-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.41-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.41-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4587' versionName='4.22.41-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.40

| Changement | Ce qui change |
|---|---|
| **Écran plus réactif au lancement d'une lecture** | Deux autres mesures internes (mémoire et place occupée, une fois par jour ; préparation des statistiques anonymes) pouvaient retenir l'écran quelques instants quand une lecture démarrait ou à la première image, surtout sur les petites box. Elles se font maintenant à part. Rien ne change dans ce qui est mesuré ni envoyé. |

À confirmer sur un vrai appareil : le gain n'est pas mesuré, seulement vérifié par des tests automatiques.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : les 1 000 tests de la suite (données, lecteur, écrans, captures) réussis, dont 6 nouveaux. Aucun essai sur appareil de notre côté.
