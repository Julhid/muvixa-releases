# MUVIXA 4.17-dev.16 — canal Dev (essais)

Version de **stabilisation uniquement** (aucune nouvelle fonction), **pas publiée sur Google Play**, et **pas une RC1**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4315, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).
Construite depuis le commit [`c158d9d`](https://github.com/Julhid/muvixa-app/commit/c158d9d) (branche `feature/4.17-smart-sources`) : le code de l'appli est celui de [`b7db0ca`](https://github.com/Julhid/muvixa-app/commit/b7db0ca), `c158d9d` ne corrige que le fichier du workflow. C'est le commit testé par GitHub Actions ([passage 48234384579](https://github.com/Julhid/muvixa-app/actions/runs/48234384579)).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.16-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.16/MUVIXA-4.17-dev.16-arm64-v8a.apk) | 31,1 Mo | `05cec162ca3cf674e026b7d0dd87b170c6f67f8d9655de22f2a6bd93c0c10482` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.16-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.16/MUVIXA-4.17-dev.16-armeabi-v7a.apk) | 29,8 Mo | `f996eb4fd913e12ba063944da7639914ab61c085df2089d2651249478a0817bf` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.16-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.16/test/MUVIXA-Test-4.17-dev.16-arm64-v8a.apk) | `d872f8cf34726bbeadc326531d2755225b2dad4c91776cb7617ea32d797b3d7f` |
| 32 bits | [MUVIXA-Test-4.17-dev.16-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.16/test/MUVIXA-Test-4.17-dev.16-armeabi-v7a.apk) | `37611eb76cfc2bba604252af56cb1256a347ee3c663a03e08805887b2078a502` |

## Corrections de l'audit de la dev.15

| Réf. | Correction | Vérifiée par |
|---|---|---|
| P0-01 | Consentement : génération enregistrée, avancée à chaque désactivation des statistiques. Purge immédiate (plus de fil différé), sous le même verrou que la préparation et la confirmation. Signal et lots portent leur génération et sont jetés s'ils viennent d'une génération passée ; une réponse reçue après une désactivation ne touche plus à rien. | `PingKeepTest` : désactivation pendant un envoi en cours (appel coupé), désactivation puis réactivation immédiate, signal préparé avant la coupure, ancien corps sans métadonnées ; `BenchAutoTest.aBatchFromAnOldConsentIsDropped` |
| P0-02 | Annulation d'un remplacement : la valeur copiée est enregistrée. Copie intacte : retirée. Copie modifiée et ancienne intacte : la valeur revient sur l'ancienne. Modifiées des deux côtés, ou ancienne supprimée depuis : les deux restent. Même règle pour les ordres de chaînes. | `ReplaceSourceTest.undoNeverOverwritesWhatChangedSince` |
| P0-03 | Journal complet (clés créées, valeurs copiées, ordres avant et après) écrit avant la moindre modification. Journaux d'avant la dev.15 : récupération prudente, une valeur ne va que dans une case vide. | `ReplaceSourceTest.aKillAtEachStepIsRecoveredWithoutLoss` (appli tuée à chacune des 4 étapes), `anOldJournalIsRecoveredWithoutOverwriting` |
| P1-01 | Effacement des boîtes d'envoi vérifié : en cas d'échec, corps et identifiant restent et sont renvoyés (reconnus par le serveur). `hasMeasures` voit les trois boîtes et les fonctions en attente. | `PingKeepTest.aFailedClearKeepsTheSameBody` |
| P1-02 | Saccades de moins d'une minute gardées avec leurs secondes. Jour en UTC, aligné sur le jour renvoyé par le serveur (et, pour un doublon, sur le jour d'origine). | `PingKeepTest.stallsUnderAMinuteAreKept`, `aPingCrossingMidnightIsCountedOnce` ; `tools/test-ping-save.mjs` |
| P1-03 | Version inconnue toujours en canal dev (appli et serveur). Lot sans date daté au premier passage, abandonné 14 jours après. Appli 4.16 : son banc d'essai manuel reçoit 200 / 400 comme avant ; 422 est réservé aux lots automatiques, que la 4.16 n'envoie pas. | `BenchAutoTest.unknownVersionIsDevAndUndatedLotsExpire` ; `tools/test-ping-save.mjs` |
| P1-04 | Séances de lecture reconnues à la source, dans ExoEngine et VlcEngine : chaque play() a son propre écouteur, gardé par tous les rappels et surveillances ; la lecture suivante ou l'arrêt du moteur le ferme. Plus de barrière temporelle : une erreur immédiate de la nouvelle lecture passe toujours. | `EndOfVideoTest.sessionsAreRecognisedAtTheSource`, `aHeldEngineIsSilentUntilResumed` |
| P1-05 | Accès à Internet vérifié par Android (`VALIDATED`) ; fin jamais admise sur une panne du fournisseur (refus, connexions épuisées, HTTP 5xx, délai dépassé). | `EndOfVideoTest.noFalseEndDuringAnOutage` |

B05 et B07 non modifiés (hors le classement des versions inconnues, demandé par P1-03).

Tests automatiques : 617, tous réussis (machine de build et GitHub Actions). Site : commit [`cdce1ce`](https://github.com/Julhid/muvixa-web/commit/cdce1ce).

Version précédente : [4.17-dev.15](../4.17-dev.15/README.md).
