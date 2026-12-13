# MUVIXA 4.17-rc10 — candidate à la version stable (canal Dev)

Dixième candidate à la version stable de la 4.17 : **la rc9, sans installation de mise à jour par l'appli (pour ne plus être bloquée par Google Play Protect), et moins de gels avec les très grosses listes**. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4333. Construite depuis le commit [`04aa120`](https://github.com/Julhid/muvixa-app/commit/04aa120) (branche `feature/4.17-smart-sources`).

> **Vérification :** 698 tests automatiques. Un seul a échoué pendant la série complète (favoris lors d'un changement de catégories depuis Mon espace, sans lien avec cette version) ; relancé seul, il réussit.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc10-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc10/MUVIXA-4.17-rc10-arm64-v8a.apk) | 29,7 Mo | `f9abf54d5b6813c5fb9f32774edae06fc7ba94d337201529240fcfa21e0d33c2` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc10-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc10/MUVIXA-4.17-rc10-armeabi-v7a.apk) | 28,4 Mo | `7a6f44969e4b5ca471b423d09888f875c43e21aa62e933798d4223b249237336` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc10-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc10-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc10-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4333' versionName='4.17-rc10'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes, aucune autorisation d'installer des applis.

## Ce qui change depuis la rc9

| Changement | Pourquoi | Vérifié par |
|---|---|---|
| **Les mises à jour ne s'installent plus depuis l'appli.** MUVIXA prévient toujours qu'une version est sortie ; le bouton « Télécharger la mise à jour » ouvre le fichier dans le navigateur, qui propose ensuite de l'installer. Sur une box sans navigateur, MUVIXA affiche l'adresse **muvixa.app/maj**, à taper dans l'appli Downloader. Les fichiers déjà téléchargés par les versions précédentes sont supprimés. | Google Play Protect a bloqué MUVIXA Test parce qu'elle avait le droit d'installer des applis (pour ses propres mises à jour). MUVIXA n'a plus ce droit. | test automatique, autorisations des APK vérifiées |
| **Plus d'appli figée avec les très grosses listes** : les sélections du direct (écran Catégories) et le tri des catégories par pays sont calculés une seule fois et en arrière-plan. | rapport d'une TV TCL avec 20 sources et 264 000 chaînes (appli figée puis fermée par Android) | revue du code, tests automatiques |
| **Un refus « trop de connexions » (HTTP 407) n'écarte plus la source que 1 minute** au lieu de 10 : les chaînes suivantes repassent par ta source habituelle. | rapport Galaxy Fold | revue du code |
| Journal : une ligne par version annoncée, plus une toutes les 20 minutes. | rapport Fire TV | revue du code |

> **Ta prochaine mise à jour** (après celle-ci) se fera donc par le navigateur ou par Downloader. Celle-ci, la rc10, arrive encore par l'ancienne méthode si tu es en rc9.

Version précédente : [4.17-rc9](../4.17-rc9/README.md).
