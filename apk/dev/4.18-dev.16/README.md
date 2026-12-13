# MUVIXA Test 4.18-dev.16 — partages réseau corrigés, gain du zapping mesuré

Seizième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev reste en 4.17-rc12.

Construite depuis le commit [`47dfe0d`](https://github.com/Julhid/muvixa-app/commit/47dfe0d) (branche `feature/4.18`). Code de version 4416.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.16-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.16/test/MUVIXA-Test-4.18-dev.16-arm64-v8a.apk) | 29,8 Mo | `12694fca2f137b72980d7e45620dafbdb27398a72b52a126ed1f90e01ccdac4c` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.16-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.16/test/MUVIXA-Test-4.18-dev.16-armeabi-v7a.apk) | 28,5 Mo | `7c7670f0a6335320646aa480519fba8f95992c5e1cccea31a3b099fc0a5ede83` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.16-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.16-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.16-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4416' versionName='4.18-dev.16-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.15, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Partages réseau : les bons identifiants** | Avec deux partages sur le même NAS (par exemple « films » et « series-enfants »), une vidéo pouvait partir avec les identifiants de l'autre partage. C'est maintenant toujours le partage qui contient la vidéo, et celui d'où tu l'as ouverte si le même dossier est ajouté avec deux comptes. |
| **Adresse de diffusion retenue plus prudente** | Quand MUVIXA retourne directement au serveur de diffusion d'une chaîne récente, les identifiants et cookies destinés au fournisseur ne sont pas envoyés à un autre serveur. |
| **Gain du zapping mesuré** | La ligne Zapping des rapports compare maintenant les zappings ouverts par l'adresse retenue et ceux passés par le fournisseur, sur ta box. Envoie un rapport après une soirée de zapping : c'est la mesure réelle. |

Tests automatiques : 765, tous réussis sur la machine de build (le banc du démarrage se lance à part).
