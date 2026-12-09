# MUVIXA 4.17-dev.23 — canal Dev (essais)

Correction **exclusive** du dernier bloquant P0-01 de l'audit de la dev.22 : séparation des décisions de consentement et des mises à jour générales des réglages. Aucune nouvelle fonction, aucun nouveau texte à l'écran. P0-03, P1-01, P1-02 et P1-04 sont clos et n'ont pas été modifiés. **Pas publiée sur Google Play**, **pas une RC1** : à soumettre à un audit limité à ce correctif. La version stable reste la 4.16 (sortie le 11 décembre), non modifiée.
Code de version 4322. Construite depuis le commit [`fd47378`](https://github.com/Julhid/muvixa-app/commit/fd47378) (branche `feature/4.17-smart-sources`), le même que celui testé par GitHub Actions ([passage 48421753943](https://github.com/Julhid/muvixa-app/actions/runs/48421753943)). Site inchangé depuis [`8c1d2b9`](https://github.com/Julhid/muvixa-web/commit/8c1d2b9).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.23-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.23/MUVIXA-4.17-dev.23-arm64-v8a.apk) | 31,1 Mo | `65925302fc9860db3099cc1d9ff0518fa99f68201205dbe8a245a891ef149b36` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.23-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.23/MUVIXA-4.17-dev.23-armeabi-v7a.apk) | 29,8 Mo | `ba30d827b4d08a74a5b945f52c112c723313432b253bda06ff607a6e8e2ea2c0` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.23-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.23/test/MUVIXA-Test-4.17-dev.23-arm64-v8a.apk) | `94311f6020fcfc1a0e542d5e059077fe7ad2cd9bdc187a07d80e80e395612f55` |
| 32 bits | [MUVIXA-Test-4.17-dev.23-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.23/test/MUVIXA-Test-4.17-dev.23-armeabi-v7a.apk) | `3bb3c8db79518aaa60f46f2f25a5d60a75eb3462b018e8ee514fe2059845ed70` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-dev.23-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-dev.23-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-dev.23-arm64-v8a.apk
aapt2 dump badging MUVIXA-4.17-dev.23-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4322' versionName='4.17-dev.23'
```

Résultat sur les 4 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet et version conformes (`app.muvixa.player.test`, `4.17-dev.23-test` pour la version Test). Les APK distribués sont construits sur la machine de build ; la CI compile et teste le même commit avec sa propre copie de la clé (fichiers différents, même code).

## Correction de l'audit de la dev.22 (P0-01)

| Point | Correction | Vérifié par (tests déterministes) |
|---|---|---|
| Séparer les décisions explicites des mises à jour générales | `Repo.updateSettings` ne change **plus jamais** les statistiques anonymes. Une seule voie de décision : `Repo.setAnonymousStats(on)`, appelée par l'interrupteur de l'écran et par la commande « anonymousStats » envoyée depuis l'espace client. Elle passe d'abord par le consentement (fermeture immédiate, sans verrou de Repo ni attente disque), puis enregistre la valeur et le numéro de la décision dans le réglage ; une décision plus ancienne n'écrase jamais une plus récente. | `PingKeepTest.unrelatedSettingsChangesKeepTheConsentAndItsNumber` |
| Ancienne copie ≠ réactivation involontaire | Quelle que soit la copie passée à `updateSettings` (copie lue plus tôt, sauvegarde importée, autre appareil), `anonymousStats` et `statsDecision` restent ceux du consentement courant. | `aStaleSettingsCopyNeverReenablesStats` : copie lue statistiques **activées**, désactivation durable, puis copie appliquée avec un autre réglage modifié → réglage modifié appliqué, statistiques toujours coupées, même numéro, aucune nouvelle décision, aucune collecte ni aucun envoi ; idem après redémarrage depuis les fichiers. Ce test échoue sur la dev.22. |
| Scénario inverse | Une ancienne copie (statistiques coupées) n'annule pas une réactivation volontaire. | `aStaleSettingsCopyNeverCancelsAVoluntaryReenable` : réactivation gardée avec son numéro, après redémarrage aussi ; envois repris. |
| Consentement et numéro conservés | Modifications sans rapport (réglage normal, copie portant une autre valeur et un autre numéro) : consentement et numéro inchangés, aucune décision créée ; seule une décision explicite les change. | `unrelatedSettingsChangesKeepTheConsentAndItsNumber` |

Les tests existants qui changeaient les statistiques par `updateSettings` passent désormais par `setAnonymousStats` (même scénario, appel de la nouvelle voie unique). Tests automatiques : 680 (677 + 3 nouveaux), tous réussis (machine de build et GitHub Actions).

**Conséquence assumée** : importer une sauvegarde d'un autre appareil ne change plus le choix des statistiques de cet appareil (le consentement est propre à chaque appareil).

**Limites connues** (inchangées) : décision sur les statistiques sans aucune trace durable avant un arrêt brutal (non retrouvée, jamais présentée comme enregistrée) ; écriture du journal d'un remplacement sous le verrou des données ; signal en attente sans date abandonné.

Version précédente : [4.17-dev.22](../4.17-dev.22/README.md).
