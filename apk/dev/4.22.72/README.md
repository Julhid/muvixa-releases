# MUVIXA Test 4.22.72 — une chaîne sans image passe plus vite à une autre source, et une correction pour ▲ gardée appuyée, qui figeait l'appli

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Elle contient toute la [4.22.71](../4.22.71/README.md), plus les changements ci-dessous.

Construite depuis le commit [`11ca7987`](https://github.com/Julhid/muvixa-app/commit/11ca7987) (branche `feature/4.22`). Code de version 4618.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.72-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.72/test/MUVIXA-Test-4.22.72-arm64-v8a.apk) | 32,3 Mo | `2acedc4d851bce7c79f2654e80c6721b393d35e62ce76709fc014522fceb4c75` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.72-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.72/test/MUVIXA-Test-4.22.72-armeabi-v7a.apk) | 31,0 Mo | `f1cc88d3afe531df2c94ca1b11555f4b05e25988e237ec8b8300c4e22bb65fb5` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Ce qui change depuis la 4.22.71

| Changement | Ce qui change |
|---|---|
| **Direct sans image : la même chaîne ailleurs, plus vite** | Quand une chaîne reste sans image, MUVIXA cherche la même chaîne chez une autre de tes sources après 8 s environ à l'ouverture, ou 7 s sur une image figée, au lieu de 16 à 41 s. Un bandeau « Source lente, passage à … » s'affiche dès 2 s ; OK change tout de suite. Si aucune source ne répond, le message arrive vers 26 s. Avec une seule source, rien ne change. |
| **▲ ou ▼ gardée appuyée** | Dans les longues listes (lecteur, Direct, Films, Séries, guide, favoris, recherche…), garder la touche appuyée pouvait figer l'appli plusieurs secondes. La liste rejoint maintenant la ligne choisie avant d'aller plus loin. |
| **Pays et catégories masqués : une source reçue par synchronisation les respecte** | Une source ajoutée à ton compte puis reçue sur un autre appareil arrivait avec tout visible. Elle suit maintenant les catégories et les pays que tu as masqués ailleurs, profil par profil. Une catégorie que tu réaffiches est retenue et transmise à tes autres appareils. |
| **Après un zapping** | Un gel de 15 s ne relance plus la chaîne précédente. |

## Ce qui reste à confirmer ou à faire

- **Rien de cette version n'a encore tourné sur un appareil.** Les durées ci-dessus viennent de tests automatiques avec des lecteurs simulés, pas d'un vrai fournisseur.
- **Synchronisation des catégories masquées** : le site et la version PC ne connaissent pas encore les catégories réaffichées ; la version PC peut effacer ce choix quand elle réunit les profils.
- **Rang des sources et tri des films** (4.22.71) : un tri complet de 319 s a encore été relevé sur une box avec un très gros catalogue ; ce cas n'est pas corrigé ici.
- **Accueil**, **« Utiliser mon téléphone » depuis l'écran Sport**, **zapping rapide** (4.22.71), **Mes chaînes**, **Match du soir** (4.22.69), **Mon forfait** (4.22.68), **favoris à la première synchronisation** (4.22.66) : toujours pas confirmés sur un appareil.
- Toujours ouverts : une image figée avec le son sur certaines chaînes, le plus souvent juste après une coupure du flux ; les fermetures par Android sur une TV à 1 Go.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.72-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.72-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.72-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4618' versionName='4.22.72-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis, bibliothèques 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : la suite complète (2 240 tests, chaque classe de test contrôlée comme exécutée) a tourné sans échec sur ce code, juste avant le changement du numéro de version (deux lignes) ; 67 tests ont été relancés après, sans échec. Aucun essai sur appareil de notre côté pour cette version.
