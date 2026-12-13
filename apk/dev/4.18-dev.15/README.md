# MUVIXA Test 4.18-dev.15 — zapping plus rapide, moins d'images figées, démarrage des grosses listes

Quinzième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16).

Construite depuis le commit [`2c4fc75`](https://github.com/Julhid/muvixa-app/commit/2c4fc75) (branche `feature/4.18`). Code de version 4415.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.15-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.15/test/MUVIXA-Test-4.18-dev.15-arm64-v8a.apk) | 29,8 Mo | `aeefe518d1934965fd27eba3844edf21077df46ce000c53c3ee229799da4c6a1` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.15-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.15/test/MUVIXA-Test-4.18-dev.15-armeabi-v7a.apk) | 28,5 Mo | `b4e99dba7a11c9f2b78068203f32b02872158fbb2e05581f8b6f60a089a23e42` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.15-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.15-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.15-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4415' versionName='4.18-dev.15-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.14, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Retour plus rapide sur une chaîne récente** | La plupart des fournisseurs renvoient chaque chaîne vers un autre serveur, ce qui coûte environ une demi-seconde. MUVIXA retient ce serveur 2 minutes : revenir sur une chaîne que tu viens de regarder (chaîne précédente, allers-retours) va directement au bon serveur. S'il refuse, MUVIXA repasse par le fournisseur comme avant. Aucune demande n'est faite d'avance, même avec un abonnement à une seule connexion. La ligne Zapping des rapports dit combien de fois ça a servi. |
| **Moins d'images figées (Fire TV, Freebox Pop)** | Quand le son continue mais que l'image s'arrête, et qu'une autre chaîne a déjà figé sur la même box dans la semaine, MUVIXA réagit en 4 s au lieu de 6 et passe tout de suite sur VLC au lieu de réessayer. À la troisième chaîne en 7 jours, tout le direct s'ouvre avec VLC sur cette box. |
| **Démarrage des très grosses listes** | Avec des centaines de milliers de chaînes, la plus longue étape du rangement attend maintenant que l'accueil soit affiché. Si le rangement dépasse 10 s, le journal dit quelle étape a pris le temps. |

Tests automatiques : 762, tous réussis sur la machine de build (le banc du démarrage se lance à part).
