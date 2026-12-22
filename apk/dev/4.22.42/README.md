# MUVIXA Test 4.22.42 — vos réglages, sources et favoris mieux protégés

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.42 contient toute la [4.22.41](../4.22.41/README.md) (écran plus réactif au lancement d'une lecture, son coupé rattrapé, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`4e5a4b7`](https://github.com/Julhid/muvixa-app/commit/4e5a4b7) (branche `feature/4.22`). Code de version 4588.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.42-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.42/test/MUVIXA-Test-4.22.42-arm64-v8a.apk) | 31,7 Mo | `92b32bf6816a98a4ee31bbed5bd463bc6fbd541eb03591e71489b7f97c3b710d` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.42-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.42/test/MUVIXA-Test-4.22.42-armeabi-v7a.apk) | 30,3 Mo | `904bdf3aa1844b1d00afa9555b6c6f24353c758cb39cc5765cc654a627039901` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.42-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.42-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.42-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4588' versionName='4.22.42-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.41

| Changement | Ce qui change |
|---|---|
| **Vos données ne peuvent plus être écrasées par un fichier abîmé** | Si le fichier de vos réglages, de vos sources, de vos profils (favoris, historique, reprises) ou de vos associations du guide devient illisible (arrêt brutal, stockage plein), MUVIXA ne repart plus de zéro en écrasant l'ancien : le fichier abîmé est mis de côté, et la dernière version valide, gardée à chaque enregistrement, est relue à sa place. Une suppression que vous faites vous-même (source, historique, profil) efface aussi cette copie. |
| **Plus de plantage si le stockage refuse un enregistrement** | Un enregistrement en arrière-plan qui échoue est noté dans le rapport au lieu de fermer l'appli. |
| **Lecteur VLC : mémoire mieux rendue** | Un petit objet restait retenu toutes les dix secondes pendant la lecture avec VLC. Il est maintenant rendu. |
| **Rapport plus précis sur les ouvertures lentes** | Quand l'ouverture d'une chaîne par VLC retient l'écran plus de 0,3 s, le rapport dit quelle étape a pris le temps. |

Ce que cette version ne règle pas encore : sur les petites box, l'écran peut se figer en zappant juste après une actualisation des listes (le rangement des titres occupe la box) ; c'est le prochain chantier.

À confirmer sur de vrais appareils : tout cela est vérifié par des tests automatiques (35 scénarios de panne simulés pour les fichiers), pas par un arrêt brutal ou un stockage réellement plein.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 071 tests réussis (données, lecteur, écrans, captures), dont 43 nouveaux ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté.
