# MUVIXA Test 4.22.66 — le Sport Center s'étoffe, tes favoris mieux protégés à la synchronisation

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Elle contient toute la [4.22.65](../4.22.65/README.md), plus les changements ci-dessous.

Construite depuis le commit [`2dba6c7a`](https://github.com/Julhid/muvixa-app/commit/2dba6c7a) (branche `feature/4.22`). Code de version 4612.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.66-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.66/test/MUVIXA-Test-4.22.66-arm64-v8a.apk) | 32,2 Mo | `0b54f42c7f62c04aa7e64154ca69a629c20ea5d5a6c2e9010a66fa259b4f415a` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.66-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.66/test/MUVIXA-Test-4.22.66-armeabi-v7a.apk) | 30,9 Mo | `2a0b0b7e2b29d2453adbd41dc90f4e033746e26dcfd3aab5695efb101871359d` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Ce qui change depuis la 4.22.65

| Changement | Ce qui change |
|---|---|
| **Sport Center : des fiches** | Une fiche par compétition (classement, buteurs, résultats, matchs à venir), par équipe et par match (buts, forme du moment). |
| **Formule 1** | Calendrier séance par séance, pilotes, écuries, dernière course. |
| **Mosaïque au choix** | Tu choisis toi-même les chaînes de la mosaïque du sport, avec les matchs et les scores. |
| **Panneau Sport pendant la lecture** | Les matchs du moment sans quitter la chaîne. Chaînes rangées par pays. |
| **Équipes synchronisées** | Tes équipes suivies et tes corrections de chaînes se retrouvent sur tes autres appareils. |
| **Synchronisation : tes favoris ne peuvent plus être remplacés au premier passage** | Sur un appareil neuf, ajouter un favori avant de saisir son code de synchronisation pouvait remplacer tous les favoris du compte par ce seul favori : la liste la plus récente gagnait en entier. Même chose après une sauvegarde restaurée, défaite par la synchronisation suivante. Quand l'appareil et le compte n'ont pas encore d'état commun, MUVIXA réunit maintenant les deux listes (favoris et « à regarder plus tard »). Ce que tu as retiré exprès reste retiré. Ensuite, rien ne change : un retrait fait sur un appareil arrive toujours sur les autres. |
| **Grandes médiathèques : moins de rangement pour rien** | MUVIXA actualise tes sources à tour de rôle. Chaque actualisation relançait le tri de tous les films et séries, même quand la source n'avait pas changé d'un titre : plus de deux minutes de travail sur une box avec plusieurs gros abonnements, toutes les vingt minutes. L'appli reconnaît maintenant une actualisation qui n'a rien changé et garde son tri. Au moindre changement, elle recalcule comme avant. |

Le journal dit aussi désormais si le tri des films a pu se limiter aux sources actualisées ou s'il a tout repris, et pourquoi : c'est ce qui manquait pour comprendre les rangements les plus longs.

## Ce qui reste à confirmer ou à faire

- **Rien de cette version n'a encore tourné sur un appareil.**
- **Sport** : à essayer d'abord, le panneau Sport sur une box pendant une chaîne, et une équipe suivie sur le téléphone puis visible sur la TV.
- **Synchronisation** : vérifiée par des tests à deux appareils simulés, pas sur de vrais appareils. Un favori retiré depuis une ancienne version de l'appli (qui ne note pas ses retraits) peut revenir une fois, au premier passage d'un appareil sous ton code : on a préféré cela à une perte.
- **Rangement** : on ne sait pas encore quelle part des actualisations est vraiment identique chez toi. À lire dans le journal après quelques heures : « Films et séries inchangés après l'actualisation », et la fin des lignes « Rangement de … ». Le rangement des chaînes du direct (une dizaine de secondes sur une box chargée) repart toujours après chaque actualisation.
- **Accueil** (4.22.65), **blocages à l'ouverture du lecteur** (4.22.64) et **message « Lecture impossible »** (4.22.62) : toujours pas confirmés sur un appareil.
- Toujours ouverts : une image figée avec le son sur certaines chaînes (réparée seule en une dizaine de secondes), les fermetures par Android sur une TV à 1 Go.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.66-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.66-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.66-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4612' versionName='4.22.66-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis, bibliothèques 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 993 tests réussis sur l'ensemble (suite complète relancée sur le code publié), chaque classe de test contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
