# MUVIXA 4.17-rc17 — candidate à la version stable (canal Dev)

Dix-septième candidate à la version stable de la 4.17 : **la rc16, avec les enregistrements sur NAS de nouveau possibles**. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4340. Construite depuis le commit [`4f5c8e6`](https://github.com/Julhid/muvixa-app/commit/4f5c8e6) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 713 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc17-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc17/MUVIXA-4.17-rc17-arm64-v8a.apk) | 29,7 Mo | `3a556af2adb4ce86b92a67ec7145161a27c31e21c1cbf21b852f679d7c1cfc5b` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc17-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc17/MUVIXA-4.17-rc17-armeabi-v7a.apk) | 28,5 Mo | `c4c00d01e7f0b3112347660c163d4762b9d9312e0914e0c5cea749f7990dc329` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc17-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc17-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc17-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4340' versionName='4.17-rc17'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes, aucune autorisation d'installer des applis.

## Ce qui change depuis la rc16

| Changement | Trouvé dans | Vérifié par |
|---|---|---|
| **Enregistrements sur un NAS de nouveau possibles** : depuis la rc13, le contrôle « appareil plein » lisait la place libre d'un partage réseau à 0, et l'enregistrement ne commençait pas. La place libre n'est plus vérifiée que pour la mémoire de l'appareil. | relecture du code (pas de rapport) | test automatique dédié |

Tout le reste est identique à la rc16 (direct VLC stable, serveur qui tourne en boucle, refus à répétition).

> Comme depuis la rc10, cette version ne s'installe pas toute seule : le bouton ouvre le fichier dans le navigateur, ou tape **muvixa.app/maj** dans Downloader sur une box sans navigateur.

Version précédente : [4.17-rc16](../4.17-rc16/README.md).
