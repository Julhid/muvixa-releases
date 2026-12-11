# MUVIXA 4.17-rc6 — candidate à la version stable (canal Dev)

Sixième candidate à la version stable de la 4.17 : **la rc5 + des corrections trouvées dans les rapports et sur le forum**, surtout pour le direct qui gèle quand le serveur du fournisseur coupe sans arrêt. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4328. Construite depuis le commit [`53a963f`](https://github.com/Julhid/muvixa-app/commit/53a963f) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 691 tests automatiques ont tous réussi, sur la machine de build et sur GitHub Actions.

> **Version Dev restée bloquée** (« fichier de mise à jour illisible », par exemple sur Fire TV en 4.17-dev.19) : installe cette version **une fois à la main**, par-dessus, sans rien désinstaller ; ensuite, les mises à jour Dev repassent toutes seules.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc6-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc6/MUVIXA-4.17-rc6-arm64-v8a.apk) | 29,7 Mo | `16c6655a58b1894677d30ae5317d8595341f0fe6c96cd75a2c470b22af6ebd4f` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc6-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc6/MUVIXA-4.17-rc6-armeabi-v7a.apk) | 28,4 Mo | `d2ba6a3265f1b4078d03da7be4e0ecfcac6bd04a6ca32ca7c11f432290d44c4f` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-rc6-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc6/test/MUVIXA-Test-4.17-rc6-arm64-v8a.apk) | `bc15ef82cfb6cdaec9f728b0b2eed3eac6d9c361f875720775b1bc41e38646ef` |
| 32 bits | [MUVIXA-Test-4.17-rc6-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc6/test/MUVIXA-Test-4.17-rc6-armeabi-v7a.apk) | `775c3cac0d075c3fae113d5047c48e2ec5cac4c961690919b24cc09c16142b46` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc6-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc6-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-rc6-arm64-v8a.apk
aapt2 dump badging MUVIXA-4.17-rc6-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4328' versionName='4.17-rc6'
```

Résultat sur les 4 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet et version conformes.

## Ce qui change depuis la rc5

| Correction | Trouvée dans | Vérifiée par |
|---|---|---|
| **Direct qui gèle quand le serveur coupe sans arrêt** : certains serveurs ferment la connexion toutes les 10 à 25 s et renvoient à chaque reprise 10 à 13 Mo déjà reçus ; pendant ce temps, aucune image neuve n'arrive. Après 3 coupures de ce genre en 2 minutes, MUVIXA passe tout seul sur la même chaîne chez une autre de tes sources qui ne coupe pas (la mieux notée d'abord). Le compte suit la chaîne d'une reconnexion à l'autre, avec ExoPlayer comme avec VLC. | rapport de Julien (Freebox Pop, W9 FHD) | `CostlyCutsTest` |
| **Allers-retours entre deux versions d'une chaîne** : après des gels, l'image allégée ou l'autre version choisie était aussitôt remplacée par la « source de secours »… qui était la version qu'on venait de quitter. Toutes les 30 s, la lecture repartait. | rapport R-U7XPQ | revue du code du lecteur |
| **Téléchargements hors ligne coupés en cours de route** (« unexpected end of stream ») : repris tout seuls là où ils s'étaient arrêtés, 6 fois au plus, tant que chaque essai avance. | rapport R-KMSS7 | `DownloadsTest.aCutDownloadResumesByItself` |
| **Écran figé au démarrage** : la bande-annonce en fond de l'accueil ne démarre plus qu'au bout de 45 s (créer le lecteur web pendant le rangement figeait l'écran 6 s). | rapport R-KMSS7 | — |
| **Flèches de la grande affiche** (Accueil, Films, Séries) : après « Affiche suivante » à la télécommande, la sélection reste sur la flèche au lieu de repartir dans le menu. | forum (LastofTheName) | `HeroArrowFocusTest` (échouait avant la correction) |
| **À propos & soutien** : indique s'il s'agit de la version Google Play (mises à jour par le Play Store) ou de la version du site (canal Dev possible). | forum (cacou13) | — |

Tests automatiques : 691, tous réussis.

Version précédente : [4.17-rc5](../4.17-rc5/README.md).
