# MUVIXA Test 4.22.4 — dossiers ajoutés aux partages

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.5.

La 4.22.4 contient toute la [4.22.3](../4.22.3/README.md) (et donc toute la 4.22 et la 4.21, dont la lecture des partages FTP avec accents), plus la nouveauté ci-dessous.

Construite depuis le commit [`14aa815`](https://github.com/Julhid/muvixa-app/commit/14aa815) (branche `feature/4.22`). Code de version 4550.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.4-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.4/test/MUVIXA-Test-4.22.4-arm64-v8a.apk) | 30,0 Mo | `4055fa88b20d722a7258dd45d7493c63152722c75a1868dad9a3cd6c8776b32d` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.4-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.4/test/MUVIXA-Test-4.22.4-armeabi-v7a.apk) | 28,8 Mo | `3324b289181e9b217e9c57723c8a4167e01c408f4bea45ffe9927e793c3bfc2e` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.4-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.4-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.4-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4550' versionName='4.22.4-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.3

| Nouveauté | Ce qui change |
|---|---|
| **« Ajouter ce dossier aux partages »** | Dans un dossier d'un partage réseau (SMB ou FTP), un bouton l'ajoute à la liste des partages, sous son nom : « Films », « Séries »… s'ouvrent ensuite directement, sans reparcourir l'arborescence. Même serveur et mêmes identifiants que le partage d'origine ; rien ne change sur le serveur. Un appui long sur le partage permet de le renommer ou de le supprimer. Idée de LastofTheName sur le forum. |

Tests automatiques ciblés (partages réseau, relais FTP, traductions) : tous réussis.
