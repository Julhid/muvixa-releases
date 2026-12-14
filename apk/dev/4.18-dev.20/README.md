# MUVIXA Test 4.18-dev.20 — appareil plein mieux géré

Vingtième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev reste en 4.17-rc12.

Construite depuis le commit [`0d53de5`](https://github.com/Julhid/muvixa-app/commit/0d53de5) (branche `feature/4.18`). Code de version 4420.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.20-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.20/test/MUVIXA-Test-4.18-dev.20-arm64-v8a.apk) | 29,8 Mo | `eb06de45028b1dcab1b2f70b279ecc32b68d7d91a8059f23e203a0bf303958e6` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.20-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.20/test/MUVIXA-Test-4.18-dev.20-armeabi-v7a.apk) | 28,5 Mo | `a9dc37f470f389f84e14be672df110a5f2e472ea9f0176e0335437a374fbf1c3` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.20-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.20-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.20-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4420' versionName='4.18-dev.20-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.19, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Appareil plein** | Un enregistrement ne commence plus quand il reste moins de 200 Mo, et s'arrête net si l'appareil se remplit en cours de route : ce qui est déjà enregistré est gardé, et une notification le dit. Avant, il réessayait jusqu'à 30 fois, en rouvrant à chaque fois une connexion chez le fournisseur. Un téléchargement hors ligne ne se relance plus tout seul en boucle sur un appareil plein. Dans les deux cas, le message dit clairement qu'il faut libérer de la place. |
| **Zapping vérifié** | Un test de plus confirme qu'en passant à une autre chaîne, la demande au fournisseur repasse par la connexion déjà ouverte. |

Tests automatiques : 772, tous réussis sur la machine de build (le banc du démarrage se lance à part).
