# MUVIXA Test 4.18-dev.26 — direct VLC de nouveau stable, fini l'audiodescription imposée

Vingt-sixième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev est en 4.17-rc16.

Construite depuis le commit [`ee5f71c`](https://github.com/Julhid/muvixa-app/commit/ee5f71c) (branche `feature/4.18`). Code de version 4426.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.26-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.26/test/MUVIXA-Test-4.18-dev.26-arm64-v8a.apk) | 29,8 Mo | `5933b9684528de96d8aeec9577c79edc12d12af7d8d70dc884e2c20209bcd990` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.26-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.26/test/MUVIXA-Test-4.18-dev.26-armeabi-v7a.apk) | 28,6 Mo | `d3204613854ae0bcac4394e90447881ad825c9dd7c921e04720a957885214938` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.26-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.26-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.26-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4426' versionName='4.18-dev.26-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.25, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Direct VLC de nouveau stable** | Un réglage ajouté le 14/12 pour recaler le son plus vite (dev.23 à dev.25) faisait jeter par VLC le son et les images arrivés un peu en retard, au moindre à-coup du réseau. Il est retiré, et la sortie son revient à celle d'avant. |
| **Plus d'audiodescription imposée** | Quand une chaîne passait sur une autre source, elle pouvait repartir avec la piste d'audiodescription. Cette piste n'est plus jamais choisie d'office (ExoPlayer comme VLC), sauf si tu la choisis toi-même dans le menu Audio. |

Tests automatiques : 787 tests, tous réussis.
