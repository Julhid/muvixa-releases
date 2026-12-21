# MUVIXA Test 4.22.32 — changement de source plus rapide quand le serveur refuse

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.32 contient toute la [4.22.31](../4.22.31/README.md) (plus d'écran noir à chaque chaîne, enregistrement à la main, tri des sources, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`243f661`](https://github.com/Julhid/muvixa-app/commit/243f661) (branche `feature/4.22`). Code de version 4578.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.32-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.32/test/MUVIXA-Test-4.22.32-arm64-v8a.apk) | 30,2 Mo | `8a2b22cceaef0ab2e640d8df7eb5a59aec292b4aa15140a61c4350dcc9b0d9c9` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.32-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.32/test/MUVIXA-Test-4.22.32-armeabi-v7a.apk) | 28,9 Mo | `9a49234595c9b2061013a4f955d563120a19e692ce6de238c5a52ada531f225c` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.32-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.32-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.32-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4578' versionName='4.22.32-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.31

| Changement | Ce qui change |
|---|---|
| **Serveur qui refuse en plein direct** | Quand le serveur ne renvoie plus qu'une page d'erreur (abonnement saturé, jeton expiré) au lieu de la vidéo, MUVIXA le voit dès la deuxième fois et essaie aussitôt autrement (HLS, puis la même chaîne chez une autre source). Avant : jusqu'à 6 essais et une dizaine de secondes d'image figée. Dans le test, l'autre essai part 0,45 s après la première page. |
| **Rapport de diagnostic plus juste** | La fermeture qui suit « Quitter » n'est plus notée comme un arrêt par le système, et Android qui libère la mémoire d'une MUVIXA en arrière-plan n'est plus signalé comme une fermeture anormale. |

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : les 948 tests de la suite (données, lecteur, écrans, captures) réussis, dont 6 nouveaux pour ces changements.
