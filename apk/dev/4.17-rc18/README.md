# MUVIXA 4.17-rc18 — candidate à la version stable (canal Dev)

Dix-huitième candidate à la version stable de la 4.17 : **la rc17, avec l'image figée de VLC enfin détectée en direct**. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4341. Construite depuis le commit [`313a69a`](https://github.com/Julhid/muvixa-app/commit/313a69a) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 714 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc18-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc18/MUVIXA-4.17-rc18-arm64-v8a.apk) | 29,7 Mo | `553572c50d59992d5831e2afcd7f4706d1b2ac39c96a5b8ce0148ec5bf74f559` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc18-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc18/MUVIXA-4.17-rc18-armeabi-v7a.apk) | 28,5 Mo | `03e076ff68c8b8ee62ff35bcb3138bcd63462e6d9a82354753eaccf61d9c7d02` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc18-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc18-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc18-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4341' versionName='4.17-rc18'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes, aucune autorisation d'installer des applis.

## Ce qui change depuis la rc17

| Changement | Trouvé dans | Vérifié par |
|---|---|---|
| **Image figée avec VLC détectée en direct** : plus aucune image affichée pendant 10 s alors que le flux arrive, la chaîne est rouverte et un rapport part tout seul (si les rapports automatiques sont permis). Avant, seul ExoPlayer était surveillé. | rapport R-XRQS8 de la Freebox Pop (image bloquée 35 min sur Gulli, sans réaction) | tests automatiques, à confirmer sur la Pop |
| **Un abonnement refusé par le fournisseur ne sert plus de secours** (« Banned », « Expired »…) : les chaînes n'y sont plus redirigées quand leur source habituelle coupe ou est jugée peu fiable. Il redevient utilisable dès qu'une actualisation réussit. | même rapport (TF1, France 2, M6, TMC… envoyées vers un compte « Banned ») | test automatique dédié |

> Comme depuis la rc10, cette version ne s'installe pas toute seule : le bouton ouvre le fichier dans le navigateur, ou tape **muvixa.app/maj** dans Downloader sur une box sans navigateur.

Version précédente : [4.17-rc17](../4.17-rc17/README.md).
