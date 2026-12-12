# MUVIXA 4.17-rc8 — candidate à la version stable (canal Dev)

Huitième candidate à la version stable de la 4.17 : **la rc7 + deux corrections signalées sur le forum**. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4330. Construite depuis le commit [`7a2ba78`](https://github.com/Julhid/muvixa-app/commit/7a2ba78) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 695 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc8-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc8/MUVIXA-4.17-rc8-arm64-v8a.apk) | 29,7 Mo | `06d35cb86aaf241be35bd6038a684910710728a9f953666d7d22e01636e36aa3` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc8-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc8/MUVIXA-4.17-rc8-armeabi-v7a.apk) | 28,4 Mo | `24f6a090570c7d27d428b4ec1fcf9338124061611328e7a3f9442bf3e8bafc11` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc8-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc8-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc8-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4330' versionName='4.17-rc8'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes.

## Ce qui change depuis la rc7

| Correction | Trouvée dans | Vérifiée par |
|---|---|---|
| **Sous-titres « Désactivés » respectés** : une série dont la piste de traduction est marquée « par défaut » l'affichait à chaque épisode, malgré le réglage. Plus aucun sous-titre d'office avec « Désactivés » (ExoPlayer et VLC) ; les choisir dans le lecteur les rallume. | forum (cacou13) | revue du code du lecteur |
| **Quitter ferme vraiment MUVIXA** : tuée avec un service encore actif (écoute « Recevoir les vidéos même fermée », lecture gardée active, actualisation des listes), l'appli était relancée aussitôt en arrière-plan par Android ; un téléchargement seulement « en attente » l'empêchait aussi de se fermer. Les services sont maintenant arrêtés avant la fermeture ; seuls un enregistrement ou un téléchargement en cours la retiennent. | Julien (Freebox Pop) | revue du code |

Tests automatiques : 695, tous réussis.

Version précédente : [4.17-rc7](../4.17-rc7/README.md).
