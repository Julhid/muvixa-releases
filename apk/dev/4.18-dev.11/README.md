# MUVIXA Test 4.18-dev.11 — partages réseau (SMB, FTP)

Onzième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test 4.18-dev.11 si tu l'as. Rien ne change sur le canal Dev (4.17-rc8), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`e64776a`](https://github.com/Julhid/muvixa-app/commit/e64776a) (branche `feature/4.18`). Code de version 4411.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.11-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.11/test/MUVIXA-Test-4.18-dev.11-arm64-v8a.apk) | 29,7 Mo | `a06fe825f3b940d77995448902c94d2778225aea289efba0aa963e3e5d363d1d` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.11-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.11/test/MUVIXA-Test-4.18-dev.11-armeabi-v7a.apk) | 28,5 Mo | `d84b839727f798457e7b7ae0d43d9ff9d53d116b9a86edb33d547cfeabb8f870` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.11-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.11-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.11-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4411' versionName='4.18-dev.11-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA).

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.10 (moins de gels sur le direct, connexion des chaînes mesurée, lecteur gardé au zapping), plus :

| Nouveauté | Ce qui change |
|---|---|
| **Partages réseau (SMB, FTP)** | Plus › Partages réseau : ajoute le dossier partagé de ton NAS, de ta box ou de ton PC (SMB 2/3 ou FTP), parcours les dossiers et lance une vidéo ; la suivante du dossier enchaîne. Le mot de passe reste chiffré sur l'appareil, jamais synchronisé. Appui long sur un partage pour le modifier ou le supprimer. |
| **Objectifs** | Sans aucun plantage mais avec trop peu d'ouvertures pour le prouver, la stabilité est indiquée sans être comptée comme atteinte. |

Pour aider : ajoute un partage, lis une ou deux vidéos (dont une avec des accents ou des espaces dans le nom), et dis-moi ce qui coince, en joignant un rapport (Plus › Aide et MUVIXA › Envoyer un rapport).

Tests automatiques : 753, tous réussis sur la machine de build (le banc du démarrage se lance à part).
