# MUVIXA Test 4.22.61 — une protection d'urgence pour la mémoire des petits appareils

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.61 contient toute la [4.22.60](../4.22.60/README.md) (la surveillance de la mémoire ne dérange plus une lecture qui tient), plus les changements ci-dessous.

Construite depuis le commit [`0cf3672`](https://github.com/Julhid/muvixa-app/commit/0cf3672) (branche `feature/4.22`). Code de version 4607.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.61-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.61/test/MUVIXA-Test-4.22.61-arm64-v8a.apk) | 32,0 Mo | `3b58bf435c1d464ec1eebeff52a38aaabc1dadcbdba3e05d8e3c94911ca76b94` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.61-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.61/test/MUVIXA-Test-4.22.61-armeabi-v7a.apk) | 30,7 Mo | `ebfd725e19a0fa2afdb92253384874220f8fb9c64e07c15dcbc7a4b99de9511a` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.61-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.61-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.61-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4607' versionName='4.22.61-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.60

| Changement | Ce qui change |
|---|---|
| **Protection d'urgence de la mémoire du lecteur** | Depuis la 4.22.60, il faut trois relevés de suite, soit 15 secondes, pour arrêter une lecture dont la mémoire s'emballe : c'est ce qui évite de couper une lecture qui tient. Mais un petit appareil n'a pas 15 secondes. Pendant les 30 premières secondes d'une lecture, MUVIXA relève donc aussi la mémoire chaque seconde et arrête tout de suite si, à la fois : la lecture a déjà beaucoup pris, sa mémoire monte encore vite depuis trois secondes, et à ce rythme la mémoire libre de l'appareil serait épuisée avant le relevé suivant. Une lecture stable, même gourmande, n'est jamais concernée, ni des réserves d'images remplies d'un coup au démarrage. Un arrêt d'urgence n'est pas retenu d'une ouverture de l'appli à l'autre. |
| **Émojis des noms : par petites touches, jamais pendant une lecture** | La vérification d'avance des émojis (4.22.60) se fait maintenant quatre par quatre avec une pause entre deux, seulement une fois tous les catalogues lus, s'interrompt dès qu'une lecture commence, et s'arrête au bout de 15 secondes de travail. Les catégories passent avant les noms de chaînes. Le ralentissement retiré de l'écran des chaînes n'est ainsi déplacé ni vers le démarrage, ni vers la lecture. |

Mesuré dans les essais automatiques (sur notre machine de test, pas sur un appareil) :

- emballement de 47 Mo par seconde rejoué sur un appareil à 1 Go : arrêt d'urgence à 248 Mo après 4 secondes ; la mémoire libre serait passée sous le seuil d'Android à 6 secondes, et les trois relevés n'auraient agi qu'à 15 ;
- emballement de 150 Mo par seconde sur une box à 2 Go : arrêt en 3 secondes au plus ;
- paliers, réserves d'images remplies en une ou deux secondes, hausse lente, petite lecture sur un appareil sans mémoire libre : aucun arrêt d'urgence ;
- émojis : aucune vérification pendant une lecture, quatre au plus entre deux pauses.

Rien ne change à l'écran. Pas encore essayé sur un appareil de notre côté.

Ce que cette version ne règle pas encore : les fermetures par Android sur une TV à 1 Go quand c'est l'appareil entier qui manque de mémoire ; un accueil bloqué une à deux secondes à l'ouverture sur les petits appareils (cause pas encore prouvée) ; une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée ou noire avec le son sur certaines chaînes H.264 ; une source qui n'envoie que le son. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 843 tests (données, lecteur, écrans, captures), tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
