# MUVIXA Test 4.22.52 — corrections tirées des rapports reçus

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.52 contient toute la [4.22.51](../4.22.51/README.md) (réglages à distance plus fiables), plus les changements ci-dessous.

Construite depuis le commit [`ae44863`](https://github.com/Julhid/muvixa-app/commit/ae44863) (branche `feature/4.22`). Code de version 4598.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.52-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.52/test/MUVIXA-Test-4.22.52-arm64-v8a.apk) | 32,0 Mo | `0ccc5b15a14fb31a1d538b717900565f28ae2b1ef42bef48692f180e239a709e` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.52-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.52/test/MUVIXA-Test-4.22.52-armeabi-v7a.apk) | 30,7 Mo | `42eb5111bfffb32595ad40ce1e790a016b0ee2b079ffde7dcba1759c288835b0` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.52-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.52-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.52-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4598' versionName='4.22.52-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.51

| Changement | Ce qui change |
|---|---|
| **Trakt : un compte tout juste relié ne se délie plus** | Une réponse de refus arrivée en retard, pour une demande plus ancienne, pouvait délier un compte Trakt que tu venais de relier. Elle est maintenant ignorée. |
| **L'appli ne se ferme plus quand on associe plusieurs chaînes au guide à la suite** | Chaque association relançait une lecture complète du guide, toutes en même temps : sur un téléphone, 17 lectures du même guide ont rempli la mémoire et fermé l'appli. Le guide n'est plus lu qu'une fois à la fois, et une seule fois après la dernière association. Tes sources reçoivent aussi moins de téléchargements du guide. |
| **Son : une coupure passagère de la sortie son ne fait plus rouvrir la chaîne** | Sur une box qui envoie le son tel quel à la TV ou à l'ampli (AC3, E-AC3), quand la sortie son se coupait un instant, MUVIXA rouvrait la chaîne et passait pour de bon au son décodé par l'appli, avec parfois un écran noir derrière. Le lecteur rouvre maintenant la sortie tout seul. Si le son ne revient pas en 8 secondes, ou si la coupure se répète dans les 10 minutes, l'ancienne réparation s'applique. |
| **Rapports : une appli mise en veille n'est plus notée « affichage bloqué »** | Quand Android suspendait l'appli en arrière-plan, le journal notait à tort un blocage de plusieurs minutes. |

À confirmer sur de vrais appareils : ces corrections viennent de rapports reçus (téléphone Xiaomi, NVIDIA SHIELD, Chromecast HD, OnePlus) et n'ont pas encore tourné sur un appareil de notre côté. Si le son se coupe encore sur une chaîne AC3 ou E-AC3, ou si l'appli se ferme pendant une mise à jour du guide, un rapport (Plus › À propos) juste après aide beaucoup.

Ce que cette version ne règle pas encore : une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée avec le son après plusieurs coupures du flux ; une source qui n'envoie que le son ; un accueil lent sur Chromecast HD avec un très gros catalogue. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 740 tests (données, lecteur, écrans, captures), tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
