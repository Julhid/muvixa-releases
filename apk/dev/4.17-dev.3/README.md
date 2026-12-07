# MUVIXA 4.17-dev.3 — canal Dev (essais)

Version d'essai, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4302, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

## Appli normale (remplace MUVIXA, garde tes données)

| Appareil | Fichier | SHA-256 |
|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.3-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.3/MUVIXA-4.17-dev.3-arm64-v8a.apk) | `8760097416ee1777abe581fb7625e86d429f1c840bf63f1ffb7c109d048ff4d3` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.3-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.3/MUVIXA-4.17-dev.3-armeabi-v7a.apk) | `218b246b0fe46da17dbdadba2622d16508a709ad3cb899d8e56f8102a769ff27` |

## Version Test (s'installe à côté de MUVIXA, ne touche à rien)

Appli séparée « MUVIXA Test » (`app.muvixa.player.test`, icône TEST) : sources et réglages à ajouter (ou à reprendre avec le code de synchronisation), pas de mise à jour intégrée, connexion Google Drive / OneDrive possiblement refusée.

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.3-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.3/test/MUVIXA-Test-4.17-dev.3-arm64-v8a.apk) | `4f69ad2d6d5d7866c4d8a1ebae1eeb9079c0e661f4a9d5caa6ba47d5ada2edb4` |
| 32 bits | [MUVIXA-Test-4.17-dev.3-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.3/test/MUVIXA-Test-4.17-dev.3-armeabi-v7a.apk) | `93b10929fd890767347f888aed5309f91ce4cd67f627a7ce32157421eb71614e` |

## Nouveautés par rapport à 4.17-dev.2

- Si ExoPlayer fige l'image (le son continue) sur plusieurs chaînes du même appareil, le direct s'ouvre désormais directement avec VLC sur cet appareil, au lieu d'échouer chaîne par chaîne (Fire TV Stick notamment). Seulement en moteur Automatique ; « Oublier les moteurs appris » annule ce choix.
- Fire TV et box sans sélecteur de fichiers : « Choisir un fichier » et « Restaurer » affichent un message au lieu de fermer l'appli.

Version précédente : [4.17-dev.2](../4.17-dev.2/README.md), qui apporte la gestion des catégories depuis Mon espace.
