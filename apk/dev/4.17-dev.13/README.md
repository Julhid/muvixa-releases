# MUVIXA 4.17-dev.13 — canal Dev (essais)

Version d'essai de **stabilisation**, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4312, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.13-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.13/MUVIXA-4.17-dev.13-arm64-v8a.apk) | 31,1 Mo | `104cc69353cb24568d616bb55cfe514b7a1649f095607bfd08cbf5ab4b419514` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.13-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.13/MUVIXA-4.17-dev.13-armeabi-v7a.apk) | 29,8 Mo | `b3e2eaa242239809a1a6bde5b9135aac83d8c1cdf7f6494d4477988e7222f5e2` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.13-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.13/test/MUVIXA-Test-4.17-dev.13-arm64-v8a.apk) | `607718c4703cdc9d86522420a2ec7e0d1acbdbe8bff5b0357c8e429a793aad82` |
| 32 bits | [MUVIXA-Test-4.17-dev.13-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.13/test/MUVIXA-Test-4.17-dev.13-armeabi-v7a.apk) | `01f738c3ee821b48108ee530823d499b29b85c5f6e53988a0455bfa7f0d90c90` |

## Nouveautés par rapport à 4.17-dev.12

- **Mesures visibles tout de suite** : une nouvelle version apparaît dans les statistiques dès son premier lancement (avant : une seule fois par jour). Les mesures en attente partent toutes les 15 minutes sur les versions d'essai (6 h sur la version stable), au retour dans l'appli et à la fin d'un banc d'essai. Bouton « Envoyer les mesures maintenant » dans le diagnostic.
- **Mesures automatiques** : envoyées par lots gardés sur l'appareil jusqu'à la confirmation du serveur ; rien n'est perdu ni compté deux fois.
- **Remplacement d'abonnement** : le journal est relu depuis sa copie de secours après une coupure ; l'annulation retélécharge bien une liste M3U et rend ses catégories.
- **Lecture** : un refus d'accès ou une limite de connexions n'est jamais pris pour la fin d'un épisode.

Version précédente : [4.17-dev.12](../4.17-dev.12/README.md).
