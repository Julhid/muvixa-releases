# MUVIXA 4.17-dev.22 — canal Dev (essais)

Correction des deux bloquants résiduels de l'audit de la dev.21 (P0-01, P0-03). **Stabilisation uniquement** : aucune nouvelle fonction, aucun nouveau texte à l'écran. **Pas publiée sur Google Play**, **pas une RC1** : à soumettre à un nouvel audit avant toute décision. P1-01, P1-02 et P1-04 sont clos et n'ont pas été modifiés. La version stable reste la 4.16 (sortie le 11 décembre), non modifiée.
Code de version 4321. Construite depuis le commit [`47461c5`](https://github.com/Julhid/muvixa-app/commit/47461c5) (branche `feature/4.17-smart-sources`), le même que celui testé par GitHub Actions ([passage 48411755525](https://github.com/Julhid/muvixa-app/actions/runs/48411755525)). Site inchangé depuis [`8c1d2b9`](https://github.com/Julhid/muvixa-web/commit/8c1d2b9).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.22-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.22/MUVIXA-4.17-dev.22-arm64-v8a.apk) | 31,1 Mo | `719f41523954d434b057fd01fdd20242f8e8c62dd53fb258f9a9b7853686bc76` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.22-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.22/MUVIXA-4.17-dev.22-armeabi-v7a.apk) | 29,8 Mo | `62a52028a7c44bd9b1aa2748e269715e9eeedde2d682b0c23fa32a7b9b324817` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.22-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.22/test/MUVIXA-Test-4.17-dev.22-arm64-v8a.apk) | `3cd3f1a58a5f1dbb16a7b3c2fb8d6b5f024e4b11274f74cb25b5973fe3a82820` |
| 32 bits | [MUVIXA-Test-4.17-dev.22-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.22/test/MUVIXA-Test-4.17-dev.22-armeabi-v7a.apk) | `bf31890fe24f51dea1b82dde7703f59a60f18701d40b7ed3e3bc43f189fbcdaa` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-dev.22-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-dev.22-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-dev.22-arm64-v8a.apk
aapt2 dump badging MUVIXA-4.17-dev.22-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4321' versionName='4.17-dev.22'
```

Résultat sur les 4 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet et version conformes (`app.muvixa.player.test`, `4.17-dev.22-test` pour la version Test). Les APK distribués sont construits sur la machine de build ; la CI compile et teste le même commit avec sa propre copie de la clé (fichiers différents, même code).

## Corrections de l'audit de la dev.21

| Réf. | Correction | Vérifiée par (tests déterministes : verrous, barrières, points d'arrêt, injections d'erreurs ; aucun délai fixe) |
|---|---|---|
| P0-01.1 | **Source de vérité unique** : un seul instantané immuable (dernier choix, numéro, purge en cours, échecs, réactivation enregistrée), remplacé d'un bloc sous un verrou court. La collecte (`allowed()`) et l'état affiché sont calculés à partir du **même** instantané ; aucun des deux ne lit plus le réglage. | `PingKeepTest.screenAndCollectionAgreeOnEveryRealTransition` (transitions réelles via `Repo.updateSettings`, y compris purge ratée, écriture ratée et décisions rapprochées : pour chaque instantané publié, « activé » ⇔ collecte permise ; les 6 états sont traversés) |
| P0-01.2 | **Réactivation durable retrouvée** : le numéro de décision est aussi enregistré dans les réglages (`statsDecision`, champ interne). Au démarrage, la décision au plus grand numéro trouvée sur le disque (marqueurs `decOff`/`decOn` ou réglage) l'emporte, et le réglage est remis en accord : `decOn` durable + settings.json encore « coupé » → activé. Inversement, un settings.json plus ancien ne contredit jamais une désactivation durable. | `aDurableGrantComesBackDespiteALostSettingsFile` (réactivation durable, settings.json « coupé » avec ou sans numéro, arrêt brutal sans attendre les tâches, récupération, envoi rouvert), `anUnsavedReenableStaysOffAfterRestart` (adapté : marqueurs seuls → coupé ; réglage numéroté plus récent → activé), `aSavedRevokeWinsOverLostSettings` |
| P0-01.3 | **Désactivation sans attendre** : la décision passe d'abord par le consentement, qui ferme la collecte dans l'instantané sans prendre le verrou de Repo ni toucher au disque (`apply()`) ; les réglages sont mis à jour par comparaison-échange, sans verrou. | `aRevokeNeverWaitsForTheRepoLock` (verrou de Repo tenu par le test), `ReplaceSourceTest.aRevokeDuringTheJournalWriteDoesNotWait` (verrou tenu par la transaction du remplacement, juste avant l'écriture du journal complété : collecte fermée sans attendre) |
| P0-01.4 | **Marqueurs de purge** : `purgePending` n'est retiré que par la purge de la dernière désactivation demandée, contrôle et écriture sous le même verrou des écritures ; une réactivation qui refait une purge ratée ne le retire que si aucune décision plus récente n'existe. | `purgeMarkersStayConsistentWithConcurrentDecisions` (désactivation n retenue avant sa réouverture, réactivation n+1 et désactivation n+2 : marqueur de n+2 présent, retiré seulement par sa purge ; `decOff` = n+2) ; tests de la dev.21 conservés (`concurrentDecisionsRunInTheOrderOfTheirNumbers`, `aFailedPurgeThenASavedGrantRecoversAfterACrash`, …) |
| P0-01.5 | **Limite acceptée, inchangée** : une décision sans aucune trace durable avant un arrêt brutal n'est pas retrouvée et n'a jamais été affichée comme enregistrée. | `aCutBeforeAnyWriteOrClearIsNotClaimedRecovered` |
| P0-03.1-2 | **Catégories masquées et épinglées** : appliquées **dans la transaction**, et leur origine notée au moment de la mutation (seules celles réellement ajoutées par le remplacement sont retirées à l'annulation). | `ReplaceSourceTest.independentHiddenAndPinnedCategoriesSurviveUndo` (masquage et épinglage indépendants entre le plan et la mutation, annulation, deux redémarrages) |
| P0-03.3 | **keepFavorites** : la réconciliation n'est appliquée que si favoris et favoris en attente n'ont pas changé depuis leur lecture (mêmes objets) ; sinon elle est recalculée (5 essais, puis reportée au prochain chargement). | `aWaitingFavouriteDroppedDuringReconciliationStaysDropped` (témoin sans abandon, puis abandon pendant le calcul : ni rajouté ni ressuscité) |
| P0-03.4 | **Profil** : changement de profil refusé pendant un remplacement ou son annulation ; le profil est en plus vérifié sous le verrou au moment de la mutation et du retour en arrière. | `aProfileSwitchDuringAReplacementIsRefused` (avant la transaction et pendant qu'elle tient le verrou : refusé, remplacement appliqué au profil du plan, l'autre profil intact) |
| P0-03.5 | **Ordre des sauvegardes** : verrou des fichiers séparé du verrou des données (ordre unique fichiers → données) ; chaque enregistrement de settings.json, profiles.json et epgmap.json écrit la **dernière** valeur, lue au moment d'écrire (après la fin d'une éventuelle transaction). | `aDelayedOlderSettingsSaveNeverOverwritesANewerOne` (ancienne sauvegarde retardée après une plus récente : la dernière valeur reste sur le disque et après relecture) |
| P0-03.6 | **Couverture d'annulation rétablie** dans `editsOnRemappedIdsDuringTheMutationAreKept` : 9 modifications sur les identifiants réellement remappés, puis remplacement, deux redémarrages, **annulation**, deux redémarrages. | ce test |
| P0-03.7 | **Sections critiques et ordre des verrous** : le fil de l'écran ne prend que le verrou des données (sections courtes, sans disque) ou aucun (réglages, consentement). Le seul disque sous le verrou des données est l'écriture du journal complété d'un remplacement (un petit fichier, une fois, pendant l'assistant), nécessaire pour que changements et origine soient enregistrés ensemble. Les enregistrements de fichiers ne bloquent plus l'écran. Ordre des verrous : fichiers → données ; consentement : verrou court seul. | `noDeadlockUnderConcurrentMutationsSavesAndDecisions` (16 fils pendant la transaction : mutations, enregistrements, réglages, décisions de statistiques, changement de profil ; tous terminés, aucun interblocage détecté par la JVM), `everyMutationPathWaitsForTheTransactionLock` |

Tests automatiques : 677, tous réussis (machine de build et GitHub Actions), dont 10 nouveaux ; tous les tests précédents conservés.

**Limites connues** : (1) décision sur les statistiques sans aucune trace durable avant un arrêt brutal : non retrouvée, jamais présentée comme enregistrée ; (2) pendant l'assistant de remplacement, une modification faite au même instant attend l'écriture du journal complété (un petit fichier) ; (3) signal en attente sans date (versions d'avant la dev.18) : abandonné (dev.21).

Version précédente : [4.17-dev.21](../4.17-dev.21/README.md).
