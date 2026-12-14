# MUVIXA 4.17-rc14 — candidate à la version stable (canal Dev)

Quatorzième candidate à la version stable de la 4.17 : **la rc13, avec le son de VLC corrigé sur la Freebox Pop**. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4337. Construite depuis le commit [`e658624`](https://github.com/Julhid/muvixa-app/commit/e658624) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 710 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc14-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc14/MUVIXA-4.17-rc14-arm64-v8a.apk) | 29,7 Mo | `10a15e3be1481581fd902546028940b05898345abce5f9af70d9df86704ca870` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc14-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc14/MUVIXA-4.17-rc14-armeabi-v7a.apk) | 28,5 Mo | `278e201d949adb302632ef32a23fcd9d1d41c0c5aaed778111c411eafacc9912` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc14-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc14-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc14-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4337' versionName='4.17-rc14'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes, aucune autorisation d'installer des applis.

## Ce qui change depuis la rc13

| Changement | Trouvé dans | Vérifié par |
|---|---|---|
| **Son de VLC corrigé sur les box comme la Freebox Pop** : quand MUVIXA décode le son elle-même, VLC passait par une sortie son (OpenSL ES) qui, sur la Pop, laissait perdre plus de la moitié du son et le décalait. VLC garde maintenant sa sortie habituelle ; l'ancienne reste pour les Fire TV et le réglage « Son compatible pour VLC ». | rapport R-6VHT9 de la Freebox Pop (3 958 morceaux de son perdus pour 3 742 joués) | tests automatiques, à confirmer sur la Pop |

> Comme depuis la rc10, cette version ne s'installe pas toute seule : le bouton ouvre le fichier dans le navigateur, ou tape **muvixa.app/maj** dans Downloader sur une box sans navigateur.

Version précédente : [4.17-rc13](../4.17-rc13/README.md).
