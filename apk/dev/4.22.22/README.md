# MUVIXA Test 4.22.22 — partages SMB des vieilles box

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.22 contient toute la [4.22.21](../4.22.21/README.md) (bouton « Quitter », port 139 pour les vieux serveurs SMB, profils masqués, médiathèque du NAS, et toute la 4.22), plus la correction ci-dessous.

Construite depuis le commit [`55d0c99`](https://github.com/Julhid/muvixa-app/commit/55d0c99) (branche `feature/4.22`). Code de version 4568.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.22-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.22/test/MUVIXA-Test-4.22.22-arm64-v8a.apk) | 30,1 Mo | `ed281529d3585703e10c404a270668571138f1ff489d3b652269a1ffe3c8b504` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.22-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.22/test/MUVIXA-Test-4.22.22-armeabi-v7a.apk) | 28,8 Mo | `550dc90c7cd8b0e6991d24eef11115db8f78bd53423774ffa7ae9709bb3a5879` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.22-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.22-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.22-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4568' versionName='4.22.22-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.21

| Correction | Ce qui change |
|---|---|
| **Partages SMB des vieilles box** | Avec la 4.22.21, la box SFR de cacou13 répondait enfin (port 139), mais refusait la connexion : « NTLMv2 requires extended security ». Ces vieux serveurs ne connaissent que l'ancienne façon de s'identifier (NTLM). MUVIXA l'accepte maintenant, uniquement pour ces vieux serveurs en SMB1, sur le réseau de la maison. |

Tests automatiques ciblés (partages réseau) : tous réussis.
