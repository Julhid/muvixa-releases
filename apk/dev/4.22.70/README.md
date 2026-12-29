# MUVIXA Test 4.22.70 — tu choisis tes pays au premier lancement, et masquer une catégorie ne pèse presque plus rien

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Elle contient toute la [4.22.69](../4.22.69/README.md), plus les changements ci-dessous.

Construite depuis le commit [`535e927c`](https://github.com/Julhid/muvixa-app/commit/535e927c) (branche `feature/4.22`). Code de version 4616.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.70-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.70/test/MUVIXA-Test-4.22.70-arm64-v8a.apk) | 32,3 Mo | `be45337de5583d50306cf4696ebd2d7a2cf67d498ab11646d7999322f0573c04` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.70-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.70/test/MUVIXA-Test-4.22.70-armeabi-v7a.apk) | 31,0 Mo | `9fdf1c47a39801e9234c08951881bd975f51b31f279a610e8082a1790820c733` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Ce qui change depuis la 4.22.69

| Changement | Ce qui change |
|---|---|
| **Tes pays au premier lancement** | Sur une installation neuve, une fois ta première source rangée, MUVIXA montre les pays trouvés dans ta liste et te laisse choisir lesquels garder. La langue de ton appareil est toujours gardée, les autres s'ajoutent. Si la source est trop longue à ranger, c'est l'ancien choix qui s'applique. Les installations existantes ne changent pas. |
| **Catégories : les pays un par un** | Dans l'écran Catégories, la Belgique, la Suisse, le Québec et les autres pays du direct se proposent un par un, avec leur état réel. |
| **Favoris d'une autre appli : CSV et PLS** | Deux formats de plus pour l'import de favoris. Les accents des fichiers CSV sortis d'Excel sont lus correctement, et un fichier trop gros est refusé au lieu d'être coupé en route. |
| **Masquer une catégorie ou une source, sans tout retrier** | Jusqu'ici, masquer une catégorie de films ou une source relançait le tri de toute ta médiathèque. Le tri se limite maintenant aux titres concernés, avec le même résultat. Exception connue : masquer la première source de ta liste reste presque aussi long, parce que le rang de toutes les suivantes change. |
| **Journal plus précis** | Le journal joint aux rapports dit quel réglage a relancé un tri et donne le numéro de la chaîne pendant un zapping, pour que tes rapports nous en disent plus. |

## Ce qui reste à confirmer ou à faire

- **Rien de cette version n'a encore tourné sur un appareil.**
- **Tri allégé** : mesuré sur un PC seulement (296 550 titres : une catégorie masquée triée en 40 ms contre 766 ms avant ; la dernière source en 26 ms contre 844 ms ; la première source en 2,3 s contre 2,5 s). À confirmer sur une petite box.
- **Premier lancement** : à voir sur une installation neuve. Les pays des films qui arrivent après le direct ne sont pas encore demandés, et une liste PLS sans titres est ignorée.
- **Mes chaînes**, **Match du soir**, **avis avant la lecture** (4.22.69), **Sport depuis le téléphone**, **Mon forfait** (4.22.68), **favoris à la première synchronisation** (4.22.66) : toujours pas confirmés sur un appareil.
- Toujours ouverts : une image figée avec le son sur certaines chaînes, le plus souvent juste après une coupure du flux (réparée seule en une dizaine de secondes), les fermetures par Android sur une TV à 1 Go, et des changements de source trop rapprochés quand un serveur coupe sans arrêt.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.70-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.70-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.70-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4616' versionName='4.22.70-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis, bibliothèques 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 2 177 tests réussis sur l'ensemble, chaque classe de test contrôlée comme exécutée. La suite complète a tourné sur ce code juste avant le changement du numéro de version (deux lignes) ; 12 tests ont été relancés après, et depuis seuls des documents ont changé. Aucun essai sur appareil de notre côté pour cette version.
