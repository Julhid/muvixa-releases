# MUVIXA 4.17-dev.15 — canal Dev (essais)

Version de **stabilisation uniquement** (aucune nouvelle fonction), **pas publiée sur Google Play**, et **pas une RC1**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4314, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).
Construite depuis le commit [`4c17f1f`](https://github.com/Julhid/muvixa-app/commit/4c17f1f) (branche `feature/4.17-smart-sources`), le même que celui testé par GitHub Actions ([passage 48209269740](https://github.com/Julhid/muvixa-app/actions/runs/48209269740)).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.15-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.15/MUVIXA-4.17-dev.15-arm64-v8a.apk) | 31,1 Mo | `7098c161ffd0108df8c79f0bd8237df8258f2902a54a3d95550eb8902788ba24` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.15-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.15/MUVIXA-4.17-dev.15-armeabi-v7a.apk) | 29,8 Mo | `7c2b5429b585ee389ece40bd3a648d49485cd28834aad32b46064c6f3ec10962` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.15-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.15/test/MUVIXA-Test-4.17-dev.15-arm64-v8a.apk) | `7d706388aa2338829fe3690e04b9dda9a2570cf36e6086c1b4b02961c76f0d8a` |
| 32 bits | [MUVIXA-Test-4.17-dev.15-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.15/test/MUVIXA-Test-4.17-dev.15-armeabi-v7a.apk) | `a5073d5e31f9d6f5782171941510e40192789690c3895d17d4bbbb2ed78af8eb` |

## Corrections de l'audit de la dev.14

| Réf. | Correction | Vérifiée par |
|---|---|---|
| B01 | Statistiques anonymes désactivées : réglage pris en compte avant tout effacement ; date de coupure enregistrée, tout signal ou lot préparé avant ne part jamais ; envoi en cours coupé ; signal gardé, boîtes d'envoi, compteurs et lots effacés ; rien n'est noté pendant la coupure. | `PingKeepTest` (coupure avec signal gardé, signal préparé avant la coupure) |
| B02 | Remplacement : positions, noms, guides, décalages et ordres copiés seulement là où la nouvelle source n'avait rien ; rien n'est écrasé et l'ancienne valeur reste. L'annulation ne retire que ce que le remplacement a créé. | `ReplaceSourceTest.collisionsNeverOverwriteAndUndoGivesBackBothSides` |
| B03 | Mesures : passage des compteurs dans une boîte d'envoi en une seule écriture par fichier ; signal construit depuis les boîtes, effacées seulement après confirmation. Compteurs synchronisés. Secondes regardées gardées. Lot du banc d'essai et file vidée en une seule écriture. | `PingKeepTest` (arrêt brutal, minutes), `BenchAutoTest` |
| B03 | Double comptage : un signal gardé confirmé plus tard compte l'appareil pour ce jour, le suivant part avec « again ». Fonctions du jour dans « use_new », comptées même avec « again ». Signal abandonné après 30 jours, identifiants gardés 35 jours par le serveur. | `PingKeepTest`, `tools/test-ping-save.mjs` |
| B04 | Lots des versions précédentes complétés (appareil, version « ? » en canal dev) ; lots illisibles, avec moins de 10 zappings valides, de plus de 14 jours ou refusés par le serveur (400/422) abandonnés. Mémoire inconnue non envoyée, acceptée comme absente. | `BenchAutoTest`, `tools/test-ping-save.mjs` |
| B05 | Serveur : un doublon n'est confirmé que si l'identifiant est vraiment enregistré ; toute autre erreur répond 503. | `tools/test-ping-save.mjs` |
| B06 | Lecture : moteur retiré du service avant d'être arrêté ; fin et erreurs encore en attente d'une lecture précédente ignorées ; relances différées d'une séance dépassée ignorées. Fin admise seulement à la 2e erreur rapprochée (1 min) au même endroit (15 s près), dans les 20 dernières secondes, et jamais quand l'appareil est hors ligne. | `EndOfVideoTest` |
| B07 | Canal « rc » pour les versions candidates (appli et serveur) : jamais mêlé au stable sur la page Performances. | `BenchAutoTest`, `tools/test-ping-save.mjs` |
| B08 | Signal d'une appli 4.16 (sans identifiant) accepté et compté comme avant ; tables `ping_seen` et index `bench_auto_dk` vérifiés dans la base en service. | `tools/test-ping-save.mjs`, requête D1 |

Tests automatiques : 604, tous réussis (machine de build et GitHub Actions). Site : commit [`7c027a9`](https://github.com/Julhid/muvixa-web/commit/7c027a9).

Version précédente : [4.17-dev.14](../4.17-dev.14/README.md).
