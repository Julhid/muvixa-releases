# MUVIXA 4.17-rc4 — candidate à la version stable (canal Dev)

Quatrième candidate à la version stable de la 4.17 : **la rc3 + deux corrections d'appli figée trouvées dans les rapports**. Elle est publiée sur le canal Dev uniquement : **pas sur Google Play**, pas encore stable. La version stable est la 4.16.
Code de version 4326. Construite depuis le commit [`0754989`](https://github.com/Julhid/muvixa-app/commit/0754989) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 687 tests automatiques ont tous réussi sur la machine de build. Le second passage, sur GitHub Actions, n'a pas pu être lancé (quota de minutes GitHub du compte atteint).

> **Version Dev restée bloquée** (par exemple sur Fire TV en 4.17-dev.19) : installe cette version **une fois à la main** ; ensuite, les mises à jour Dev repassent toutes seules.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc4-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc4/MUVIXA-4.17-rc4-arm64-v8a.apk) | 30 Mo | `414adb358db5eda0ed7b5a4cec6850b17cb6040813724648d145cfc98799d3c7` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc4-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc4/MUVIXA-4.17-rc4-armeabi-v7a.apk) | 29 Mo | `af3141744dab9f3b791d9ab3979139d2f93bba3bf707be638d93a143d06ffa96` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-rc4-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc4/test/MUVIXA-Test-4.17-rc4-arm64-v8a.apk) | `996b02c8d883cccdb3d60ba94fcc9d154439e0671b97698683e5076825d4334d` |
| 32 bits | [MUVIXA-Test-4.17-rc4-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc4/test/MUVIXA-Test-4.17-rc4-armeabi-v7a.apk) | `6e6996553a9496ea0d8c5c27cacb09ce2a304f0843cd93f96e62bc7a29e1e057` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc4-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc4-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-rc4-arm64-v8a.apk
aapt2 dump badging MUVIXA-4.17-rc4-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4326' versionName='4.17-rc4'
```

Résultat sur les 4 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet et version conformes.

## Ce qui change depuis la rc3

| Correction | Trouvée dans | Vérifiée par |
|---|---|---|
| **Gros portail Stalker** : la liste complète des chaînes (plusieurs dizaines de Mo) était gardée en entier en mémoire avant d'être convertie. Sur un Chromecast avec 37 000 chaînes, la mémoire était pleine à chaque actualisation au démarrage et l'appli se figeait. Chaque chaîne est maintenant convertie dès sa lecture, en une seule requête ; lecture page par page en secours. | rapport R-G3RMR (Chromecast, 4.17-rc3) | `StalkerTest.bigChannelListIsReadAsAStream` (5 000 chaînes, réponse piégée) |
| **Fermeture du lecteur VLC** : sur un serveur qui ne répond plus, l'arrêt de VLC bloquait l'écran plusieurs secondes. Il se fait maintenant en arrière-plan, et la connexion au fournisseur est libérée tout de suite. | rapport R-ATRMT (TV Qilive) | `BackgroundReleaseTest` |

Tests automatiques : 687, tous réussis.

Version précédente : [4.17-rc3](../4.17-rc3/README.md).
