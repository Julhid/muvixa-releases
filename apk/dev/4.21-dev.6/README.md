# MUVIXA Test 4.21-dev.6 — à qualité égale, la version la plus rapide

Sixième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`736dbea`](https://github.com/Julhid/muvixa-app/commit/736dbea) (branche `feature/4.18`). Code de version 4526.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.6-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.6/test/MUVIXA-Test-4.21-dev.6-arm64-v8a.apk) | 29,8 Mo | `ae072f005497e21606a39f0a67073f992267506546cff16afbab37e1af7ebe80` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.6-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.6/test/MUVIXA-Test-4.21-dev.6-armeabi-v7a.apk) | 28,6 Mo | `f04c0d66d5dcd14c223a89fb8ffe2da9ab64cfbc4b9810bca5718882d4c3e81a` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.6-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.6-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.6-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4526' versionName='4.21-dev.6-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.5, plus :

| Nouveauté | Ce qui change |
|---|---|
| **À qualité égale, la version la plus rapide** | Quand une chaîne a plusieurs versions de même qualité, celle qui affiche sa première image le plus vite (mesuré sur ton appareil) passe devant. Une version un peu plus lente de la qualité que tu préfères reste devant une qualité inférieure : seules les versions vraiment lentes (plus de 6 s) ou qui échouent reculent. |

Tests automatiques : 816 tests, tous réussis.
