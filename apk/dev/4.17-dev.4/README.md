# MUVIXA 4.17-dev.4 — canal Dev (essais)

Version d'essai, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4303, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

## Appli normale (remplace MUVIXA, garde tes données)

| Appareil | Fichier | SHA-256 |
|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.4-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.4/MUVIXA-4.17-dev.4-arm64-v8a.apk) | `55a1badfcae010b2e54f7150195794edce4392c35a0e7a9829fd07a37e795fd9` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.4-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.4/MUVIXA-4.17-dev.4-armeabi-v7a.apk) | `c85eead7fd2a01179f195a00089867a20f5e411997942fbba84f9b1bc89139e5` |

## Version Test (s'installe à côté de MUVIXA, ne touche à rien)

Appli séparée « MUVIXA Test » (`app.muvixa.player.test`, icône TEST) : sources et réglages à ajouter (ou à reprendre avec le code de synchronisation), pas de mise à jour intégrée, connexion Google Drive / OneDrive possiblement refusée.

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.4-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.4/test/MUVIXA-Test-4.17-dev.4-arm64-v8a.apk) | `c7dee31fec1363908a2712d93e9f5c9107b1a70e9f076a4b6f7a7e876c734b9d` |
| 32 bits | [MUVIXA-Test-4.17-dev.4-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.4/test/MUVIXA-Test-4.17-dev.4-armeabi-v7a.apk) | `abf0111e51ca826bd58543dddc8fea0681c967a1b3e068bb007dd6a362509d16` |

## Nouveautés par rapport à 4.17-dev.3

- Mon espace affiche le nombre de chaînes, films ou séries de chaque catégorie (pour voir ce qu'on gagne en ne l'important pas).
- Bandeau sur l'accueil quand il reste moins de 300 Mo sur l'appareil, avant que les listes ne puissent plus se mettre à jour.
- Chaînes 24/7 sans guide : le nom de la série ou du film diffusé s'affiche comme programme (« US: 24/7 SEINFELD HD » → « SEINFELD »).

Version précédente : [4.17-dev.3](../4.17-dev.3/README.md).
