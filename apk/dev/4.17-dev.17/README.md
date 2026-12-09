# MUVIXA 4.17-dev.17 — canal Dev (essais)

Version de **stabilisation uniquement** (aucune nouvelle fonction), **pas publiée sur Google Play**, et **pas une RC1**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4316, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).
Construite depuis le commit [`b5b5ce3`](https://github.com/Julhid/muvixa-app/commit/b5b5ce3) (branche `feature/4.17-smart-sources`), le même que celui testé par GitHub Actions ([passage 48241947322](https://github.com/Julhid/muvixa-app/actions/runs/48241947322)).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.17-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.17/MUVIXA-4.17-dev.17-arm64-v8a.apk) | 31,1 Mo | `5c8978fe9a9f7dec5b91aa58a07f83d4a630b27d09f0ee3d3ca8b3da90e2cfdc` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.17-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.17/MUVIXA-4.17-dev.17-armeabi-v7a.apk) | 29,8 Mo | `d1bd526b69817800ee56ad9baa1c0b9e9a4a9134c1886bb7594481ebbd8b2b7d` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.17-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.17/test/MUVIXA-Test-4.17-dev.17-arm64-v8a.apk) | `9590e7e3732024f30a6d803bcb293ebb97b8d5292fbf0baa3180d953748c7093` |
| 32 bits | [MUVIXA-Test-4.17-dev.17-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.17/test/MUVIXA-Test-4.17-dev.17-armeabi-v7a.apk) | `fb590bb2bb5fa2c7036531e37e72e3876a032b2b6fbb29a66d6b88562d856680` |

## Corrections de l'audit de la dev.16

| Réf. | Correction | Vérifiée par |
|---|---|---|
| P0-01 | Consentement commun (`Consent`) au signal et aux mesures automatiques : même génération, même verrou. Dernier contrôle de la génération au moment où l'appel annulable est enregistré, puis à la confirmation. Un lot d'une génération passée n'est ni réécrit ni envoyé. La purge tourne hors du fil principal ; tant qu'elle n'est pas finie, rien n'est collecté ni envoyé, même après une réactivation immédiate. Chaque écriture de la purge est vérifiée : en cas d'échec, plus aucun envoi, reprise au démarrage suivant. Ancien marqueur `statsOffAt` repris comme une désactivation passée. | `ConsentBenchTest` (lot préparé puis désactivation/réactivation puis réécriture ; désactivation/réactivation pendant l'envoi HTTP), `PingKeepTest.aFailedPurgeStopsEverySendUntilItSucceeds`, `theOldStatsOffMarkerIsMigrated` |
| P0-03 | Remplacement appliqué sur les données **courantes** : une copie n'est faite que si la nouvelle clé est toujours libre et que l'ancienne valeur est toujours celle notée au journal. Les clés réellement copiées sont notées au journal final ; à défaut (coupure avant), l'annulation laisse en place toute valeur qui diffère de la copie notée. Journaux d'avant la dev.15 : noms, positions, guides, ordres et chaînes masquées laissés en place (origine indéterminable). | `ReplaceSourceTest.editsDuringTheJournalWriteAreNeverOverwritten`, `aRealRestartFromDiskRecoversEveryInterruption` (appli tuée aux 4 étapes et pendant l'écriture de chacun des 4 fichiers ; tout l'état relu depuis les fichiers, deux fois), `anOldJournalIsRecoveredWithoutOverwriting` |
| P1-01 | `forgetPending` vérifié : si une boîte résiste, le corps est marqué « abandonné », ne part plus, et l'effacement est retenté. | `PingKeepTest.eachFailingOutboxKeepsTheBody` (chacune des 3 boîtes), `aFailedAbandonNeverSendsTheOldBody` |
| P1-02 | Fonctions marquées pour le jour compté par le serveur. Serveur : jour compté et horodatage de l'identifiant tirés du même instant. | `PingKeepTest.featuresAreMarkedForTheServerDay`, `aLostResponseAcrossDaysCountsEachDayOnce` ; `tools/test-ping-save.mjs` (minuit) |
| P1-03 | Même règle dans l'appli et le serveur : version inconnue ou illisible toujours « dev ». Date ajoutée à un ancien lot vérifiée (échec : lot abandonné). Banc manuel 4.16 inchangé. | `BenchAutoTest.channelAndDayKey` (« ? », « unknown », vide, « invalide »), `tools/test-ping-save.mjs` |
| P1-04 | Séance fermée avant de libérer le lecteur. Chaque rappel ExoPlayer vérifie la séance avant tout effet (état du moteur, relance HLS → TS, retour au direct différé). Événements VLC décidés par `vlcAction` : une séance passée n'a aucun effet (ni `playingNotified`, ni `errorKind`). `errorKind` remis à zéro à chaque lecture. `EngineGuard.hold` bloque tous les événements. | `EndOfVideoTest.vlcEventsOfAPastSessionHaveNoEffect`, `sessionsAreRecognisedAtTheSource`, `aHeldEngineIsSilentUntilResumed`. Limite : ExoPlayer ne s'exécute pas sous Robolectric dans ce projet (essai fait : aucun rappel livré), le chemin ExoPlayer complet reste à vérifier sur appareil. |
| P1-05 | Nature de l'erreur tirée des codes (`ErrorKind.ofExo`, codes ExoPlayer et HTTP ; VLC sans cause = inconnue), jamais du message traduit. Fin admise seulement pour une erreur de format ou de décodage ; réseau, fournisseur, cause inconnue : reconnexion, la vraie fin arrive d'elle-même. | `EndOfVideoTest.noFalseEndDuringAnOutage` (vrais codes ExoPlayer, vrais messages affichés) |

Tests automatiques : 629, tous réussis (machine de build et GitHub Actions). Site : commit [`07c3f4e`](https://github.com/Julhid/muvixa-web/commit/07c3f4e).

Version précédente : [4.17-dev.16](../4.17-dev.16/README.md).
