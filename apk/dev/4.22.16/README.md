# MUVIXA Test 4.22.16 — les mises à jour reviennent dans l'appli

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.16 contient toute la [4.22.15](../4.22.15/README.md) (plus de canal Dev, médiathèque du NAS, vidéos du NAS enchaînées, recherche des partages, codes plus faciles à taper, zapping sans blocage, partages et favoris dans le menu, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`9ebf55c`](https://github.com/Julhid/muvixa-app/commit/9ebf55c) (branche `feature/4.22`). Code de version 4562.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.16-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.16/test/MUVIXA-Test-4.22.16-arm64-v8a.apk) | 30,1 Mo | `b0b75e233e456cdefdd2dc0c6483496694eeee7ac4f403d7893de0332be153d0` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.16-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.16/test/MUVIXA-Test-4.22.16-armeabi-v7a.apk) | 28,8 Mo | `376c91dea0a6ff4808d22fe045d762de137ed958926c25b2520f669b8d55199e` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.16-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.16-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.16-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4562' versionName='4.22.16-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.15

| Changement | Ce qui change |
|---|---|
| **Mises à jour dans l'appli** | Comme avant, MUVIXA Test te prévient elle-même quand une nouvelle version de test sort : une fenêtre s'affiche à l'ouverture, et Plus › Mises à jour montre la nouveauté. « Télécharger la mise à jour » ouvre le fichier dans ton navigateur ; installe-le par-dessus, tes réglages sont gardés. MUVIXA Test ne propose que ses propres versions, jamais celles de l'appli normale. |

> La 4.22.15 et les précédentes ne savent pas encore se mettre à jour toutes seules : installe cette 4.22.16 une fois depuis cette page, les suivantes te seront proposées dans l'appli.

Tests automatiques ciblés (mises à jour de MUVIXA Test, codes révoqués gardés, mises à jour, traductions) : tous réussis.
