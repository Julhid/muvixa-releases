# MUVIXA 4.17-rc7 — candidate à la version stable (canal Dev)

Septième candidate à la version stable de la 4.17 : **la rc6 + les corrections de ce soir** (serveurs qui coupent, stockage, Hors ligne) et un audit de sécurité de l'appli. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4329. Construite depuis le commit [`11e179d`](https://github.com/Julhid/muvixa-app/commit/11e179d) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 695 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc7-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc7/MUVIXA-4.17-rc7-arm64-v8a.apk) | 29,7 Mo | `baea9d3a23b8a14523ac3c8a2fcc4eb01529c8022ed6aa707777e7c8ccbf449b` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc7-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc7/MUVIXA-4.17-rc7-armeabi-v7a.apk) | 28,4 Mo | `aa638eb8c17f1db3a8a7a8804fb943972900370590da2412c6f2cb8fbe950cce` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-rc7-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc7/test/MUVIXA-Test-4.17-rc7-arm64-v8a.apk) | `047e43b74f667840856050eecc8850463320b554072b149c57b6ae2ce45596b6` |
| 32 bits | [MUVIXA-Test-4.17-rc7-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc7/test/MUVIXA-Test-4.17-rc7-armeabi-v7a.apk) | `4fd3928aac267963bda30c37ab450168524721cc0bcedca09bbad2a181428e43` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc7-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc7-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-rc7-arm64-v8a.apk
aapt2 dump badging MUVIXA-4.17-rc7-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4329' versionName='4.17-rc7'
```

Résultat sur les 4 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet et version conformes.

## Ce qui change depuis la rc6

| Correction | Trouvée dans | Vérifiée par |
|---|---|---|
| **Serveur qui coupe sans arrêt, chaîne après chaîne** : en rc6, chaque nouvelle chaîne de cette source refaisait ses 3 coupures (et ses gels) avant de basculer, et la source était oubliée au bout de 30 min ou au redémarrage. Elle est maintenant évitée 24 h, même après un redémarrage : les chaînes s'ouvrent directement chez une autre de tes sources qui les a. | rapports R-Y57QE et R-5YC2U (Freebox Pop : 600 coupures en 72 min sur M6) | `ReliabilityTest.cuttingSourceIsAvoidedAtOpeningEvenAfterRestart` |
| **Hors ligne à la télécommande** : la corbeille était posée dans la carte et ne s'atteignait pas avec les flèches avant la fin du téléchargement. Pause, Reprendre et Supprimer sont maintenant à côté de chaque ligne ; appui long sur OK pour supprimer, avec confirmation. | forum (cacou13) | — |
| **Stockage** : un « .part » resté à côté d'un téléchargement fini est proposé au ménage ; l'ancien cache d'affiches « image_cache » (jusqu'à 224 Mo sur une Freebox Pop) est effacé au ménage quotidien ; le rapport dit à quoi tiennent les plus gros fichiers vidéo. | forum (cacou13), rapports de la Freebox Pop | `DownloadsTest.aLeftoverPartOfAFinishedDownloadIsAnOrphan` |
| **Contrôle parental** : un contenu adulte verrouillé ne se lit plus quand il est demandé par un lien, une autre appli ou le téléphone. | audit de sécurité | `ParentalGuardTest` |
| **Bandes-annonces** : identifiant de vidéo vérifié, lecteur web limité à YouTube. | audit de sécurité | `TrailerKeyTest` |
| **Rapport sur le Wi-Fi, enregistrements partagés** : adresse plus difficile à deviner, nombre de lectures simultanées limité. | audit de sécurité | — |

Tests automatiques : 695, tous réussis.

Version précédente : [4.17-rc6](../4.17-rc6/README.md).
