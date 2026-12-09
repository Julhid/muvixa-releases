# MUVIXA 4.17-dev.19 — canal Dev (essais)

Version de **stabilisation uniquement** (aucune nouvelle fonction ; seul ajout visible : une ligne d'état sous « Statistiques anonymes » qui dit si la désactivation est bien enregistrée), **pas publiée sur Google Play**, et **pas une RC1**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4318. Construite depuis le commit [`6d006e7`](https://github.com/Julhid/muvixa-app/commit/6d006e7) (branche `feature/4.17-smart-sources`), le même que celui testé par GitHub Actions ([passage 48311445616](https://github.com/Julhid/muvixa-app/actions/runs/48311445616)). Le premier passage sur [`80a268e`](https://github.com/Julhid/muvixa-app/actions/runs/48307029996) avait échoué sur un test de coupure instable (une sauvegarde lancée avant la coupure simulée pouvait encore écrire, ce qu'un vrai arrêt empêche) ; corrigé dans `6d006e7`, APK reconstruits depuis ce commit.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.19-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.19/MUVIXA-4.17-dev.19-arm64-v8a.apk) | 31,1 Mo | `8bd68aa76702b5913ba251b071de5c834a832ae4daf2ae3c3192a6b513d434e8` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.19-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.19/MUVIXA-4.17-dev.19-armeabi-v7a.apk) | 29,8 Mo | `0b67e2812158f65321472165888f4662fb8cd771d75f43aa8673d6b5734d4532` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.19-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.19/test/MUVIXA-Test-4.17-dev.19-arm64-v8a.apk) | `5fcdb111192932a9129fbef188ef34860ea275753dfd59324f5755d5ad379308` |
| 32 bits | [MUVIXA-Test-4.17-dev.19-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.19/test/MUVIXA-Test-4.17-dev.19-armeabi-v7a.apk) | `30a5db19248994f18c90f496bb4e72492c2eed7225cc612d66736be965e0b1de` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-dev.19-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-dev.19-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-dev.19-arm64-v8a.apk
aapt2 dump badging MUVIXA-4.17-dev.19-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4318' versionName='4.17-dev.19'
```

Résultat sur les 4 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet et version conformes (`app.muvixa.player.test`, `4.17-dev.19-test` pour la version Test). Les APK distribués sont construits sur la machine de build ; la CI compile et teste le même commit avec sa propre copie de la clé (fichiers différents, même code).

## Corrections de l'audit de la dev.18

| Réf. | Correction | Vérifiée par (tests déterministes : verrous et points d'arrêt, pas de délais) |
|---|---|---|
| P0-01 | **Envoi** : contrôle, enregistrement de l'appel annulable, puis **second contrôle**. Une désactivation tombée entre les deux est vue soit par l'envoi, soit par la désactivation (appel déjà enregistré, donc coupé). **Désactivation** : purge demandée puis génération avancée (fermé d'abord), en mémoire seulement — aucun disque ni verrou sur le fil principal. **Purges** : réouverture par comparaison-échange sur « purge en cours = la mienne » ; une ancienne purge ne rouvre jamais une plus récente. **Durabilité** : la purge écrit d'abord le marqueur « statistiques coupées » (avec la génération) ; au démarrage il l'emporte sur settings.json (écrit en différé) : réglage remis à « coupé », purge reprise. Une réactivation n'ouvre la collecte qu'une fois enregistrée. L'écran affiche « Désactivation en cours d'enregistrement… » ou « n'a pas pu être enregistrée » tant que ce n'est pas fait. | `PingKeepTest.aRevokeBetweenCheckAndCallSendsNothing`, `ConsentBenchTest.aRevokeBetweenCheckAndCallSendsNoBatch`, `anOlderPurgeNeverReopensANewerOne` (nouvelle désactivation entre la fin des effacements et la réouverture), `aSavedRevokeWinsOverLostSettings`, `aFailedRevokeWriteIsRecoveredAtRestart`, `anUnsavedReenableStaysOffAfterRestart` (redémarrages depuis les vrais fichiers : settings.json relu, rien de la mémoire gardé), `revokingNeverWaitsForTheLockOrTheDisk` |
| P0-03 | **Transaction** : changements en mémoire (favoris, noms, positions, guides, ordres, **décalages du guide**) et journal complété (clés réellement copiées) sous le verrou de **toutes** les écritures de fichiers. Aucune sauvegarde, lancée d'ici ou d'ailleurs, ne peut enregistrer ces changements avant que leur origine soit notée. Les décalages du guide sont appliqués dans cette transaction : « applied » est exactement ce qui a été fait. | `ReplaceSourceTest.aShiftCreatedDuringTheJournalIsNeverClaimed` (identique et différent), `aConcurrentSaveWaitsForTheJournal` (sauvegarde concurrente bloquée puis relecture des fichiers et annulation exacte), `aRealRestartFromDiskRecoversEveryInterruption` (5 étapes + 4 fichiers), `anIdenticalIndependentValueIsKeptAfterAKill` |
| P1-01 | **Abandon définitif, indépendant de sa raison** : identifiant retenu en mémoire, inscrit dans un registre à part (`abandoned`), et marqueur sur le corps ; il suffit qu'une de ces écritures réussisse. Aucune ne réussit : plus aucun signal dans la session. **Heure jamais en arrière** pour juger l'âge d'un signal (plus grande heure vue, enregistrée). | `PingKeepTest.anAbandonIsFinalDespiteAFailedMarkerAndAClockSetBack`, `noTraceOfAbandonMeansNothingAmbiguousIsSent`, `anUnsavedGenerationNeverRevivesAnOldSignal`, `eachFailingOutboxKeepsTheBody` |

P1-02 et P1-04 clôturés à l'audit de la dev.18 : non retouchés. Tests automatiques : 646, tous réussis (machine de build et GitHub Actions). Site inchangé depuis [`07c3f4e`](https://github.com/Julhid/muvixa-web/commit/07c3f4e).

Version précédente : [4.17-dev.18](../4.17-dev.18/README.md).
