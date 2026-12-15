# MUVIXA Test 4.21-dev.11 — Google Drive, OneDrive et audiodescription

Onzième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`a813f60`](https://github.com/Julhid/muvixa-app/commit/a813f60) (branche `feature/4.18`). Code de version 4531.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.11-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.11/test/MUVIXA-Test-4.21-dev.11-arm64-v8a.apk) | 29,8 Mo | `a2fde38c5625b45c28fb7f21042e77bbbbe7117d13d2f616902ac83c96062179` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.11-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.11/test/MUVIXA-Test-4.21-dev.11-armeabi-v7a.apk) | 28,6 Mo | `9817c1936e8eee1b2b185cb2aeb46102d13c5f28faf2a1b8f2009dbc3485a8cf` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.11-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.11-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.11-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4531' versionName='4.21-dev.11-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.10, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Enregistrements dans Google Drive et OneDrive** | Avec l'option « Enregistrement cloud », tu peux relier ton Google Drive ou ton OneDrive : MUVIXA affiche un code court, à saisir sur google.com/device ou microsoft.com/devicelogin depuis ton téléphone. MUVIXA ne voit que ses propres fichiers (Google Drive) ou le dossier Applications/MUVIXA (OneDrive). |
| **Plus d'audiodescription par surprise** | Une version en audiodescription (« (AD) », « [AD] », « Audiodescription »…) n'est plus choisie d'office ni prise en secours quand le direct coupe, tant qu'une version normale existe. |

Tests automatiques : 831 tests, tous réussis.
