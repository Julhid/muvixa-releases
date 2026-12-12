# MUVIXA 4.17-rc9 — candidate à la version stable (canal Dev)

Neuvième candidate à la version stable de la 4.17 : **la rc8 + deux corrections contre les gels du direct**, trouvées dans les rapports de la Freebox Pop. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4332. Construite depuis le commit [`66dd96e`](https://github.com/Julhid/muvixa-app/commit/66dd96e) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 697 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc9-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc9/MUVIXA-4.17-rc9-arm64-v8a.apk) | 29,7 Mo | `73cf977399b006965859b9f33710f4102f4ea36185efcd49105619d7dabe0647` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc9-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc9/MUVIXA-4.17-rc9-armeabi-v7a.apk) | 28,4 Mo | `d9b85144b4e03f3602938cdc07921852dc1783235e81d3dda061a2ea6d13a1f1` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc9-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc9-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc9-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4332' versionName='4.17-rc9'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes.

## Ce qui change depuis la rc8

| Correction | Trouvée dans | Vérifiée par |
|---|---|---|
| **Plus d'allers-retours entre deux sources** : quand le serveur d'une source coupait, MUVIXA passait sur une autre source ; si celle-ci ne lisait pas la chaîne, le retour au lecteur ExoPlayer renvoyait… vers la source qui coupait, et ainsi de suite toutes les 5 à 9 s, avec un gel à chaque fois. Maintenant : une seule bascule toutes les 10 min pour une chaîne, retour à la version qui joue si l'autre ne lit pas, et jamais de redirection vers une source qui coupe. | rapports Freebox Pop (CNEWS) | revue du code, test automatique |
| **HLS quand le serveur coupe sans arrêt** : certains serveurs ferment le flux toutes les 1 à 25 s et renvoient à chaque fois des Mo déjà reçus (jusqu'à 600 coupures en une heure) ; les images neuves n'arrivent plus assez vite. La chaîne repart alors en HLS, qui ne souffre pas de ces coupures ; si ça marche, toute la source passe en HLS (choix automatique, il revient en arrière si le HLS déçoit). Si le serveur refuse le HLS : 8 s d'avance d'image pour toutes les chaînes de cette source. | rapports Freebox Pop (M6, W9, RMC Story) et Galaxy Fold | test automatique |

Tests automatiques : 697, tous réussis.

Version précédente : [4.17-rc8](../4.17-rc8/README.md).
