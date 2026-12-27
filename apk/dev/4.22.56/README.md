# MUVIXA Test 4.22.56 — moins de demandes chez ton fournisseur quand il refuse une chaîne

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.56 contient toute la [4.22.55](../4.22.55/README.md) (son envoyé tel quel rendu à ceux qui l'avaient perdu), plus le changement ci-dessous.

Construite depuis le commit [`8cff538`](https://github.com/Julhid/muvixa-app/commit/8cff538) (branche `feature/4.22`). Code de version 4602.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.56-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.56/test/MUVIXA-Test-4.22.56-arm64-v8a.apk) | 32,0 Mo | `8e8cda037053b5e2042ab84ed65f6ea6deeb29ee0e26191c961a1b8f5af0d0a4` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.56-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.56/test/MUVIXA-Test-4.22.56-armeabi-v7a.apk) | 30,7 Mo | `17c4e69db1b82b1bebee15d58dc0a750fb64c70a67b722862b25d8e532370614` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.56-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.56-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.56-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4602' versionName='4.22.56-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.55

| Changement | Ce qui change |
|---|---|
| **Un refus du fournisseur n'est plus demandé deux fois** | Quand une chaîne lue avec VLC était refusée par ton fournisseur (abonnement occupé, trop de connexions), VLC retentait aussitôt de lui-même, et MUVIXA redemandait donc le même flux une deuxième fois dans la même seconde. Sur un abonnement qui compte ses connexions, c'est exactement ce qu'il ne faut pas faire. Désormais le refus est répété à VLC sans rien redemander au fournisseur : une demande au lieu de deux. Un nouvel essai que MUVIXA décide lui-même, lui, part toujours normalement. |
| **Le relais ne garde plus une connexion muette** | Une connexion locale qui n'envoie jamais sa demande est fermée au bout de 10 secondes. |

Mesuré dans les essais automatiques : pour une ouverture refusée, 1 demande au fournisseur au lieu de 2. Le rapport compte maintenant les demandes ainsi évitées (section « Ressources »), ce qui permettra de le vérifier sur de vrais appareils.

Aucun changement à l'écran. Pas encore essayé sur un appareil de notre côté.

Ce que cette version ne règle pas encore : une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée ou noire avec le son sur certaines chaînes H.264 ; une source qui n'envoie que le son ; un accueil lent sur Chromecast HD avec un très gros catalogue. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 797 tests (données, lecteur, écrans, captures), tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
