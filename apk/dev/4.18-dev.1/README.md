# MUVIXA Test 4.18-dev.1 — aperçu de la 4.18 (navigation à la télécommande)

Premier aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier. Rien ne change sur le canal Dev (qui reste sur la 4.17-rc3), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`4571985`](https://github.com/Julhid/muvixa-app/commit/4571985) (branche `feature/4.18`), le même que celui testé par GitHub Actions. Code de version 4400.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.1-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.1/test/MUVIXA-Test-4.18-dev.1-arm64-v8a.apk) | 29,7 Mo | `86bd4f6d0009dc341268cc86c561f92e5990ab87c68d4bb3b7f8cd00b5ea3983` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.1-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.1/test/MUVIXA-Test-4.18-dev.1-armeabi-v7a.apk) | 28,6 Mo | `c3391b2ec212c5486a0497983e7e45508222d084f7d4eaded705b59c110f9592` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.1-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.1-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.1-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4400' versionName='4.18-dev.1-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA).

## Ce qu'il y a à essayer

| Nouveauté | Ce qui change |
|---|---|
| **Menu de la TV façon Disney+ / Free TV** | Icônes seules, le menu s'ouvre avec les libellés quand on y va. La flèche gauche ouvre le menu sur l'onglet de l'écran affiché, la flèche droite ramène exactement sur l'élément quitté, chaque onglet garde sa position. |
| **Touche Retour** | Haut de l'écran, puis menu, puis Accueil, puis « Quitter MUVIXA ? ». |
| **Réglages repliables** | Chaque rubrique est fermée par défaut : la page se lit comme un sommaire. |
| **Pause du direct** | Recul et avance à la seconde près, image qui repart tout de suite, plus de fin de lecture après une très longue pause, clé USB utilisée si elle a plus de place. |
| **Générique de début** | Retenu après 3 épisodes concordants de la même saison, plus sur un seul saut. |
| **Recherche** | Une faute de frappe tolérée quand rien ne correspond (« gladator » trouve Gladiator). |
| **Nouvelle source** | Les catégories masquées ailleurs (même nom, même pays) sont masquées d'office. |
| **Mises à jour Dev, Stalker sur petite box** | Les mêmes corrections que la 4.17-rc3. |

Tests automatiques : 710, tous réussis (machine de build et GitHub Actions).
