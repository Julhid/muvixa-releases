# MUVIXA Test 4.22.53 — une fermeture de l'appli évitée au lancement de VLC

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.53 contient toute la [4.22.52](../4.22.52/README.md) (guide lu une seule fois à la fois, coupure passagère du son, Trakt), plus les changements ci-dessous.

Construite depuis le commit [`89b0bea`](https://github.com/Julhid/muvixa-app/commit/89b0bea) (branche `feature/4.22`). Code de version 4599.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.53-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.53/test/MUVIXA-Test-4.22.53-arm64-v8a.apk) | 32,0 Mo | `c5b3e4349aa849632263111a33c51777420fb3ef6d4583d9f0b2f157e9796882` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.53-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.53/test/MUVIXA-Test-4.22.53-armeabi-v7a.apk) | 30,7 Mo | `d5b3abbe30cb4d496a880295c1dafd500a4995e533eaf7c04a1814bd6074f74f` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.53-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.53-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.53-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4599' versionName='4.22.53-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.52

| Changement | Ce qui change |
|---|---|
| **L'appli ne se ferme plus au premier lancement de VLC quand elle a trop de fichiers ouverts** | Sur un téléphone, MUVIXA s'est fermée d'un coup en lançant un film avec VLC, quelques minutes après son ouverture : l'appli avait alors plus de 1 000 fichiers ouverts (connexions, tampons d'image…), et la bibliothèque de VLC s'arrête net si elle est chargée pour la première fois dans cet état. Trois protections : VLC est chargé en avance, dix secondes après l'ouverture de l'appli, sur les appareils qui s'en sont déjà servis ; s'il n'a pas pu l'être et que le risque est là, la lecture passe par ExoPlayer ; et si seul VLC sait lire le contenu (partage réseau), un message demande de quitter puis de rouvrir MUVIXA, au lieu d'une fermeture brutale. |
| **Le journal dit combien de fichiers l'appli garde ouverts, et de quelle sorte** | Ce qui a rempli la table ce jour-là n'est pas encore connu : le rapport ne le montrait pas. Il le montrera désormais (nombre, familles : connexions, tampons d'image, bases…), sans aucun nom de fichier. |
| **Rapports plus lisibles après une fermeture anormale** | Le nom des bibliothèques est gardé dans la pile d'un plantage (il était masqué comme un nom de serveur), et l'arrêt normal d'un processus du navigateur intégré (bandes-annonces) n'est plus noté comme une fermeture de MUVIXA. |

À confirmer sur de vrais appareils : la protection vient d'un rapport reçu et n'a pas été essayée sur un appareil de notre côté. La cause première, le nombre de fichiers ouverts, reste à trouver ; cette version sert aussi à la mesurer.

Ce que cette version ne règle pas encore : une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée ou noire avec le son sur certaines chaînes H.264 ; une source qui n'envoie que le son ; un accueil lent sur Chromecast HD avec un très gros catalogue. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 747 tests (données, lecteur, écrans, captures), tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
