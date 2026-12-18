# MUVIXA Test 4.22.5 — guide plus riche : épisodes, genres, Direct et Inédit

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.5.

La 4.22.5 contient toute la [4.22.4](../4.22.4/README.md) (partages réseau, lecture FTP avec accents, et toute la 4.22), plus les nouveautés ci-dessous.

Construite depuis le commit [`566b0f2`](https://github.com/Julhid/muvixa-app/commit/566b0f2) (branche `feature/4.22`). Code de version 4551.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.5-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.5/test/MUVIXA-Test-4.22.5-arm64-v8a.apk) | 30,0 Mo | `8257827dc97f9b461361e4dfd158b506c0e6f17c3f9bacc2dcf888c05f8b5586` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.5-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.5/test/MUVIXA-Test-4.22.5-armeabi-v7a.apk) | 28,8 Mo | `bf95e457f980bee0358c55f50f1287964d9f1663cdb448ee5a4c7b4103cb319b` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.5-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.5-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.5-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4551' versionName='4.22.5-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.4

| Nouveauté | Ce qui change |
|---|---|
| **Badges Direct, Inédit, 1re diffusion** | Quand le guide le précise, le programme porte un badge dans la grille du guide, la liste des programmes et le bandeau du guide sur TV. La fiche du programme ajoute aussi « Rediffusion ». |
| **Titre de l'épisode et genre** | Le titre de l'épisode (« Demi-finale aller », « S03E02 - Memento mori ») s'affiche sous le titre, avec le genre (« Série », « Sport »). La recherche dans le guide trouve aussi les titres d'épisodes. |
| **Titres nettoyés** | Les marques en petites lettres (« ᴸᶦᵛᵉ », « ᴺᵉʷ », « ᴴᴰ ») et les préfixes « Live: », « EN DIRECT - » ne polluent plus les titres : ils deviennent des badges. « Série - S02E05 » est séparé en titre et épisode. Les films avec un tiret (« Spider-Man - New Generation ») ne sont pas coupés. |
| **Aperçu du guide** | Dans les réglages d'une source, « Aperçu du guide » télécharge le guide saisi une fois et dit, avant de l'enregistrer : combien de chaînes il couvre, dont combien n'avaient pas de programme, jusqu'à quel jour il va, son poids, et ce qui passe en ce moment sur quelques chaînes. Rien n'est enregistré. |

Le guide déjà téléchargé est gardé à la mise à jour ; les nouvelles informations arrivent à sa prochaine actualisation.

Tests automatiques ciblés (guide, base du guide et sa mise à niveau, aperçu, navigation dans le guide, traductions) : tous réussis.
