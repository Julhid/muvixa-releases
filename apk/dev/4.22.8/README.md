# MUVIXA Test 4.22.8 — vidéos FTP à la suite

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.5.

La 4.22.8 contient toute la [4.22.7](../4.22.7/README.md) (vieux NAS en SMB1, et toute la 4.22), plus la correction ci-dessous.

Construite depuis le commit [`dadcfa6`](https://github.com/Julhid/muvixa-app/commit/dadcfa6) (branche `feature/4.22`). Code de version 4554.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.8-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.8/test/MUVIXA-Test-4.22.8-arm64-v8a.apk) | 30,0 Mo | `5f8f23697d2d985baed9b27831021636ef5c7806ec20a8757acdb58f8f7652e2` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.8-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.8/test/MUVIXA-Test-4.22.8-armeabi-v7a.apk) | 28,8 Mo | `27ce103e9a329d22bfe4e9d517e50a4993408c6bcac94d9123360bc7037355d0` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.8-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.8-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.8-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4554' versionName='4.22.8-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.7

| Correction | Ce qui change |
|---|---|
| **Vidéos FTP à la suite** | Après une première vidéo d'un partage FTP, la suivante échouait (« plus moyen de joindre le serveur ») jusqu'à fermer et rouvrir MUVIXA. En quittant une vidéo, MUVIXA demandait poliment au NAS d'arrêter l'envoi et attendait sa réponse, qui ne venait jamais : la connexion restait ouverte, et le NAS, qui n'en accepte que quelques-unes par appareil, refusait les suivantes (erreur 421). Maintenant la connexion est coupée tout de suite en quittant ou en avançant dans la vidéo, aucune attente n'est sans fin, et un NAS encore occupé est réessayé quelques fois. |

Tests automatiques ciblés (partages réseau, relais FTP, dont un faux NAS qui ne répond plus pendant un envoi et un autre qui refuse en 421) : tous réussis.
