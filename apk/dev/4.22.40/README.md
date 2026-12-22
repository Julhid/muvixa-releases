# MUVIXA Test 4.22.40 — son coupé mieux rattrapé, accueil fluide après un film

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.40 contient toute la [4.22.39](../4.22.39/README.md) (son coupé en direct, contraste renforcé, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`a70c934`](https://github.com/Julhid/muvixa-app/commit/a70c934) (branche `feature/4.22`). Code de version 4586.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.40-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.40/test/MUVIXA-Test-4.22.40-arm64-v8a.apk) | 31,7 Mo | `460a87a638e4d36ee0fa12003ceca77298c4aa7ed7a04b348319a66ef5c215e2` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.40-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.40/test/MUVIXA-Test-4.22.40-armeabi-v7a.apk) | 30,3 Mo | `c3019bc89a40c9f1f8323dafc1034fbce78a4100a07b00ea92816d2d929e1b62` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.40-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.40-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.40-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4586' versionName='4.22.40-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.39

| Changement | Ce qui change |
|---|---|
| **Son coupé en direct (lecture par VLC)** | En deux temps maintenant. Après 12 secondes sans son alors que le flux arrive, MUVIXA re-sélectionne la piste de son, sans rouvrir la chaîne. Si le son ne revient pas dans les 12 secondes suivantes, la chaîne est rouverte, une seule fois par chaîne et par dix minutes. Un silence du programme ne déclenche rien. La surveillance restait aussi aveugle après une demi-heure de lecture environ : corrigé. |
| **Rapports** | Le rapport note l'état du son, de l'image et du relais à chaque étape, et dix secondes après chaque reprise du flux : c'est ce qui manquait pour trouver pourquoi le son s'arrête. |
| **Appli plus réactive au lancement d'une lecture** | Le relevé de mémoire, qui peut prendre plusieurs secondes sur une petite TV, ne retient plus l'écran quand une lecture démarre ou qu'on zappe. |
| **Fréquence d'écran** | Après un film (ou une chaîne de cinéma à 24 images par seconde), l'accueil ne reste plus à 24 Hz : il revient à la fréquence du direct ou à celle de la TV. La mosaïque garde la fréquence de l'accueil, sans écran noir à l'entrée ni à la sortie. En contrepartie, enchaîner des films en repassant par l'accueil change la fréquence à chaque fois. |
| **Contraste renforcé** | Réglable aussi depuis Mon compte sur muvixa.app, appareil par appareil. |

Ce qui reste à confirmer sur un vrai appareil : tout. Ces changements sont vérifiés par des tests automatiques seulement, et la cause de l'arrêt du son n'est pas encore connue.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : les 994 tests de la suite (données, lecteur, écrans, captures) réussis, dont 15 nouveaux. Aucun essai sur appareil de notre côté.
