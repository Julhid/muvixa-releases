# MUVIXA 4.17-rc5 — candidate à la version stable (canal Dev)

Cinquième candidate à la version stable de la 4.17 : **la rc4 + un démarrage bien plus rapide avec beaucoup de films et séries**. Elle est publiée sur le canal Dev uniquement : **pas sur Google Play**, pas encore stable. La version stable est la 4.16.
Code de version 4327. Construite depuis le commit [`d7fbda5`](https://github.com/Julhid/muvixa-app/commit/d7fbda5) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 688 tests automatiques ont tous réussi, sur la machine de build et sur GitHub Actions.

> **Version Dev restée bloquée** (par exemple sur Fire TV en 4.17-dev.19) : installe cette version **une fois à la main** ; ensuite, les mises à jour Dev repassent toutes seules.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc5-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc5/MUVIXA-4.17-rc5-arm64-v8a.apk) | 29,7 Mo | `69926df194a9402c0b8f68de246dc9fa64b0f075deb25109942fbe8570ecfd95` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc5-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc5/MUVIXA-4.17-rc5-armeabi-v7a.apk) | 28,4 Mo | `035348bb99a8feddece9eae318eac09f31d55f39a2737a58d358a50ece99f3ee` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-rc5-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc5/test/MUVIXA-Test-4.17-rc5-arm64-v8a.apk) | `cf3bd39d11f93be719077b51ced345c09e34ed199efac4d6da6a132b1ece8386` |
| 32 bits | [MUVIXA-Test-4.17-rc5-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc5/test/MUVIXA-Test-4.17-rc5-armeabi-v7a.apk) | `5962cff7310b70680a9bbff2ebe7163426eebbc41d82c041cb35cdcdb360e967` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc5-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc5-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-rc5-arm64-v8a.apk
aapt2 dump badging MUVIXA-4.17-rc5-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4327' versionName='4.17-rc5'
```

Résultat sur les 4 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet et version conformes.

## Ce qui change depuis la rc4

| Correction | Trouvée dans | Vérifiée par |
|---|---|---|
| **Démarrage avec beaucoup de films et séries** : à chaque lancement, l'appli recalculait quels films et séries afficher (filtres de langue, catégories masquées, un seul exemplaire par titre). Sur un téléphone Honor avec 8 sources et environ 486 000 titres, ce rangement prenait de 36 à 76 s. Le résultat est maintenant enregistré avec les réglages qui l'ont produit : au redémarrage, rien n'est recalculé si rien n'a changé (300 000 titres : 0,1 s sur la machine de test). Quand il faut le refaire (actualisation, réglage changé), le meilleur exemplaire de chaque titre est choisi en une seule lecture. | rapport R-KMSS7 (Honor, 4.17-rc4) | `VodDbVisibilityTest` (même choix qu'avant, pas de recalcul au redémarrage, recalcul après un import ou une source supprimée) |

Le premier lancement après la mise à jour fait encore le calcul une fois ; les suivants en profitent.

Tests automatiques : 688, tous réussis.

Version précédente : [4.17-rc4](../4.17-rc4/README.md).
