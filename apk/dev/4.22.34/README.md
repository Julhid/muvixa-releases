# MUVIXA Test 4.22.34 — rapports plus complets, assistant de diagnostic

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.34 contient toute la [4.22.33](../4.22.33/README.md) (enregistrements sur les vieux NAS, retour du lecteur plus fiable, « Tout retirer » dans Continuer, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`e303985`](https://github.com/Julhid/muvixa-app/commit/e303985) (branche `feature/4.22`). Code de version 4580.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.34-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.34/test/MUVIXA-Test-4.22.34-arm64-v8a.apk) | 30,2 Mo | `f1f8aa3923f8560c462bf84b64cf80c05f0ea591daf7954883f57758a1110845` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.34-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.34/test/MUVIXA-Test-4.22.34-armeabi-v7a.apk) | 28,9 Mo | `d41ba2c520b0b4cd2f73d883ee03c0c02711a73633b54d86f36239d50a968621` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.34-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.34-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.34-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4580' versionName='4.22.34-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.33

| Changement | Ce qui change |
|---|---|
| **Assistant de diagnostic** | Après « Envoyer un rapport », MUVIXA affiche ce qu'il a déjà repéré sur l'appareil (liste jamais à jour, horloge décalée, saccades répétées, option développeur gênante…) avec la piste à essayer. Calculé sur l'appareil, rien n'est envoyé en plus. |
| **Rapports plus complets** | Zapping : 90e centile et les 3 zappings les plus lents avec l'étape en cause (serveur, décodage, appli). Charge du processeur depuis l'ouverture. Tâches de fond en marche. Aucun identifiant ni adresse de serveur. |

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : les 956 tests de la suite (données, lecteur, écrans, captures) réussis, dont 3 nouveaux.
