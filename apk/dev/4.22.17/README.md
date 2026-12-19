# MUVIXA Test 4.22.17 — corriger une fiche de la médiathèque

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.17 contient toute la [4.22.16](../4.22.16/README.md) (mises à jour proposées dans l'appli, plus de canal Dev, médiathèque du NAS, vidéos du NAS enchaînées, et toute la 4.22), plus la nouveauté ci-dessous.

Construite depuis le commit [`0362c9c`](https://github.com/Julhid/muvixa-app/commit/0362c9c) (branche `feature/4.22`). Code de version 4563.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.17-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.17/test/MUVIXA-Test-4.22.17-arm64-v8a.apk) | 30,1 Mo | `35137f352a6c3795711a9e70b06f5680a7b719b9b68f47a3b15ee3cdfe7c883c` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.17-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.17/test/MUVIXA-Test-4.22.17-armeabi-v7a.apk) | 28,8 Mo | `2e660028bfeb2405a3163e6604c2f2b80c23182fdf05b491397c04a3fde2daa1` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.17-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.17-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.17-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4563' versionName='4.22.17-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.16

| Nouveauté | Ce qui change |
|---|---|
| **Corriger la fiche** | Quand le nom d'un fichier trompe la reconnaissance (mauvaise affiche, mauvais film), un **appui long sur l'affiche** ouvre « Corriger la fiche » ; sur la page d'une série, c'est un bouton. MUVIXA cherche le titre (modifiable, avec l'année si tu veux) et montre les résultats avec leur affiche : tu touches le bon. Tu peux aussi choisir « Pas de fiche pour cette vidéo » (elle garde le nom du fichier) ou revenir à la reconnaissance automatique. Ton choix est gardé sur l'appareil, même après « Actualiser ». |

> Si tu as déjà la 4.22.16, MUVIXA Test te propose cette version toute seule (Plus › Mises à jour, ou à l'ouverture).

Tests automatiques ciblés (lecture des résultats de recherche, correction gardée et jamais recherchée de nouveau, anciennes médiathèques, reconnaissance, traductions) : tous réussis.
