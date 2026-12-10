# MUVIXA 4.17-rc1 — candidate à la version stable (canal Dev)

Première **candidate à la version stable** de la 4.17, après l'audit de la dev.23 (verdict **GO RC1**, aucun bloquant). Elle est publiée **sur le canal Dev uniquement**, pour des essais sur de vrais appareils : **pas sur Google Play** et pas encore stable. La version stable reste la 4.16 (sortie le 11 décembre), non modifiée.
Code de version 4323. Construite depuis le commit [`7f2d797`](https://github.com/Julhid/muvixa-app/commit/7f2d797) (branche `feature/4.17-smart-sources`), le même que celui testé par GitHub Actions ([passage 48607717110](https://github.com/Julhid/muvixa-app/actions/runs/48607717110)). Site inchangé depuis [`8c1d2b9`](https://github.com/Julhid/muvixa-web/commit/8c1d2b9).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc1-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc1/MUVIXA-4.17-rc1-arm64-v8a.apk) | 31,1 Mo | `82e0f552cc105f581e947a74c336f50ec1d8d853c62f22c9d7cca86aeb22522c` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc1-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc1/MUVIXA-4.17-rc1-armeabi-v7a.apk) | 29,8 Mo | `988a00a50ec78e1fde1f679538291c639dc168f7ab36bc7bb25a26564041abe0` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-rc1-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc1/test/MUVIXA-Test-4.17-rc1-arm64-v8a.apk) | `76cef499d68bdb2143642ef7504ab0c9589aeabedbe39c6ef1771e88e50e9ce1` |
| 32 bits | [MUVIXA-Test-4.17-rc1-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc1/test/MUVIXA-Test-4.17-rc1-armeabi-v7a.apk) | `a92b7f960a4b7710e4e3ceaa91a53bf72cfbd3787f4d70f88b74d5aaa56ebfc1` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc1-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc1-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-rc1-arm64-v8a.apk
aapt2 dump badging MUVIXA-4.17-rc1-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4323' versionName='4.17-rc1'
```

Résultat sur les 4 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet et version conformes (`app.muvixa.player.test`, `4.17-rc1-test` pour la version Test).

## Ce qui change depuis la dev.23

| Changement | Pourquoi | Vérifié par |
|---|---|---|
| **Appli figée à l'ouverture d'une chaîne pendant le rangement du catalogue** : le recalcul du catalogue (6 à 30 s avec beaucoup de sources) a son propre verrou et ne bloque plus l'écran (« vu récemment », favoris, catégories masquées…). Commit [`8fff4a4`](https://github.com/Julhid/muvixa-app/commit/8fff4a4). | **Régression vue sur de vrais appareils** en dev.21 à dev.23 (rapports R-5WRTT et R-G24D5 sur moto g84 ; R-EXCSF, R-RWC5W et R-QDUUM sur TCL BeyondTV2) : depuis la dev.21, les modifications de l'écran passent par le verrou de Repo, que le recalcul tenait aussi. | `RebuildLockTest.userActionsNeverWaitForCatalogRebuild` ; `ReplaceSourceTest.noDeadlockUnderConcurrentMutationsSavesAndDecisions` étendu au recalcul du catalogue (17 fils, aucun interblocage). Ordre des verrous : recalcul → fichiers → données ; jamais l'inverse. |
| **NB-01** (audit de la dev.23) : l'instantané du consentement lu par l'appli passe par `snapshot()` ; `snapForTest()` ne sert plus qu'aux tests. | Nommage. | Aucun changement de comportement ; tous les tests. |
| Nom de version `4.17-rc1` ; la carte « Rapport de test 4.17 » reste affichée sur les candidates RC. | Versions d'essai du canal Dev. | — |

Rien d'autre ne change par rapport à la dev.23 : P0-01, P0-03, P1-01, P1-02 et P1-04 sont clos et n'ont pas été modifiés. Tests automatiques : 681 (les 680 de la dev.23 + `RebuildLockTest`), tous réussis (machine de build et GitHub Actions).

## Avant la version stable

Essais sur de vrais appareils (téléphone, box, Fire TV, TV Android) avec beaucoup de sources : ouverture et changement de chaîne pendant le chargement, favoris, catégories, changement d'abonnement, statistiques anonymes. Toute régression reproductible bloque le passage en stable.

**Limites connues** (inchangées) : décision sur les statistiques sans aucune trace durable avant un arrêt brutal (non retrouvée, jamais présentée comme enregistrée) ; écriture du journal d'un remplacement sous le verrou des données ; signal en attente sans date abandonné.

Version précédente : [4.17-dev.23](../4.17-dev.23/README.md).
