# MUVIXA Test 4.22.71 — ton téléphone depuis l'écran Sport, et un accueil qui ne prépare plus la bande-annonce pendant que tu navigues

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Elle contient toute la [4.22.70](../4.22.70/README.md), plus les changements ci-dessous.

Construite depuis le commit [`34863f59`](https://github.com/Julhid/muvixa-app/commit/34863f59) (branche `feature/4.22`). Code de version 4617.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.71-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.71/test/MUVIXA-Test-4.22.71-arm64-v8a.apk) | 32,3 Mo | `b41a231f0553dfd194df0bdd6dfc490b3fd5d56450cb7c4b746757117b993419` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.71-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.71/test/MUVIXA-Test-4.22.71-armeabi-v7a.apk) | 31,0 Mo | `e58559b7316409d0ee57d3fdba21f430b09c7361a5093e5c7f2625eb4cc1fab7` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Ce qui change depuis la 4.22.70

| Changement | Ce qui change |
|---|---|
| **« Utiliser mon téléphone » depuis l'écran Sport** | Sur une TV ou une box, l'écran Sport ouvre maintenant lui-même le QR code qui relie ton téléphone. Jusqu'ici, il fallait passer par Sources ou par Recherche. |
| **Accueil : la bande-annonce attend que tu poses la télécommande** | La bande-annonce en fond se préparait pendant que tu naviguais, et l'écran pouvait rester bloqué 1,6 à 3,5 s sur plusieurs box. Elle attend maintenant que la télécommande soit posée : 8 s la première fois, 3 s ensuite. |
| **Zapping rapide : une source n'est plus écartée pour rien** | Quand un serveur refuse une chaîne pendant un zapping rapide, la source est évitée 10 min au lieu de 24 h. Les vraies coupures restent retenues 24 h. |
| **Une source actualisée garde son rang** | Avant, une source actualisée passait en dernier et toute la base des films était retriée : 127 et 164 s relevées sur une Freebox Pop. Elle garde maintenant sa place. |
| **Journal** | Une seule note datée par source au lieu d'une ligne par chaîne zappée, et les blocages de l'affichage sont notés dès 0,7 s avec leur cause. La fluidité affichée dans un rapport peut donc paraître moins bonne qu'en 4.22.70 sans que l'appli soit plus lente. |

## Ce qui reste à confirmer ou à faire

- **Rien de cette version n'a encore tourné sur un appareil.**
- **Accueil** : le gain à l'ouverture n'est pas mesuré ; la fluidité avec la bande-annonce en fond reste à voir sur une petite box.
- **Rang des sources** : essayé avec des listes M3U ; pour Xtream et les portails, vérifié par lecture du code seulement. Un seul tri complet a lieu au premier lancement après la mise à jour. L'ordre du moment devient fixe, sans écran pour le changer.
- **Tri limité à ce qu'un réglage touche** (4.22.70) : relevé dans le journal d'une Freebox Pop, 13 s après la suppression d'une source, contre 127 et 164 s plus tôt le même jour.
- **Mes chaînes**, **Match du soir**, **avis avant la lecture** (4.22.69), **Sport depuis le téléphone**, **Mon forfait** (4.22.68), **favoris à la première synchronisation** (4.22.66) : toujours pas confirmés sur un appareil.
- Toujours ouverts : dans le direct, le passage à une autre source est trop long quand une source bloque ; sur une box, l'appli s'est figée en gardant ▲ appuyé dans le lecteur ; une image figée avec le son sur certaines chaînes, le plus souvent juste après une coupure du flux ; les fermetures par Android sur une TV à 1 Go.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.71-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.71-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.71-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4617' versionName='4.22.71-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis, bibliothèques 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : la suite complète a tourné sans échec sur ce code, chaque classe de test contrôlée comme exécutée, juste avant le changement du numéro de version (deux lignes) ; 74 tests ont été relancés après, sans échec. Aucun essai sur appareil de notre côté pour cette version.
