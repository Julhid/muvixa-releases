# MUVIXA Test 4.22.36 — refus du fournisseur traités plus vite

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.36 contient toute la [4.22.35](../4.22.35/README.md) (zapping plus léger en mémoire, assistant de diagnostic, rapports plus complets, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`771c6b9`](https://github.com/Julhid/muvixa-app/commit/771c6b9) (branche `feature/4.22`). Code de version 4582.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.36-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.36/test/MUVIXA-Test-4.22.36-arm64-v8a.apk) | 30,2 Mo | `a2dea3cff2b4fc0c9ce229d594fccc87f9afdeecc2e1500a7384206926bebae6` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.36-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.36/test/MUVIXA-Test-4.22.36-armeabi-v7a.apk) | 28,9 Mo | `f1bb6a7c7d7ee299e8997e0fbbfc28e9d65887a909e54abdc562bffb702b8bb6` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.36-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.36-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.36-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4582' versionName='4.22.36-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.35

| Changement | Ce qui change |
|---|---|
| **Refus du fournisseur** | Quand le serveur refuse une chaîne avec un code qui lui est propre (HTTP 410, ou 450 à 499 comme le 459 de certains portails), MUVIXA n'essaie plus le moteur VLC, qui recevait le même refus : il passe tout de suite à la version suivante. Avec un portail à liens à usage unique, chaque essai inutile redemandait un lien et coûtait 5 à 6 secondes par version. |
| **Message plus clair** | Ces refus s'affichent avec leur code (« Le fournisseur refuse ce flux (HTTP 459) ») au lieu d'un « Lecture impossible » sans explication. |

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : les 963 tests de la suite (données, lecteur, écrans, captures) réussis, dont 3 nouveaux.
