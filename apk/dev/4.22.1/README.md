# MUVIXA Test 4.22.1 — profils à la télécommande, pays masqués respectés

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

La 4.22.1 contient toute la [4.22](../4.22/README.md) (et donc toute la 4.21), plus les corrections ci-dessous.

Construite depuis le commit [`55a4a86`](https://github.com/Julhid/muvixa-app/commit/55a4a86) (branche `feature/4.22`). Code de version 4547.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.1-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.1/test/MUVIXA-Test-4.22.1-arm64-v8a.apk) | 30,0 Mo | `5992d714019eb1a5d73518f4cdf1f2298a4931f99c13e56a1b2823ec010c52d1` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.1-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.1/test/MUVIXA-Test-4.22.1-armeabi-v7a.apk) | 28,8 Mo | `58cfb5d957a84cabe7f45d90192fef111c3ef296f1a33d527b2c5da5d0dc38ca` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.1-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.1-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.1-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4547' versionName='4.22.1-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22

| Correction | Ce qui change |
|---|---|
| **« Qui regarde ? » à la télécommande** (TV) | L'écran des profils s'affiche seul : la télécommande arrive directement sur les profils. Avant, elle restait sur l'accueil caché dessous, et il fallait la souris pour choisir un profil. |
| **Code des profils verrouillés** | Un profil protégé par un code le demande à chaque ouverture, même s'il était déjà le profil en cours. La touche Retour et « Gérer les profils » ne permettent plus de passer à côté. |
| **Pays masqués et nouvelle source** | Les pays que tu as masqués le sont aussi dans une source que tu viens d'ajouter, tout de suite. Avant, ils revenaient dans les filtres jusqu'à la première actualisation de la source. |
| **Source masquée sur l'appareil** | « Masquer ici » retire aussi les films et les séries de la source, plus seulement ses chaînes. |
| **Films visibles après la mise à jour** | Le calcul des films et séries visibles gardé par l'ancienne version est refait au premier démarrage. |

Tests automatiques : 859 tests, tous réussis.
