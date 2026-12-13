# MUVIXA Test 4.18-dev.14 — refus du fournisseur signalés tout de suite

Quatorzième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev passe en 4.17-rc11.

Construite depuis le commit [`ce1a633`](https://github.com/Julhid/muvixa-app/commit/ce1a633) (branche `feature/4.18`). Code de version 4414.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.14-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.14/test/MUVIXA-Test-4.18-dev.14-arm64-v8a.apk) | 29,8 Mo | `8cf8441fb74c86a46b4480fbb3bf5ec98760f7fa9f72f0aa4979a69db0052774` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.14-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.14/test/MUVIXA-Test-4.18-dev.14-armeabi-v7a.apk) | 28,5 Mo | `b5ceffe8071eab0d018d4584b5d24b1c51098d4758c546fa3b863c1add94f22d` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.14-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.14-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.14-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4414' versionName='4.18-dev.14-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.13, plus les corrections de la 4.17-rc11 :

| Nouveauté | Ce qui change |
|---|---|
| **Refus du fournisseur signalés tout de suite** | Sur un refus HTTP 401, 403 ou 407, le lecteur réessayait jusqu'à 6 fois avant d'abandonner (jusqu'à 21 s pour changer de chaîne). MUVIXA passe maintenant aussitôt à une autre version de la chaîne. La ligne Zapping des rapports devrait le montrer. |
| **Export sans sélecteur de fichiers** | Plus de fermeture de l'appli sur une box qui n'en a pas : un message s'affiche. |
| **Favoris d'une catégorie écartée** | Gardés quand tu écartes une catégorie depuis Mon espace. |

Tests automatiques : 757, tous réussis sur la machine de build (le banc du démarrage se lance à part).
