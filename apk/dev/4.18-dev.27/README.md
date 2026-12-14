# MUVIXA Test 4.18-dev.27 — choisis où enregistrer : appareil, NAS, FTP ou ton cloud

Vingt-septième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev est en 4.17-rc17.

Construite depuis le commit [`e856b72`](https://github.com/Julhid/muvixa-app/commit/e856b72) (branche `feature/4.18`). Code de version 4427.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.27-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.27/test/MUVIXA-Test-4.18-dev.27-arm64-v8a.apk) | 29,8 Mo | `aabe641e4c22087a05f944881ddf2b046398d3b7861ebb31a3b824d0f6144ede` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.27-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.27/test/MUVIXA-Test-4.18-dev.27-armeabi-v7a.apk) | 28,6 Mo | `09d332d8063a9cdef4d549888fc124ed4c91010d598f65df8a1520084a0965ba` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.27-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.27-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.27-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4427' versionName='4.18-dev.27-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.26, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Où enregistrer** | Dans Enregistrements, une liste « Où enregistrer » : cet appareil, une clé USB ou un dossier, un NAS (partage réseau), un serveur FTP, ou ton cloud (Google Drive, OneDrive, Nextcloud ou kDrive, option Premium). Chaque destination se règle avec son adresse, son identifiant et son mot de passe, chiffrés sur l'appareil. |
| **Serveur FTP** | Nouveau : FTP ou FTPS (connexion chiffrée). L'enregistrement part en direct sur le serveur, sans prendre de place sur la box ; après une coupure réseau, il reprend à la suite du fichier. |
| **Une destination par enregistrement** | Sur un enregistrement programmé, la pastille « → destination » change où il ira (parmi les destinations réglées). |
| **Enregistrements sur NAS réparés** | Depuis la dev.20, un enregistrement vers un NAS ne commençait plus (la place libre y était lue à 0). |
| **Audiodescription** | Quand la piste d'audiodescription est écartée, la piste normale choisie est dans la même langue. |

Tests automatiques : 792 tests, tous réussis.
