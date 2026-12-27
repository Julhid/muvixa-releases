# MUVIXA Test 4.22.59 — une image trop lourde pour l'appareil est reconnue avant d'être tentée

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.59 contient toute la [4.22.58](../4.22.58/README.md) (une mémoire du lecteur qui s'emballe n'est plus relancée en boucle), plus les changements ci-dessous.

Construite depuis le commit [`a99e8bb`](https://github.com/Julhid/muvixa-app/commit/a99e8bb) (branche `feature/4.22`). Code de version 4605.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.59-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.59/test/MUVIXA-Test-4.22.59-arm64-v8a.apk) | 32,0 Mo | `95b1f035eda98de98f4bb973e71c71c786ab75a7794cbbc53f5785a44fab5a70` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.59-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.59/test/MUVIXA-Test-4.22.59-armeabi-v7a.apk) | 30,7 Mo | `684717ee19ab12648291c6e020ed3edfc673f596c970fbfc202caac46f1d154c` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.59-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.59-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.59-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4605' versionName='4.22.59-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.58

| Changement | Ce qui change |
|---|---|
| **Avant de décoder sans l'aide de l'appareil, MUVIXA vérifie ce qu'elle sait** | Quand une image dépasse ce qu'acceptent les décodeurs de l'appareil (souvent de la très haute définition), une autre qualité de la chaîne est essayée d'abord, comme avant. S'il n'y en a pas, VLC peut la décoder seul, sans les décodeurs de l'appareil : MUVIXA ne le tente plus si ce même genre d'image (même codec, au moins aussi grande, autant de bits de couleur ou plus) s'est déjà emballé sur cet appareil, ou si la mémoire libre ne peut pas contenir huit images décodées. Dans tous les autres cas l'essai a lieu. |
| **Une incompatibilité confirmée est retenue 30 jours** | Après un emballement, le genre d'image en cause est retenu pour cet appareil seulement, pendant 30 jours. Les chaînes du même genre vont directement vers une autre qualité ou un message clair. Les images plus légères restent essayées normalement. |
| **Un flux lisible n'est jamais écarté sur une supposition** | Sans preuve, MUVIXA essaie toujours. Un choix de VLC fait à la main pour une chaîne est toujours respecté. |
| **Un essai surveillé de plus près** | Pendant un décodage sans l'aide de l'appareil, une mémoire qui a gagné 300 Mo et monte encore de plus de 10 Mo par seconde sur deux relevés de suite est arrêtée tout de suite, quelle que soit la mémoire de l'appareil. Un décodage qui tient (ses réserves d'images se remplissent d'un coup, puis plus rien) n'est pas concerné. |
| **Un blocage de l'affichage dit ce qui l'entoure** | La ligne du journal ajoute le temps écoulé depuis l'ouverture, la mémoire libre de l'appareil et les tâches en cours. Rien ne change à l'écran : c'est pour comprendre les démarrages lents des TV à peu de mémoire. |

Mesuré dans les essais automatiques (sur notre machine de test, pas sur un appareil) :

- décodage emballé rejoué sur un appareil à 7,6 Go de mémoire : arrêt à 535 Mo après 10 secondes, au lieu de 3 040 Mo par la limite fixe ;
- deux heures simulées d'un décodage sans l'aide de l'appareil qui tient : aucun arrêt ;
- parcours de l'utilisateur rejoué sur l'écran de lecture avec des lecteurs de remplacement (5 essais) : autre qualité prise sans message ; sans autre qualité, lecteur fermé aussitôt, message clair, aucune relance ; « Réessayer » ne repasse pas par VLC ; la chaîne suivante joue normalement ; VLC choisi à la main est conservé.

Rien ne change pour la lecture des flux que l'appareil sait décoder. Pas encore essayé sur un appareil de notre côté.

Ce que cette version ne règle pas encore : les fermetures par Android sur une TV à 1 Go quand c'est l'appareil entier qui manque de mémoire ; un accueil bloqué une à deux secondes à l'ouverture sur ces mêmes appareils (cause pas encore prouvée, cette version la fera apparaître dans les rapports) ; une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée ou noire avec le son sur certaines chaînes H.264 ; une source qui n'envoie que le son. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 828 tests (données, lecteur, écrans, captures), tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
