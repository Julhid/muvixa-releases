# MUVIXA 4.17-rc16 — candidate à la version stable (canal Dev)

Seizième candidate à la version stable de la 4.17 : **la rc15, avec le direct VLC revenu au réglage stable d'avant le 14 décembre**. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4339. Construite depuis le commit [`76c9f20`](https://github.com/Julhid/muvixa-app/commit/76c9f20) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 712 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc16-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc16/MUVIXA-4.17-rc16-arm64-v8a.apk) | 29,7 Mo | `e03c7ff47f35b6d44e3d2229dc7c047164fda8de642d748188d1edaa6865386e` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc16-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc16/MUVIXA-4.17-rc16-armeabi-v7a.apk) | 28,5 Mo | `33560d66a33b4c5c738f591d44e27fe369a85c90b459f67e91d91c819aeb7348` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc16-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc16-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc16-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4339' versionName='4.17-rc16'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes, aucune autorisation d'installer des applis.

## Ce qui change depuis la rc15

| Changement | Trouvé dans | Vérifié par |
|---|---|---|
| **Direct VLC de nouveau stable** : un réglage ajouté le 14/12 pour recaler le son plus vite (rc13 à rc15) faisait jeter par VLC le son et les images arrivés un peu en retard, au moindre à-coup du réseau. Il est retiré, et la sortie son revient à celle d'avant (OpenSL ES quand MUVIXA décode le son). | rapport R-XRQS8 de la Freebox Pop (TF1 : 2 731 morceaux de son perdus pour 0 joué ; Gulli : 727 images perdues, 60 sauts) | tests automatiques, à confirmer sur la Pop |

Les deux correctifs de la rc15 (serveur qui renvoie en boucle les mêmes images, fournisseur qui refuse à répétition) restent.

> Comme depuis la rc10, cette version ne s'installe pas toute seule : le bouton ouvre le fichier dans le navigateur, ou tape **muvixa.app/maj** dans Downloader sur une box sans navigateur.

Version précédente : [4.17-rc15](../4.17-rc15/README.md).
