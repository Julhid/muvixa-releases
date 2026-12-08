# MUVIXA 4.17-dev.8 — canal Dev (essais)

Version d'essai, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4307, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

| Appareil | Fichier | SHA-256 |
|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.8-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.8/MUVIXA-4.17-dev.8-arm64-v8a.apk) | `b77dabf31824369fc8a9768b5a0d9da0e99cca616f859a9d8652b07910437de4` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.8-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.8/MUVIXA-4.17-dev.8-armeabi-v7a.apk) | `243e16f7cd3d07e357a5bc7051d37de8062ab44fb8bebcc950fb6745fe3b94ed` |

La version Test séparée la plus récente est celle de la [4.17-dev.7](../4.17-dev.7/README.md).

## Nouveautés par rapport à 4.17-dev.7

- Chromecast : la chaîne passe par le téléphone, qui la sert à la TV dans le format que le Chromecast accepte. Garde le téléphone allumé, sur le même Wi-Fi que la TV. Si le Chromecast refuse quand même, un message l'explique au lieu d'un écran noir.
- Changement de chaîne : le son de l'ancienne chaîne ne peut plus rester en écho sous la nouvelle.
- Mosaïque : le compteur indique le vrai nombre de chaînes possibles sur l'appareil (jusqu'à 9).
- Appli plus légère : 3,1 Mo de moins à télécharger en 64 bits, 1,2 Mo en 32 bits.

Version précédente : [4.17-dev.7](../4.17-dev.7/README.md).
