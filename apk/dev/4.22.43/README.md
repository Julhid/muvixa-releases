# MUVIXA Test 4.22.43 — la lecture passe avant le rangement, et « Tout retirer » tient

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.43 contient toute la [4.22.42](../4.22.42/README.md) (fichiers de données protégés contre l'écrasement, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`0ae041c`](https://github.com/Julhid/muvixa-app/commit/0ae041c) (branche `feature/4.22`). Code de version 4589.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.43-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.43/test/MUVIXA-Test-4.22.43-arm64-v8a.apk) | 31,7 Mo | `83252e393c915746c4f400a022d8ae5af54ea0bd201fd66f53216fae800a3e2a` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.43-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.43/test/MUVIXA-Test-4.22.43-armeabi-v7a.apk) | 30,4 Mo | `9f5c06b1e11758512eb9556284a3aae8990a8ead2a4642cfd7d8542fd943401b` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.43-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.43-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.43-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4589' versionName='4.22.43-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.42

| Changement | Ce qui change |
|---|---|
| **La lecture passe avant le rangement des listes** | Après une actualisation, MUVIXA range les titres en arrière-plan. Sur les petites box, ce rangement pouvait occuper l'appareil plus d'une minute pendant que vous regardiez une chaîne, avec un zapping ralenti. Il avance maintenant par petits lots, se repose entre deux lots tant qu'une lecture est en cours, et se met en pause pendant un zapping et quelques secondes après (une minute au plus en tout). Il finit toujours, simplement plus discrètement. |
| **« Tout retirer » de la rangée Continuer tient** | Un retrait fait juste au moment d'une synchronisation pouvait être défait par elle, et les titres revenaient. Le résultat d'une synchronisation est maintenant réuni avec ce que vous venez de faire, au lieu de le remplacer. Un titre retiré de l'historique ne revient plus depuis un autre appareil à jour. |
| **Ce que vous retirez ne reste pas dans la copie de secours** | La copie gardée à chaque enregistrement est refaite quand vous retirez quelque chose, sans jamais laisser l'appareil sans une version complète de vos données. |
| **Appareils à l'heure mal réglée** | Un appareil dont l'horloge avance ou retarde ne fausse plus les retraits des autres. |

Ce que cette version ne règle pas encore : les favoris, « plus tard » et les catégories masquées se synchronisent toujours par liste entière (un favori retiré peut revenir si un autre appareil a modifié sa liste entre-temps) ; un retrait fait depuis un appareil pas encore à jour (PC, TV, ancienne version) ne protège pas l'historique ; sur les petites box, une partie du rangement reste d'un seul bloc.

À confirmer sur de vrais appareils : tout cela est vérifié par des tests automatiques et par un banc de mesure sur PC (10 000 à 500 000 films et séries), pas sur une box. Votre retour compte, surtout sur le zapping juste après une actualisation et sur « Tout retirer » avec deux appareils.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 190 tests réussis (données, lecteur, écrans, captures), dont 118 nouveaux ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté.
