# MUVIXA Test 4.22.18 — les profils masqués

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.18 contient toute la [4.22.17](../4.22.17/README.md) (corriger une fiche de la médiathèque, mises à jour proposées dans l'appli, plus de canal Dev, médiathèque du NAS, et toute la 4.22), plus la nouveauté ci-dessous.

Construite depuis le commit [`1307c9e`](https://github.com/Julhid/muvixa-app/commit/1307c9e) (branche `feature/4.22`). Code de version 4564.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.18-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.18/test/MUVIXA-Test-4.22.18-arm64-v8a.apk) | 30,1 Mo | `168e0916f20e6318dc9e9858a9d3a8a3503c5c1eb6dbe23c214a05ae704ef7a2` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.18-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.18/test/MUVIXA-Test-4.22.18-armeabi-v7a.apk) | 28,8 Mo | `2b3c086d9c3bdbce821064bd25af12719958fe3e328afd5c223dca9b295f914d` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.18-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.18-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.18-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4564' versionName='4.22.18-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.17

| Nouveauté | Ce qui change |
|---|---|
| **Profils masqués** | Un profil protégé par un code peut être masqué : Plus › Profils, sur ce profil, « Masquer ce profil ». Il disparaît de « Qui regarde ? » et de la liste des profils, sur tous les appareils synchronisés. Pour y entrer : « Saisir un code » (dans « Qui regarde ? » ou dans Plus › Profils), puis son code. Ce bouton est toujours là, qu'il y ait un profil masqué ou non : rien ne trahit qu'il existe. Retirer le code d'un profil le rend de nouveau visible. |

> Si tu as la 4.22.16 ou la 4.22.17, MUVIXA Test te propose cette version toute seule.

Tests automatiques ciblés (profils masqués, verrouillage des profils, traductions) : tous réussis.
