# MUVIXA 4.17-rc12 — candidate à la version stable (canal Dev)

Douzième candidate à la version stable de la 4.17 : **la rc11, avec moins d'images figées sur Fire TV et Freebox Pop, et un démarrage plus rapide avec les très grosses listes**. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4335. Construite depuis le commit [`f3598d8`](https://github.com/Julhid/muvixa-app/commit/f3598d8) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 702 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc12-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc12/MUVIXA-4.17-rc12-arm64-v8a.apk) | 29,7 Mo | `1c30adeffb5d1715be8c91b1863746d042ebeb2122d54272a82a850c970a0dd5` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc12-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc12/MUVIXA-4.17-rc12-armeabi-v7a.apk) | 28,4 Mo | `112afeba776729f566880aa8513195c40b7034b48fb461cce59958820b1d3a6b` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc12-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc12-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc12-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4335' versionName='4.17-rc12'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes, aucune autorisation d'installer des applis.

## Ce qui change depuis la rc11

| Changement | Trouvé dans | Vérifié par |
|---|---|---|
| **Moins d'images figées** : quand le son continue mais que l'image s'arrête, et qu'une autre chaîne a déjà figé sur la même box dans la semaine, MUVIXA réagit en 4 s au lieu de 6 et passe tout de suite sur VLC au lieu de réessayer. À la troisième chaîne en 7 jours (24 h avant), tout le direct s'ouvre avec VLC sur cette box. | 5 rapports Fire TV Stick et Freebox Pop | tests automatiques |
| **Démarrage plus rapide avec les très grosses listes** : la plus longue étape du rangement (regrouper les versions d'une même chaîne) attend que l'accueil soit affiché. | rapport d'une TV TCL avec 264 000 chaînes (près de 3 minutes de rangement) | tests automatiques |

> Comme depuis la rc10, cette version ne s'installe pas toute seule : le bouton ouvre le fichier dans le navigateur, ou tape **muvixa.app/maj** dans Downloader sur une box sans navigateur.

Version précédente : [4.17-rc11](../4.17-rc11/README.md).
