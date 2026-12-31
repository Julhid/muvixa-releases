# MUVIXA Test 4.22.73 — une source qui tarde ou se fige : la chaîne passe toute seule chez un autre fournisseur

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Elle contient toute la [4.22.72](../4.22.72/README.md), plus les changements ci-dessous.

Construite depuis le commit [`63a2977e`](https://github.com/Julhid/muvixa-app/commit/63a2977e) (branche `feature/4.22`). Code de version 4619.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.73-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.73/test/MUVIXA-Test-4.22.73-arm64-v8a.apk) | 32,4 Mo | `cb94c77a1f09f71bc8aba20fe0dc9f2ff3ffc8faaf2a7f8ca7f400bfda2158f4` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.73-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.73/test/MUVIXA-Test-4.22.73-armeabi-v7a.apk) | 31,0 Mo | `5f7e5ba3f1dbb705ba98b69af902aae888121523811dd82a24de354e54192317` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Ce qui change depuis la 4.22.72

| Changement | Ce qui change |
|---|---|
| **Direct : la chaîne passe toute seule chez un autre fournisseur** | Quand une source tarde à l'ouverture, MUVIXA prépare la même chaîne chez un autre de tes fournisseurs, sans rien te demander. La première image qui arrive prend l'écran et l'autre source est fermée aussitôt. En cours de lecture, la relève part quand plus rien de neuf n'arrive et que l'avance baisse, avant que l'image se fige. |
| **Plus de bandeau « Source lente »** | Le bandeau et « OK : changer maintenant » sont retirés. Après un changement à l'ouverture, un simple « Lecture via … » s'affiche ; en cours de lecture, aucun message. |
| **Refus du serveur** | Un refus net (accès refusé, trop de connexions…) fait passer tout de suite à une autre source, sans attendre. |
| **Adresse injoignable** | Une source dont l'adresse ne répond plus depuis 6 h passe après les autres, avec un nouvel essai toutes les 6 h. Elle n'est jamais retirée ni masquée. |
| **Boutons du lecteur** | Correction du carré à moitié transparent qui entourait les boutons lecture, pause, avance, retour, chaîne suivante et chaîne précédente. |

Limites voulues : une seule relève à la fois, jamais chez un fournisseur déjà occupé (lecture, enregistrement, téléchargement, mosaïque, aperçu), et rien ne change avec une seule source. Ton choix manuel d'une source est respecté.

## Ce qui reste à confirmer ou à faire

- **Rien de cette version n'a encore tourné sur un appareil.** Les durées annoncées viennent d'un banc simulé (source lente ou morte : environ 2 s au lieu de 7 à 16 s), pas d'un vrai fournisseur.
- **Chaînes en HLS, portails utilisés en secours, deux abonnements chez le même fournisseur** : pas préparables d'avance ; la relève y prend 4 à 5 s.
- **Mémoire et décodeur** : la relève garde un seul décodeur vidéo ; l'effet sur la mémoire des petites box reste à mesurer sur appareil.
- **Passage à une autre source** (4.22.72) : relevé dans le journal d'une Freebox Pop, image revenue 6,7 s puis 7,6 s après le début de l'attente. **▲ gardée appuyée** et **pays masqués à la synchronisation** (4.22.72) : un premier retour favorable sur une Freebox Pop, à confirmer.
- **Rang des sources et tri des films** (4.22.71) : un tri complet de 319 s a encore été relevé sur une box avec un très gros catalogue ; ce cas n'est pas corrigé ici.
- **Accueil**, **« Utiliser mon téléphone » depuis l'écran Sport** (4.22.71), **Mes chaînes**, **Match du soir** (4.22.69), **Mon forfait** (4.22.68), **favoris à la première synchronisation** (4.22.66) : toujours pas confirmés sur un appareil.
- Toujours ouverts : une image figée avec le son sur certaines chaînes, le plus souvent juste après une coupure du flux ; les fermetures par Android sur une TV à 1 Go.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.73-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.73-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.73-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4619' versionName='4.22.73-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis, bibliothèques 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : la suite complète (2 275 tests, chaque classe de test contrôlée comme exécutée) a tourné sans échec sur ce code, juste avant le changement du numéro de version (deux lignes) ; 99 tests ont été relancés après, sans échec. Aucun essai sur appareil de notre côté pour cette version.
