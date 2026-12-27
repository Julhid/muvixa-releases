# MUVIXA Test 4.22.55 — le son envoyé tel quel à l'ampli, rendu à ceux qui l'avaient perdu

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.55 contient toute la [4.22.54](../4.22.54/README.md) (fichiers ouverts plafonnés, section « Ressources » des rapports), plus le changement ci-dessous.

Construite depuis le commit [`3105756`](https://github.com/Julhid/muvixa-app/commit/3105756) (branche `feature/4.22`). Code de version 4601.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.55-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.55/test/MUVIXA-Test-4.22.55-arm64-v8a.apk) | 32,0 Mo | `b8c5719a0762593b9fa9e2ea6b63494aa213098a364e5a62878832457fe05eff` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.55-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.55/test/MUVIXA-Test-4.22.55-armeabi-v7a.apk) | 30,7 Mo | `81e909d55c8818405b50951c143506dd322430970166e80a7e0eb9f0ff0b6fd4` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.55-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.55-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.55-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4601' versionName='4.22.55-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.54

| Changement | Ce qui change |
|---|---|
| **Le son envoyé tel quel est réessayé là où il avait été abandonné à tort** | Jusqu'à la 4.22.51, une seule coupure passagère de la sortie son suffisait pour que MUVIXA décode ensuite le son lui-même, pour toujours : plus de Dolby envoyé tel quel à la TV ou à l'ampli. La 4.22.52 a arrêté d'en arriver là, mais les appareils déjà passés au son décodé y restaient. À son premier lancement, cette version relit le journal de l'appareil : si le passage au son décodé vient bien d'une coupure passagère, le son tel quel est réessayé, une seule fois. Sans cette preuve, rien ne change. Si l'appareil perd vraiment cette sortie, MUVIXA repasse au son décodé tout seul. |

Aucun changement à l'écran. Si tu avais choisi toi-même la sortie du son dans les réglages, ton choix n'est pas touché.

Coût mesuré de ce qu'a ajouté la 4.22.54 (sur notre machine d'essai, pas sur une box) : 87 milliardièmes de seconde par image demandée pour le plafond des images ; 3,8 millièmes de seconde toutes les 15 secondes, hors du fil d'affichage, pour le suivi des ressources.

À confirmer sur de vrais appareils, comme le reste : rien de tout cela n'a tourné chez nous sur une box.

Ce que cette version ne règle pas encore : une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée ou noire avec le son sur certaines chaînes H.264 ; une source qui n'envoie que le son ; un accueil lent sur Chromecast HD avec un très gros catalogue. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 792 tests. 1 790 réussis au passage complet ; deux essais d'écran chronométrés ont échoué pendant un redémarrage de la machine d'essai, puis réussi trois fois de suite relancés seuls. Chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
