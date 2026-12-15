# MUVIXA Test 4.21-dev.5 — nouvelle icône partout, versions lentes à démarrer écartées

Cinquième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`b10748b`](https://github.com/Julhid/muvixa-app/commit/b10748b) (branche `feature/4.18`). Code de version 4525.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.5-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.5/test/MUVIXA-Test-4.21-dev.5-arm64-v8a.apk) | 29,8 Mo | `2c44128863d0267e786e030ce307b2d9f23556af64d39c67863755b4ae4409e4` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.5-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.5/test/MUVIXA-Test-4.21-dev.5-armeabi-v7a.apk) | 28,6 Mo | `dbaeeeecbe7c145378d8cc72e34e75e08b1d99c9578b71ce5b03799e45882968` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.5-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.5-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.5-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4525' versionName='4.21-dev.5-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.4, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Nouvelle icône** | M nacré, trait rose → violet, point cyan, dégradé plus profond (et sa version de Noël). La bannière Android TV la montre sur toutes les TV et box (avant : seulement sur les écrans 4K). |
| **Versions lentes à démarrer** | En plus des démarrages ratés et des gels, MUVIXA retient le temps que met chaque version d'une chaîne à afficher sa première image. Une version qui met régulièrement plus de 6 s recule un peu (moins qu'une version qui échoue). |
| **Correction** | Les mesures de chaque version sont lues sans risque pendant qu'elles sont enregistrées (le classement pouvait, rarement, lire une table en cours d'écriture). |

Tests automatiques : 815 tests, tous réussis.
