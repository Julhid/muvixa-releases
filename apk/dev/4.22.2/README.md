# MUVIXA Test 4.22.2 — profils verrouillés, confirmation de sortie, « Mes sources » repliable

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.2.

La 4.22.2 contient toute la [4.22.1](../4.22.1/README.md) (et donc toute la 4.22 et la 4.21), plus les changements ci-dessous.

Construite depuis le commit [`8f7e303`](https://github.com/Julhid/muvixa-app/commit/8f7e303) (branche `feature/4.22`). Code de version 4548.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.2-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.2/test/MUVIXA-Test-4.22.2-arm64-v8a.apk) | 30,0 Mo | `29130532c9b535a5be545c0100d152284f2a04f68c75be1a40a982d7daf8b115` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.2-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.2/test/MUVIXA-Test-4.22.2-armeabi-v7a.apk) | 28,8 Mo | `ee46a8e5c657fae5860100a676086c08ee918cdb451e03627da6638b6d769bc3` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.2-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.2-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.2-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4548' versionName='4.22.2-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.1

| Changement | Ce qui change |
|---|---|
| **Profils verrouillés, sans exception** | Le code d'un profil verrouillé est demandé à chaque lancement, quelle que soit la façon d'ouvrir l'appli : démarrage avec la box, reprise de la dernière chaîne, « Qui regarde ? » désactivé, un seul profil, ouverture depuis une notification. Avant, ces chemins entraient dans le profil sans code. Une fois le code saisi, il n'est plus redemandé tant que l'appli reste ouverte. |
| **Confirmer avant de quitter** (téléphone, tablette) | Sur l'Accueil, la touche Retour demande « Quitter MUVIXA ? » au lieu de fermer l'appli d'un coup. Réglage « Confirmer avant de quitter » dans Sources & réglages, activé par défaut ; désactivé, Retour ferme l'appli directement (TV comprise). |
| **« Mes sources » repliable** | Dans Sources & réglages, la liste des sources se replie comme les autres rubriques. Elle est ouverte par défaut et l'appli garde ton choix. |

Tests automatiques ciblés (profils, touche Retour, réglages, rubriques repliables, réglages à distance) : tous réussis.
