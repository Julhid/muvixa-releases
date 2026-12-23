# MUVIXA Test 4.22.46 — Trakt refait de fond en comble, acteurs et réalisateurs avec leur filmographie

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.46 contient toute la [4.22.44](../4.22.44/README.md) (favoris réunis titre par titre entre appareils, rapports anonymisés, et toute la 4.22), plus les changements ci-dessous. Il n'y a pas eu de 4.22.45 publiée : son contenu est ici.

Construite depuis le commit [`ec0191d`](https://github.com/Julhid/muvixa-app/commit/ec0191d) (branche `feature/4.22`). Code de version 4592.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.46-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.46/test/MUVIXA-Test-4.22.46-arm64-v8a.apk) | 31,8 Mo | `4a96af8c0eb2efb0292edb2a408fac2aa9e312c01a8cc4baead02c8c1fcf5f5b` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.46-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.46/test/MUVIXA-Test-4.22.46-armeabi-v7a.apk) | 30,5 Mo | `2f071e0c90e0534dcf29b80fc1b3cae868d2398d8a5ef31b58af6282404d06ac` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée. Le compte Trakt se relie lui aussi dans MUVIXA Test, à part.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.46-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.46-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.46-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4592' versionName='4.22.46-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.44

| Changement | Ce qui change |
|---|---|
| **Trakt : les favoris arrivent enfin** | Une série ou un film ajouté aux favoris sur Trakt n'arrivait jamais dans MUVIXA : l'appli ne lisait que l'historique. Favoris, « à regarder », listes personnelles, vus et non vus, reprises de lecture et notes sont maintenant synchronisés dans les deux sens. |
| **Un compte Trakt qui reste relié** | Le compte se déliait au hasard et les épisodes vus n'arrivaient plus. La connexion est refaite, sur la nouvelle adresse de Trakt, et l'historique est lu en entier, épisodes compris. |
| **Rien ne disparaît par surprise** | La première synchronisation réunit les deux côtés et ne retire rien. Ensuite, un retrait venu de Trakt s'annule d'un bouton pendant 30 jours, et un retrait de la moitié de la liste ou plus attend une seconde lecture identique, une demi-heure plus tard, avant d'être appliqué. Les favoris de MUVIXA absents de Trakt n'y partent que si vous le demandez. |
| **Un compte Trakt par profil** | Chaque profil relie son propre compte. Le compte déjà relié va au profil en cours. |
| **Trakt dans l'appli** | Un espace Trakt, un choix par élément synchronisé, une rangée sur l'accueil, votre note et vos listes sur les fiches, un calendrier et une rubrique « Découvrir ». En huit langues. Hors connexion, vos changements attendent et partent au retour du réseau. |
| **Acteurs et réalisateurs** | Sur une fiche : la distribution avec photos. En ouvrant une personne : sa page et sa filmographie, avec pour chaque titre ce qui est présent dans vos sources, déjà vu, en favori ou à regarder. Recherche par nom. Disponible quand un compte Trakt est relié (option « Acteurs et filmographies », qui se coupe) ; jamais pour un profil enfant. Sans Trakt, les noms donnés par votre fournisseur restent affichés comme avant. |

Ce que cette version ne règle pas encore : un favori retiré sur un appareil resté en version stable peut être remis par l'appareil relié à Trakt ; en mode sans échec, Trakt est lu mais pas synchronisé au lancement ; Trakt retire lui-même une série de sa liste « à regarder » dès le premier épisode vu, MUVIXA la garde dans « Plus tard ».

À confirmer sur de vrais appareils et avec de vrais comptes : tout cela est vérifié par des tests automatiques contre un faux serveur Trakt, pas avec un compte Trakt réel ni sur un appareil. Votre retour compte, surtout sur ces quatre gestes : un favori ajouté sur Trakt, un favori ajouté dans MUVIXA, un retrait, un épisode vu.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 386 tests réussis (données, lecteur, écrans, captures), dont 125 nouveaux ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté.
