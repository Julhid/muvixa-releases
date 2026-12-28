# MUVIXA Test 4.22.63 — le Sport Center

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Elle contient toute la [4.22.62](../4.22.62/README.md) (message « Lecture impossible »), plus le nouvel écran Sport.

Construite depuis le commit [`3912463`](https://github.com/Julhid/muvixa-app/commit/3912463) (branche `feature/4.22`). Code de version 4609.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.63-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.63/test/MUVIXA-Test-4.22.63-arm64-v8a.apk) | 32,1 Mo | `2e350eb505a8b434fa353c54f4e20cab7ef85d4e3d204634628671841eea5247` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.63-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.63/test/MUVIXA-Test-4.22.63-armeabi-v7a.apk) | 30,8 Mo | `97af1184a0b9eb719aa73674e36a03e513d65705347cf0d2dfaaa3338deaa94a` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Ce qui change depuis la 4.22.62

| Changement | Ce qui change |
|---|---|
| **Sport Center** | L'écran Sport range les matchs et les courses de ton guide : en direct, à venir, par jour (jusqu'à 8 jours), par sport et par compétition, avec tes équipes d'abord. Une même affiche annoncée par plusieurs chaînes ne fait qu'un événement. |
| **Où regarder** | Pour chaque match, les chaînes de **tes** sources qui l'annoncent, avec le degré de certitude (annoncé par le guide, probable, possible). Tu peux corriger une mauvaise chaîne, et ton choix est gardé. MUVIXA ne fournit aucune chaîne. |
| **Sans spoiler** | Une option cache les scores dans les titres et les résumés. |
| **Tes équipes** | « OM » trouve aussi « Marseille - Lens », « PSG » trouve « Paris Saint-Germain ». |
| **Rappels** | 2, 5, 15 minutes ou 1 heure avant. La notification dit le temps qu'il reste vraiment, un match annoncé sous plusieurs titres ne donne qu'un rappel, et un redémarrage ne renvoie pas un rappel déjà affiché. |
| **Changement d'horaire** | Si un match qui a un rappel change d'heure dans le calendrier public, une notification le dit. |
| **Ancien écran Sport** | Toujours là : un réglage permet d'y revenir. |

Le calendrier public vient d'[OpenLigaDB](https://www.openligadb.de) (licence ODbL) et ne couvre que quelques compétitions. La Ligue 1 et le Top 14 n'y sont pas : pour elles, tout vient de ton guide TV. Ce calendrier n'annonce pas non plus les reports ni les annulations aujourd'hui.

Mesuré sur notre machine de test, pas sur un appareil, avec 20 000 chaînes : écran Sport calculé en 0,1 s au lieu de 2 s, avec 87 Mo de mémoire utilisés pendant le calcul au lieu de 990 Mo.

## Ce qui reste à confirmer ou à faire

- **Rien n'a encore tourné sur un appareil** : une box à 1 Go, une vraie télécommande et l'heure d'arrivée des rappels quand l'appareil est en veille sont à essayer.
- Quand un match change d'heure, l'ancien rappel reste : pense à le vérifier.
- Deux programmes de la même affiche qui se suivent sur la même chaîne sont réunis en un seul événement : une rediffusion collée au direct, si le guide ne la signale pas, paraît donc encore en direct.
- Les points ouverts de la 4.22.62 le restent.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.63-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.63-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.63-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4609' versionName='4.22.63-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis, bibliothèques 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 919 tests, tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.
