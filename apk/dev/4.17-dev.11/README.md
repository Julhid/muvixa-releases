# MUVIXA 4.17-dev.11 — canal Dev (essais)

Version d'essai, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4310, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.11-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.11/MUVIXA-4.17-dev.11-arm64-v8a.apk) | 31,1 Mo | `e3d43bffc0581ecdc6a161f8caff19e0cd0dc92e4958285697d928818b94f73a` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.11-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.11/MUVIXA-4.17-dev.11-armeabi-v7a.apk) | 29,8 Mo | `bf43a28449669681fd205674cc9e507797f6e24c0f41824b664c5865b79fcb03` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.11-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.11/test/MUVIXA-Test-4.17-dev.11-arm64-v8a.apk) | `208d28f8b3aa6cf481a048fab14234442e0eea787433f0d7367db6404b31e71f` |
| 32 bits | [MUVIXA-Test-4.17-dev.11-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.11/test/MUVIXA-Test-4.17-dev.11-armeabi-v7a.apk) | `a58bab44446c93f7940f741d154b8bd946115d4942d1b8d344654a5e045258e8` |

## Nouveautés par rapport à 4.17-dev.10

- **Mise à jour** : la fenêtre montre 5 nouveautés au plus, les boutons « Installer » et « Plus tard » restent visibles. Un fichier de mise à jour abîmé (téléchargement coupé) est détecté et retéléchargé au lieu d'être reproposé à chaque ouverture.
- **Épisode suivant** : si la liste des épisodes n'était pas chargée, elle est redemandée avant la fin ; une erreur dans les dernières secondes ou une fin bloquée dans le générique lance l'épisode suivant au lieu de fermer le lecteur.
- **Mesures automatiques** : plus besoin de lancer le banc d'essai. Une fois par jour au plus, MUVIXA envoie les mesures de l'usage réel (temps de zapping, démarrage, mémoire, place), sans aucun identifiant, ni chaîne, ni fournisseur.
- **Moteur de lecture** : une coupure réseau ou un refus du fournisseur ne fait plus retenir VLC, ni pour la chaîne ni pour l'appareil ; un moteur choisi à la main dans le lecteur est gardé.
- **Volume égal et mode nuit** : le changement s'applique tout de suite pendant la lecture ; plafond anti-saturation ; message clair sur Android 7 et 8.

Version précédente : [4.17-dev.10](../4.17-dev.10/README.md).
