# MUVIXA 4.17-dev.5 — canal Dev (essais)

Version d'essai, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4304, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

| Appareil | Fichier | SHA-256 |
|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.5-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.5/MUVIXA-4.17-dev.5-arm64-v8a.apk) | `4ce8fc175841a61d410d79c9928b4214ac44a3daef3f58336ad267e9868c1a99` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.5-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.5/MUVIXA-4.17-dev.5-armeabi-v7a.apk) | `c8d6c1ffb5f0323d6b2806a8a1ec156ac4aa562c72056dec9aaa1885e8c53311` |

La version Test séparée la plus récente est celle de la [4.17-dev.4](../4.17-dev.4/README.md).

## Nouveautés par rapport à 4.17-dev.4

- La clé de licence du forum n'est plus acceptée comme code de synchronisation : chacun doit créer son propre code (Sources & réglages › Synchronisation › Créer un code).
- Compte à une seule connexion : si le fournisseur refuse juste après un changement de chaîne ou le passage à VLC, MUVIXA réessaie tout seul quelques secondes plus tard.
- Stockage : « Faire le ménage » retrouve aussi les fichiers oubliés d'un ancien dossier de téléchargements.
- Mémoire tampon : « Oublier les ajustements » remet bien les compteurs à zéro.

Version précédente : [4.17-dev.4](../4.17-dev.4/README.md).
