# MUVIXA 4.17-rc15 — candidate à la version stable (canal Dev)

Quinzième candidate à la version stable de la 4.17 : **la rc14, avec un direct plus solide sur les chaînes qui buguent (Gulli)**. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4338. Construite depuis le commit [`abc1111`](https://github.com/Julhid/muvixa-app/commit/abc1111) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 712 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc15-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc15/MUVIXA-4.17-rc15-arm64-v8a.apk) | 29,7 Mo | `8377cca901694f47b3f6592b9d3e7afbacd63744a66351682795c71869dd51ba` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc15-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc15/MUVIXA-4.17-rc15-armeabi-v7a.apk) | 28,5 Mo | `a605a55b59399bbb83e539ab5e907f86f8cee033ead8c72f1aca0fec06553c21` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc15-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc15-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc15-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4338' versionName='4.17-rc15'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes, aucune autorisation d'installer des applis.

## Ce qui change depuis la rc14

| Changement | Trouvé dans | Vérifié par |
|---|---|---|
| **Serveur qui tourne en boucle** : certaines chaînes (Gulli par exemple) renvoyaient pendant des minutes des images déjà vues, l'écran se figeait alors que des données arrivaient toujours. Après 20 secondes sans rien de neuf, MUVIXA reconnecte la chaîne d'elle-même. | rapport R-6VHT9 de la Freebox Pop (118 s d'images déjà vues renvoyées sur Gulli) | tests automatiques, à confirmer sur la Pop |
| **Fournisseur qui refuse à répétition** (« trop de connexions ») : la source est écartée 1, puis 5, puis 15 minutes au lieu d'insister en boucle et d'aggraver le blocage. | même rapport (refus en boucle) | tests automatiques |

> Comme depuis la rc10, cette version ne s'installe pas toute seule : le bouton ouvre le fichier dans le navigateur, ou tape **muvixa.app/maj** dans Downloader sur une box sans navigateur.

Version précédente : [4.17-rc14](../4.17-rc14/README.md).
