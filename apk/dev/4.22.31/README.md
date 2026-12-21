# MUVIXA Test 4.22.31 — plus d'écran noir au lancement des chaînes, enregistrement à la main

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.31 contient toute la [4.22.30](../4.22.30/README.md) (démarrage plus rapide, accueil plus fluide, avertissement avant de supprimer une source, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`cba68e3`](https://github.com/Julhid/muvixa-app/commit/cba68e3) (branche `feature/4.22`). Code de version 4577.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.31-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.31/test/MUVIXA-Test-4.22.31-arm64-v8a.apk) | 30,2 Mo | `20fbe446c5768eacbd0459bc1ad6a022e43c7e4f0abd3614be3beb7195a3f163` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.31-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.31/test/MUVIXA-Test-4.22.31-armeabi-v7a.apk) | 28,9 Mo | `46b7ffc505deec0e4a02b7a0153b057e24102119b507b0abf48683c6635b3c97` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.31-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.31-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.31-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4577' versionName='4.22.31-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.30

| Changement | Ce qui change |
|---|---|
| **Plus d'écran noir à chaque chaîne** | Avec « Fréquence d'image automatique », la TV repassait à sa fréquence habituelle à chaque sortie du lecteur, puis changeait de nouveau à la chaîne suivante : quelques secondes d'écran noir à chaque lancement. Elle change maintenant une seule fois, à la première chaîne, et garde cette fréquence tant que MUVIXA est à l'écran. Une chaîne en 25 images/s reste en 50 Hz au lieu de passer en 25 Hz. |
| **Enregistrer à la main** | Enregistrements → « Programmer à la main » : une chaîne, un jour, une heure de début et une heure de fin, réglables à la télécommande. Une fin après minuit tombe le lendemain. |
| **Trier les sources** | À partir de 3 sources : « Ordre d'ajout » ou « A → Z » au-dessus de la liste. Seul l'affichage change. |
| **Enregistrer sur un partage réseau déjà ajouté** | Dans « Où enregistrer » → NAS, tes partages réseau s'affichent en boutons : identifiant, mot de passe et accord pour un ancien serveur SMB1 sont repris, plus rien à retaper. Sous-dossier facultatif. |

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : les 942 tests de la suite (données, lecteur, écrans, captures) réussis, dont 16 nouveaux pour ces changements. L'écriture d'un enregistrement sur un ancien serveur SMB1 n'a pas pu être essayée sur une vraie box.
