# MUVIXA 4.17-dev.18 — canal Dev (essais)

Version de **stabilisation uniquement** (aucune nouvelle fonction), **pas publiée sur Google Play**, et **pas une RC1**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4317. Construite depuis le commit [`4e2d471`](https://github.com/Julhid/muvixa-app/commit/4e2d471) (branche `feature/4.17-smart-sources`), le même que celui testé par GitHub Actions ([passage 48252605031](https://github.com/Julhid/muvixa-app/actions/runs/48252605031)).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.18-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.18/MUVIXA-4.17-dev.18-arm64-v8a.apk) | 31,1 Mo | `0786bbbbb43eb1b44f4fa5e8dbad7224d509e8f15142498f5e0c9f4e8c8ac34c` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.18-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.18/MUVIXA-4.17-dev.18-armeabi-v7a.apk) | 29,8 Mo | `c49ca62dd763a2873c83c742868009acdeb9bde3cc832adf473cdcc517ce13c6` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.18-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.18/test/MUVIXA-Test-4.17-dev.18-arm64-v8a.apk) | `2e539d573f41b26056198e71a71757d521fa22bfc54e30ec58d0a06e2915bcf4` |
| 32 bits | [MUVIXA-Test-4.17-dev.18-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.18/test/MUVIXA-Test-4.17-dev.18-armeabi-v7a.apk) | `38eeec188b896ae91038104a635a6225bb54659016442323d17b526f7db93061` |

## Vérifier les APK soi-même

Les APK distribués sont construits sur la machine de build (clé de signature hors du dépôt), pas tirés de GitHub Actions : la CI compile et teste le même commit avec sa propre copie de la clé, ses APK ne sont donc pas les mêmes fichiers. Pour vérifier un APK téléchargé :

```
sha256sum MUVIXA-4.17-dev.18-arm64-v8a.apk          # doit donner l'empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-dev.18-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-dev.18-arm64-v8a.apk  # alignement 16 Ko (Android 15+)
aapt2 dump badging MUVIXA-4.17-dev.18-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4317' versionName='4.17-dev.18'
```

Résultat sur les 4 APK publiés : signature vérifiée (certificat ci-dessus, le même que toutes les versions de MUVIXA), alignement correct, paquet et version conformes (`app.muvixa.player.test`, `4.17-dev.18-test` pour la version Test).
L'envoi des artefacts GitHub Actions échouait (stockage du compte plein) : cette étape ne bloque plus le workflow, les tests et les builds restent obligatoires.

## Corrections de l'audit de la dev.17

| Réf. | Correction | Vérifiée par |
|---|---|---|
| P0-01 | Consentement **fermé par défaut** : rien n'est collecté ni envoyé avant `Consent.load()`, appelé au chargement juste après la lecture des réglages. Réglage coupé au démarrage, ou purge restée à faire : purge avant tout (couvre l'échec d'écriture de la désactivation suivi d'un arrêt). Désactivation sans écriture disque ni verrou sur le fil appelant : la génération en mémoire fait foi et la purge l'écrit sur son propre fil. Chaque purge est liée à sa génération : seule celle de la dernière désactivation rouvre la collecte. | `PingKeepTest` : `closedUntilLoaded`, `aFailedRevokeWriteIsRecoveredAtRestart` (redémarrage simulé), `anOlderPurgeNeverReopensANewerOne` (désactivations successives, purge ralentie), `revokingNeverWaitsForTheLockOrTheDisk`, `aFailedPurgeStopsEverySendUntilItSucceeds` |
| P0-03 | Origine pas démontrée (remplacement coupé avant que les clés copiées soient notées) : **rien n'est retiré ni déplacé**, même une valeur identique à la copie prévue ; ordres de chaînes pareil. Les clés réellement copiées sont notées au journal **avant** tout enregistrement de ces données : une donnée modifiée sur le disque a toujours son origine notée. | `ReplaceSourceTest.anIdenticalIndependentValueIsKeptAfterAKill` (valeur identique créée à part, coupure aux étapes 5 et 2, relecture depuis les fichiers), `aRealRestartFromDiskRecoversEveryInterruption` (5 étapes + 4 fichiers) |
| P1-01 | Abandon d'un signal retenu en mémoire tout de suite (jamais envoyé dans la session) ; marqueur `dropped` écrit et vérifié. S'il ne s'écrit pas, la raison de l'abandon (génération passée, plus de 30 jours) reste vraie au redémarrage : le corps est de nouveau abandonné. | `PingKeepTest.anAbandonThatCannotBeWrittenStaysAbandonedAfterRestart`, `aFailedAbandonNeverSendsTheOldBody` |
| P1-02 | `Usage.markReported` renvoie un booléen ; échec : signal gardé, renvoyé (reconnu par le serveur), puis noté. | `PingKeepTest.featuresNotWrittenKeepTheSignal` |
| P1-04 | Toutes les surveillances liées à leur séance : ExoPlayer (son refusé par la sortie audio et changement de réglage audio, image sans son, image figée, écran noir, sous-titres différés, cadence d'image) et VLC (son). `EngineGuard.hold` bloque tous les événements, `resume` les rouvre avant la lecture suivante. | `EndOfVideoTest.aHeldEngineIsSilentUntilResumed`, `vlcEventsOfAPastSessionHaveNoEffect`. Chemin ExoPlayer complet à vérifier sur appareil (ExoPlayer ne s'exécute pas sous Robolectric ici). |

Tests automatiques : 637, tous réussis (machine de build et GitHub Actions). Site inchangé depuis [`07c3f4e`](https://github.com/Julhid/muvixa-web/commit/07c3f4e).

Version précédente : [4.17-dev.17](../4.17-dev.17/README.md).
