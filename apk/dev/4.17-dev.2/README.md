# MUVIXA 4.17-dev.2 — canal Dev (essais)

Version d'essai, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4301, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

## Appli normale (remplace MUVIXA, garde tes données)

| Appareil | Fichier | SHA-256 |
|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.2-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.2/MUVIXA-4.17-dev.2-arm64-v8a.apk) | `e7ee612716ec7400e9d4c0b5c9588c0eaaa2071db39fbe4ae2d275a80d58f638` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.2-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.2/MUVIXA-4.17-dev.2-armeabi-v7a.apk) | `38ebf9e736b68c4e799cca38b9e054ca2abd7b7a4f8ffcafbdee76d835f460b0` |

## Version Test (s'installe à côté de MUVIXA, ne touche à rien)

Appli séparée « MUVIXA Test » (`app.muvixa.player.test`, icône TEST) : sources et réglages à ajouter (ou à reprendre avec le code de synchronisation), pas de mise à jour intégrée, connexion Google Drive / OneDrive possiblement refusée.

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.2-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.2/test/MUVIXA-Test-4.17-dev.2-arm64-v8a.apk) | `aa3ff67a3b0a1a9431a7f3f5ee0d06b61fb1b68c3360c61445a55aacf591a73c` |
| 32 bits | [MUVIXA-Test-4.17-dev.2-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.2/test/MUVIXA-Test-4.17-dev.2-armeabi-v7a.apk) | `0839a7a6417a2e0b61689f076498ab606f980b64fcded4d4137dd996a3bed60b` |

## Nouveautés par rapport à 4.17-dev.1

- Catégories à importer choisies depuis Mon espace : plusieurs sources de milliers de catégories gérées équitablement, une source trop grande est signalée au lieu de disparaître.
- Un changement fait sur l'appareil n'est plus écrasé par une demande plus ancienne du site.
- Si la source est en cours d'actualisation ou si tu regardes quelque chose, la demande attend la fin puis s'applique.
- « Appliquée » n'est affiché qu'après vérification de ce qui est vraiment enregistré sur l'appareil.
- Demandes en attente gardées 7 jours, annulables depuis le site.

Le nouveau panneau de Mon espace n'est pas encore en ligne : le site actuel continue de fonctionner avec cette version.

