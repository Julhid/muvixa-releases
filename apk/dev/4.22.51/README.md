# MUVIXA Test 4.22.51 — des réglages à distance plus fiables

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.51 contient toute la [4.22.50](../4.22.50/README.md) (programmes dès l'ouverture sur petite box, heure à l'écran), plus les changements ci-dessous.

Construite depuis le commit [`f134871`](https://github.com/Julhid/muvixa-app/commit/f134871) (branche `feature/4.22`). Code de version 4597.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.51-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.51/test/MUVIXA-Test-4.22.51-arm64-v8a.apk) | 32,0 Mo | `7b135ea83e338531892ce197d4313abbc1e246ecb77d493fca11b5e045109f51` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.51-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.51/test/MUVIXA-Test-4.22.51-armeabi-v7a.apk) | 30,6 Mo | `95edabff9a9312a9e3573f1e09d0f033b9af40ad6f09edb0561a5825bd9ed18e` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.51-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.51-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.51-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4597' versionName='4.22.51-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.50

| Changement | Ce qui change |
|---|---|
| **L'appli répond à ce que tu demandes depuis Mon compte** | Quand tu changes un réglage ou envoies une commande depuis ton espace sur muvixa.app, l'appareil dit maintenant ce qu'il en a fait. Tu n'as plus à deviner si c'est passé. |
| **Un réglage plus ancien n'écrase plus un plus récent** | Si deux appareils, ou le site et un appareil, modifient les réglages presque en même temps, la version dépassée est refusée au lieu de remplacer la plus récente. |

À confirmer sur de vrais appareils : ces changements n'ont pas encore tourné sur un appareil de notre côté. Si un réglage envoyé depuis Mon compte n'arrive pas, ou revient en arrière tout seul, un rapport (Plus › À propos) juste après aide beaucoup.

Ce que cette version ne règle pas encore : une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée avec le son après plusieurs coupures du flux ; une source qui n'envoie que le son. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 685 tests (données, lecteur, écrans, captures), 1 684 réussis ; l'échec est un test de synchronisation Trakt connu pour échouer de temps en temps, repassé deux fois avec succès ensuite ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
