# MUVIXA Test 4.21-dev.1 — image figée de VLC rattrapée, abonnement refusé écarté des secours

Premier aperçu de la 4.21 (suite de la 4.18-dev.27 : la 4.20 est le numéro de la version stable et de Google Play, les aperçus passent donc en 4.21). **Uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà (4.18-dev.x).

Construite depuis le commit [`f9cf726`](https://github.com/Julhid/muvixa-app/commit/f9cf726) (branche `feature/4.18`). Code de version 4521.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.1-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.1/test/MUVIXA-Test-4.21-dev.1-arm64-v8a.apk) | 29,8 Mo | `0de2eaa696ba9f5f265353fbad2badc9112dc5db991cb61dc8a03c65699cfc52` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.1-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.1/test/MUVIXA-Test-4.21-dev.1-armeabi-v7a.apk) | 28,6 Mo | `a0f58bb70387738ddc2a6087e48c1e8bfe77ef127765bf4812237dcc15e8c0f9` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.1-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.1-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.1-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4521' versionName='4.21-dev.1-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.27, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Image figée avec VLC** | Quand l'image reste figée plus de 10 secondes alors que la chaîne continue d'arriver, MUVIXA rouvre la chaîne toute seule et envoie un rapport. |
| **Abonnement refusé** | Un abonnement que le fournisseur déclare bloqué ou expiré (« Banned », « Expired ») n'est plus jamais choisi comme secours d'une autre source. Il revient tout seul dès qu'il se reconnecte. |

Tests automatiques : 793 tests réussis (un test de la base des films, connu pour être capricieux, passe une fois relancé seul).
