# MUVIXA Test 4.22.37 — un plantage et un blocage corrigés, enregistrements mieux suivis

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.37 contient toute la [4.22.36](../4.22.36/README.md) (refus du fournisseur traités plus vite, zapping plus léger en mémoire, assistant de diagnostic, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`0f5e6f3`](https://github.com/Julhid/muvixa-app/commit/0f5e6f3) (branche `feature/4.22`). Code de version 4583.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.37-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.37/test/MUVIXA-Test-4.22.37-arm64-v8a.apk) | 30,2 Mo | `ce9439280f3a67540af474efd61422733cf7b24c4c0c0633ef2ce1a81abc7397` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.37-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.37/test/MUVIXA-Test-4.22.37-armeabi-v7a.apk) | 28,9 Mo | `daf294e74845d86e0f5943edebb7a0c1c23c03cd595caeb2eb58fc742e65e455` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.37-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.37-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.37-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4583' versionName='4.22.37-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.36

| Changement | Ce qui change |
|---|---|
| **Plantage au test d'une source** | Tester une source dont les chaînes sont en rtsp:// ou udp:// faisait planter l'appli. Ces chaînes ne sont plus testées par HTTP ; le test le dit et le lecteur s'en charge. |
| **Appli figée à l'ouverture d'un épisode** | La série de l'épisode était cherchée dans la base pendant l'ouverture du lecteur, sur le fil de l'écran. La recherche se fait maintenant à part. |
| **Enregistrements** | L'écran affiche l'espace libre du NAS quand les enregistrements y vont (ou dit qu'il n'est pas connu). Une chaîne qui n'est pas en HTTP est refusée tout de suite avec une explication. Le rapport note le début, la fin, la taille et le nombre de coupures de chaque enregistrement. |
| **Après un plantage** | Le rapport et son QR code se préparent hors de l'écran : l'accueil ne se bloque plus au lancement suivant. |
| **Rapports** | Un historique ramené par un autre appareil du compte est noté ; les zappings lents disent quand le temps a été perdu avant le moteur (autre essai, lien, attente). |

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : les 970 tests de la suite (données, lecteur, écrans, captures) réussis, dont 7 nouveaux.
