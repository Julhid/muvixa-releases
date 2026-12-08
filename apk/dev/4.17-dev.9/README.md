# MUVIXA 4.17-dev.9 — canal Dev (essais)

Version d'essai, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4308, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

| Appareil | Fichier | SHA-256 |
|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.9-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.9/MUVIXA-4.17-dev.9-arm64-v8a.apk) | `a735be8757460b0d11afe2f56d78d520fc7d43527580919da537500dbc067a97` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.9-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.9/MUVIXA-4.17-dev.9-armeabi-v7a.apk) | `800d04a233c39134215ec1071d45e96f1ca41895363f046453e5694f42ffb656` |

La version Test séparée la plus récente est celle de la [4.17-dev.7](../4.17-dev.7/README.md).

## Nouveautés par rapport à 4.17-dev.8

- Changement de chaîne plus rapide sur les appareils passés à tort sur VLC : un refus du fournisseur ou une coupure réseau ne fait plus basculer tout le direct sur VLC. Les bascules déjà apprises sont remises à zéro une fois, puis ne durent plus que 7 jours.
- Nouveau réglage **Volume** (juste au-dessus de « Son Dolby et DTS ») : « Tel quel », « Volume égal » (plus de chaîne ou de pub bien plus forte que les autres) ou « Mode nuit » (explosions adoucies, dialogues plus audibles à bas volume). Sans effet quand le son Dolby est envoyé tel quel à l'ampli ; avec ExoPlayer, il faut Android 9 ou plus récent.
- Le réglage Volume suit tes autres appareils avec la synchronisation.

Version précédente : [4.17-dev.8](../4.17-dev.8/README.md).
