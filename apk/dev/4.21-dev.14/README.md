# MUVIXA Test 4.21-dev.14 — connexion libérée sans appuyer sur Réessayer

Quatorzième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`6bc0d9c`](https://github.com/Julhid/muvixa-app/commit/6bc0d9c) (branche `feature/4.18`). Code de version 4534.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.14-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.14/test/MUVIXA-Test-4.21-dev.14-arm64-v8a.apk) | 29,9 Mo | `01bf65a01f21fa1cee781b4e6733397d611b15d823d4674953b5276b63b9af89` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.14-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.14/test/MUVIXA-Test-4.21-dev.14-armeabi-v7a.apk) | 28,6 Mo | `15e73ac1ab7812bef0a1a3c17a244642b728984b05628050689cecbe2e088d65` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.14-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.14-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.14-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4534' versionName='4.21-dev.14-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.13, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Connexion pas encore libérée : MUVIXA patiente pour toi** | Sur un abonnement à 1 ou 2 connexions, le fournisseur refuse parfois une reprise parce qu'il n'a pas encore libéré la connexion d'avant (jusqu'à 3 minutes sur la Freebox Pop). MUVIXA réessaie maintenant toute seule, de plus en plus espacé (4, 10, 20 puis 30 s), avec un compte à rebours à l'écran, pendant 5 minutes au plus. « Réessayer » ne relance qu'un essai toutes les 5 s, pour ne pas solliciter le fournisseur à chaque appui. |

Tests automatiques : 837 tests, 836 réussis. L'échec restant est un test de comptage de la base des films (déjà instable avant), sans lien avec cette version.
