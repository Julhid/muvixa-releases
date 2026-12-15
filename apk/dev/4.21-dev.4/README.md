# MUVIXA Test 4.21-dev.4 — la bonne version de chaque chaîne, apprise sur ton appareil

Quatrième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`3c4526f`](https://github.com/Julhid/muvixa-app/commit/3c4526f) (branche `feature/4.18`). Code de version 4524.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.4-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.4/test/MUVIXA-Test-4.21-dev.4-arm64-v8a.apk) | 29,8 Mo | `f80513e4d724579efd27ce04c62a14e40aeeb9f34f6cca24e956576eed8a3240` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.4-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.4/test/MUVIXA-Test-4.21-dev.4-armeabi-v7a.apk) | 28,6 Mo | `8f9c16674c1a26b5d81340364853fa46ef5dafab1d4ca41101bbd6e0a56b5559` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.4-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.4-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.4-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4524' versionName='4.21-dev.4-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.3, plus :

| Nouveauté | Ce qui change |
|---|---|
| **La bonne version de chaque chaîne** | Quand une chaîne existe en plusieurs versions (HD, FHD, 4K…), MUVIXA retient sur ton appareil comment chacune se comporte : démarrages réussis ou ratés, gels. Une version qui ne démarre pas ou qui gèle souvent n'est plus proposée d'office : une autre version de la même chaîne prend sa place. Une version réparée par le fournisseur retrouve sa place en quelques semaines. Un refus du fournisseur (trop de connexions, compte refusé) ne compte pas contre une version. Une version mise en favori reste toujours la première. |
| **Diagnostic : guide gratuit en un toucher** | Dans le diagnostic d'une source sans guide, ou dont peu de chaînes ont des programmes, un bouton ajoute le guide gratuit de ton pays ; il arrive dans les instants qui suivent. |
| **Écran de démarrage** | Aux couleurs de la nouvelle bannière, avec les écrans qui s'allument tour à tour pendant le chargement. |

Tests automatiques : 814 tests réussis (un test d'affichage au premier lancement, capricieux, passe une fois relancé seul).
