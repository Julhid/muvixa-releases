# MUVIXA Test 4.18-dev.5 — accueil plus tôt, actualisations plus légères

Cinquième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test 4.18-dev.5 si tu l'as. Rien ne change sur le canal Dev (4.17-rc8), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`d715dbf`](https://github.com/Julhid/muvixa-app/commit/d715dbf) (branche `feature/4.18`). Code de version 4405.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.5-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.5/test/MUVIXA-Test-4.18-dev.5-arm64-v8a.apk) | 29,7 Mo | `300f1bddbbeab609d30605e2475159730a4a251002fb8d9bcf248bcadd6d241a` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.5-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.5/test/MUVIXA-Test-4.18-dev.5-armeabi-v7a.apk) | 28,5 Mo | `c64eddf866a37e627642a3e4236a9f233c7fec5c66433caca23793f989893f66` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.5-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.5-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.5-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4405' versionName='4.18-dev.5-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA).

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.4 (ouverture plus rapide, zapping en rafale, langues, Quitter), plus :

| Nouveauté | Ce qui change |
|---|---|
| **Accueil plus tôt après une actualisation** | Quand les films et séries doivent être rangés à nouveau au lancement (liste actualisée ou importée), l'accueil s'affiche d'abord avec les chaînes ; les rangées de films se remplissent juste après. Banc d'essai (moitié du catalogue d'une Freebox Pop) : attente avant l'accueil dans ce cas **2,6 s → 1,5 s**. |
| **Actualisations plus légères** | Après l'actualisation d'une source, seuls ses films et séries (et leurs doublons dans les autres sources) sont rangés de nouveau, plus toute la base. Le gain dépend de la taille de la source : environ un tiers de temps en moins sur la plus grosse source du banc, bien plus sur les petites. |

Les chiffres du banc viennent de la machine de test : sur ta box, le détail est dans le rapport de diagnostic (lignes « DÉMARRAGE », dont la nouvelle « Films et séries rangés après l'accueil », et « Fluidité »). Envoie un rapport après deux ou trois ouvertures, et un autre après une actualisation.

Tests automatiques : 743, tous réussis sur la machine de build (le banc du démarrage se lance à part).
