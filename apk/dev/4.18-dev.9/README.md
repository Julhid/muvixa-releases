# MUVIXA Test 4.18-dev.9 — connexion des chaînes mesurée en détail

Neuvième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test 4.18-dev.9 si tu l'as. Rien ne change sur le canal Dev (4.17-rc8), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`de2ed85`](https://github.com/Julhid/muvixa-app/commit/de2ed85) (branche `feature/4.18`). Code de version 4409.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.9-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.9/test/MUVIXA-Test-4.18-dev.9-arm64-v8a.apk) | 29,7 Mo | `cc9471485023c3124f5ab32e57d539e8662814436c9546c9e74eaafe46a48661` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.9-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.9/test/MUVIXA-Test-4.18-dev.9-armeabi-v7a.apk) | 28,5 Mo | `c78a475916a94df5bf83d1ff7d2c3604733aec6dcc691c910402137f16486095` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.9-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.9-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.9-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4409' versionName='4.18-dev.9-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA).

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.8 (lecteur gardé au zapping, VLC plus rechargé, objectifs de performance, zapping mesuré étape par étape), plus :

| Nouveauté | Ce qui change |
|---|---|
| **Connexion des chaînes mesurée en détail** | Sur un premier téléphone, les trois quarts du temps d'un zapping partent dans la connexion au serveur du fournisseur (824 ms sur 1,1 s). La ligne « Zapping » la découpe maintenant : réponse du fournisseur, renvoi vers son serveur de diffusion, et connexion déjà ouverte ou non. C'est ce qui dira comment l'accélérer. |
| **Objectifs plus justes** | Stabilité sur les 30 jours du calendrier ; « 95 % des zappings » jamais sous-estimé ; sans plantage, le rapport le dit sans prétendre prouver 99,9 %. |
| **MUVIXA Test à côté de MUVIXA** | Les chaînes de l'accueil Android TV et la recherche du système ouvrent toujours la bonne appli (MUVIXA Test a ses propres liens internes). |
| **Diagnostic** | Une appli simplement balayée ou quittée n'est plus signalée comme une « fermeture anormale ». |

Pour aider : zappe une vingtaine de fois sur tes chaînes habituelles, puis envoie un rapport (Plus › Aide et MUVIXA › Envoyer un rapport). Si une chaîne reste noire ou garde le son de la précédente, dis-le en précisant laquelle.

Tests automatiques : 749, tous réussis sur la machine de build (le banc du démarrage se lance à part).
