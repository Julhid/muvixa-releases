# MUVIXA Test 4.22.57 — l'écran Films et Séries ne se fige plus quand le catalogue change

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.57 contient toute la [4.22.56](../4.22.56/README.md) (un refus du fournisseur n'est plus demandé deux fois avec VLC), plus les changements ci-dessous.

Construite depuis le commit [`a73f324`](https://github.com/Julhid/muvixa-app/commit/a73f324) (branche `feature/4.22`). Code de version 4603.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.57-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.57/test/MUVIXA-Test-4.22.57-arm64-v8a.apk) | 32,0 Mo | `b22dde8eaedc9d9f89bd9c7f725d4e0d1b70ed76d8275dba5f1d2ff2ae70d6b7` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.57-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.57/test/MUVIXA-Test-4.22.57-armeabi-v7a.apk) | 30,7 Mo | `489501e2b6a9293281daf182fe79a731ea178410cbc650e37160f82abb0b41f7` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.57-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.57-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.57-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4603' versionName='4.22.57-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.56

| Changement | Ce qui change |
|---|---|
| **L'écran Films ou Séries ne se fige plus quand le catalogue change** | À chaque changement du catalogue (une source qui se met à jour, une catégorie masquée, le mode d'affichage), l'écran compare l'ancienne liste de films et la nouvelle pour savoir s'il doit se redessiner. Cette comparaison relisait toute la base, titre par titre, pendant que l'écran attendait : avec une très grosse vidéothèque, l'affichage se bloquait une à deux secondes. Elle se fait maintenant sans lire un seul titre. |
| **Une connexion lente au zapping dit où elle a traîné** | Quand la connexion d'une chaîne dépasse deux secondes, le journal note ses étapes (nom du serveur, ouverture de la connexion, attente de la réponse, passage par le DNS de secours), sans aucun nom de serveur. Rien ne change à l'écran : c'est pour trouver la cause des zappings lents dans les prochains rapports. |
| **Suivi des ressources plus juste** | La mise en route de l'appli n'est plus notée comme une hausse anormale, et un nom de tâche ne peut plus laisser passer un bout d'adresse dans un rapport. |

Mesuré dans les essais automatiques (sur notre machine de test, pas sur un appareil) : comparer deux listes de 20 000 films prenait 351 ms et 400 lectures de la base ; elle prend maintenant 0,03 ms et aucune lecture.

Pas encore essayé sur un appareil de notre côté.

Ce que cette version ne règle pas encore : une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée ou noire avec le son sur certaines chaînes H.264 ; une source qui n'envoie que le son ; un accueil lent sur Chromecast HD avec un très gros catalogue. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 805 tests (données, lecteur, écrans, captures) ; chaque classe de test est contrôlée comme exécutée. 1 804 réussis au passage complet ; le dernier (sans rapport avec les changements de cette version) a échoué une fois pendant un redémarrage de la machine de test, puis a réussi relancé seul et dans son groupe entier (663 tests, 0 échec). Aucun essai sur appareil de notre côté pour cette version.
