# MUVIXA Test 4.22.3 — vidéos des partages FTP avec accents

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.3.

La 4.22.3 contient toute la [4.22.2](../4.22.2/README.md) (et donc toute la 4.22 et la 4.21), plus la correction ci-dessous.

Construite depuis le commit [`ffef22d`](https://github.com/Julhid/muvixa-app/commit/ffef22d) (branche `feature/4.22`). Code de version 4549.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.3-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.3/test/MUVIXA-Test-4.22.3-arm64-v8a.apk) | 30,0 Mo | `219b702069459dd1a9a3b9ae0631395c6a2c20b17953674ca8d83d09de544c60` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.3-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.3/test/MUVIXA-Test-4.22.3-armeabi-v7a.apk) | 28,8 Mo | `26edf83d66b4aadedc0cbb0d34d32e5a29e529c7d2c002607fb80a8850375269` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.3-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.3-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.3-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4549' versionName='4.22.3-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.2

| Correction | Ce qui change |
|---|---|
| **Partages FTP : dossiers et fichiers avec accents** | Les vidéos d'un partage FTP sont maintenant lues par MUVIXA elle-même, puis passées au lecteur sur l'appareil. Avant, sur beaucoup de NAS et de box, aucune vidéo ne se lançait dès qu'un dossier ou un nom avait un accent (« Séries », « garde à vue »…) : le lecteur répondait « fichier introuvable » alors que le dossier s'affichait bien. Avancer et reculer dans la vidéo fonctionne toujours, et l'identifiant et le mot de passe du partage ne sont plus dans l'adresse donnée au lecteur. |

Tests automatiques ciblés (partages réseau, faux serveur FTP avec dossiers accentués et déplacements dans la vidéo) : tous réussis.
