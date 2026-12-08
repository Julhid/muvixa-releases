# MUVIXA 4.17-dev.12 — canal Dev (essais)

Version d'essai de **stabilisation**, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4311, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.12-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.12/MUVIXA-4.17-dev.12-arm64-v8a.apk) | 31,1 Mo | `ce4112f898802d9ea0abe241748db967d954e11f72eb4eae347601bd61394280` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.12-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.12/MUVIXA-4.17-dev.12-armeabi-v7a.apk) | 29,8 Mo | `430ee4d54ac4e80fc6a096c9596b6bcde253e82e076d3014a4e7a8e7d1dd2dd7` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.12-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.12/test/MUVIXA-Test-4.17-dev.12-arm64-v8a.apk) | `3cf0273a3ecd4fe9e9b195903a28576bc2b0acdc4a6fc1839908a6d03220ea3c` |
| 32 bits | [MUVIXA-Test-4.17-dev.12-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.12/test/MUVIXA-Test-4.17-dev.12-armeabi-v7a.apk) | `2fcd55feafb56de8152a3865e897915956fbed48549e93ac48e53d09eb15c354` |

## Nouveautés par rapport à 4.17-dev.11

- **Remplacement d'abonnement** : chaque enregistrement est vérifié sur le disque ; en cas d'échec, rien n'est déclaré terminé et le retour en arrière est repris au démarrage suivant. Les catégories à réimporter lors d'une annulation le sont vraiment.
- **Chromecast** : transferts coupés proprement quand une diffusion se termine ou qu'une autre commence, mémoire bornée, reprise si le fournisseur remet son direct à zéro.
- **Chaînes** : le réglage « Une seule entrée par chaîne » s'applique partout, numéros compris ; les matchs et événements ne sont jamais regroupés ; « chaîne suivante » marche aussi depuis une chaîne ouverte seule.
- **Séries** : une coupure dans les dernières secondes est d'abord retentée ; le réglage « Épisode suivant automatique » est respecté.
- **Mises à jour** : signature, version et empreinte du fichier vérifiées avant de proposer l'installation.
- **Statistiques anonymes** : désactivables dans Sources & réglages › Diagnostic ; chaque mesure n'est envoyée qu'une fois.
- **Volume égal / mode nuit** : appliqué tout de suite aussi avec VLC en direct.

Version précédente : [4.17-dev.11](../4.17-dev.11/README.md).
