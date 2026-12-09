# MUVIXA 4.17-dev.14 — canal Dev (essais)

Version d'essai de **stabilisation**, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4313, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).
Construite depuis le commit [`7729f9d`](https://github.com/Julhid/muvixa-app/commit/7729f9d) (branche `feature/4.17-smart-sources`). Les commits suivants ne changent pas cet APK : correctif d'un test Chromecast (tests seulement) et passage au code 4314 pour la version suivante.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.14-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.14/MUVIXA-4.17-dev.14-arm64-v8a.apk) | 31,1 Mo | `41e99a59c2866958d4275e3ebd5e018da35973167bbee97636dc1ca41447e834` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.14-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.14/MUVIXA-4.17-dev.14-armeabi-v7a.apk) | 29,8 Mo | `83454dba1b43482f6941fbe84fbd5ba7776ed6126947c05eb1a9c36e0e2d0d1d` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.14-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.14/test/MUVIXA-Test-4.17-dev.14-arm64-v8a.apk) | `c0a202051c915756e56b3053a48859622cf9e620feaf48805086576adaa24f63` |
| 32 bits | [MUVIXA-Test-4.17-dev.14-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.14/test/MUVIXA-Test-4.17-dev.14-armeabi-v7a.apk) | `02d515c531508f341b199add59396687cfadab170c9ee973712c0d3323a27662` |

## Nouveautés par rapport à 4.17-dev.13

- **Mesures** : un envoi sans confirmation du serveur est gardé sur l'appareil avec son identifiant et renvoyé tel quel ; le serveur le reconnaît et ne le compte qu'une fois. Une limite ou une écriture impossible côté serveur n'efface plus rien.
- **Statistiques anonymes désactivées** : plus aucune mesure n'est collectée sur l'appareil (temps, fonctions utilisées, compteurs de stabilité).
- **Mesures automatiques** : chaque lot garde la version, le canal, l'appareil, la mémoire et la place du moment où il a été formé ; il n'est retiré qu'après une confirmation qui porte son identifiant. Côté serveur, la clé du jour n'est prise que si le lot est réellement enregistré.
- **Remplacement d'abonnement** : la copie de secours du journal sert aussi quand le fichier principal est abîmé ; une annulation interrompue (disque plein) reste proposée et réussit ensuite (testé).
- **Lecture** : une erreur répétée n'est prise pour la fin d'un film ou d'un épisode que dans les 20 dernières secondes (avant : 55 s) ; les événements d'un moteur remplacé (ExoPlayer → VLC) sont ignorés.

Tests automatiques : 591, tous réussis. Version précédente : [4.17-dev.13](../4.17-dev.13/README.md).
