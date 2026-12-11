# MUVIXA Test 4.18-dev.3 — mémoire du direct, coupures du serveur, Hors ligne

Troisième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test 4.18-dev.2 si tu l'as. Rien ne change sur le canal Dev (qui reste sur la 4.17-rc6), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`3a5c07f`](https://github.com/Julhid/muvixa-app/commit/3a5c07f) (branche `feature/4.18`). Code de version 4403.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.3-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.3/test/MUVIXA-Test-4.18-dev.3-arm64-v8a.apk) | 29,7 Mo | `dc55a0463c5bbee6e53daeefb827a09881bfd8920c4f151273f4217606cd6d1d` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.3-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.3/test/MUVIXA-Test-4.18-dev.3-armeabi-v7a.apk) | 28,5 Mo | `1af2a445daef0b4ad98f15b241307de0d1a48e7ce29df8ec241bb0a71efb3439` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.3-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.3-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.3-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4403' versionName='4.18-dev.3-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct (pages de 16 Ko), paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA).

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.2, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Mémoire du direct** (option) | dans Sources & réglages, juste sous « Pause du direct » : on peut reculer sur le direct sans avoir mis pause avant. Avec ExoPlayer et les flux .ts, une seule connexion au fournisseur. Taille gardée selon la place libre (512 Mo à 2 Go) ; désactivée d'office. |
| **Serveur qui coupe sans arrêt** | Une source dont le serveur coupe et renvoie des secondes déjà vues est évitée 24 h : les chaînes suivantes s'ouvrent directement chez une autre source qui les a. |
| **Pas d'allers-retours** | Après un changement de version voulu, la lecture ne revient plus toute seule sur la version quittée. |
| **Hors ligne** | Pause, Reprendre et la corbeille à côté de chaque ligne, atteignables à la télécommande ; appui long sur OK pour supprimer ; confirmation avant d'effacer. |
| **Stockage** | Un « .part » resté après un téléchargement fini est proposé au ménage ; le rapport dit à quoi tiennent les plus gros fichiers vidéo. |
| **Téléchargements** | Une coupure en cours de film reprend toute seule là où elle s'était arrêtée. |
| **Contrôle parental** | Un contenu adulte verrouillé ne se lit plus quand il est demandé par un lien, une autre appli ou le téléphone. |
| **À propos** | Indique si c'est la version Google Play ou celle du site. |

Tests automatiques : 733, tous réussis sur la machine de build.
