# MUVIXA Test 4.22.25 — serveurs DLNA, chaînes 4K et image absente

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.25 contient toute la [4.22.24](../4.22.24/README.md) (vieux serveurs SMB sur accord, accueil simple, émissions du direct dès l'ouverture, médiathèque du NAS, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`3fee33f`](https://github.com/Julhid/muvixa-app/commit/3fee33f) (branche `feature/4.22`). Code de version 4571.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.25-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.25/test/MUVIXA-Test-4.22.25-arm64-v8a.apk) | 30,1 Mo | `d08aa1f12cc5f2e5f5851e5cf1b41de36b350f246d4a4fff85c2f53d691dcb3c` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.25-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.25/test/MUVIXA-Test-4.22.25-armeabi-v7a.apk) | 28,8 Mo | `421ace18f594a84bea125e7ff1f8988d514f926dcdd0c28dfe513790c777e1cf` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.25-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.25-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.25-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4571' versionName='4.22.25-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.24

| Changement | Ce qui change |
|---|---|
| **Serveurs DLNA** | Dans Partages réseau, « Ajouter un partage » propose DLNA : MUVIXA cherche les box, NAS et PC qui partagent des vidéos sur le réseau de la maison (partage multimédia activé). Un appui ajoute le serveur ; ses dossiers se parcourent comme un partage SMB et ses vidéos s'ouvrent dans le lecteur. Rien à saisir : pas d'adresse, pas de mot de passe. |
| **Chaînes 4K trop lourdes** | Quand l'image d'une chaîne est plus grande que ce que l'appareil sait décoder (4K sur un téléphone limité au 1440p), MUVIXA ouvre tout de suite une autre qualité de la même chaîne, en laissant les autres versions 4K de côté. Avant, VLC la décodait sans l'aide de l'appareil : lent, et sa mémoire grimpait jusqu'à la relance. |
| **Image absente** | Quand ExoPlayer joue le son sans l'image et que VLC prend le relais, VLC relit la chaîne autrement après 10 s sans rien, au lieu d'attendre 20 s puis de passer à une autre version (TV Qilive : jusqu'à 30 s par version de M6). |

Tests automatiques : lecteur, données, partages réseau (dont DLNA) et écrans principaux réussis.
