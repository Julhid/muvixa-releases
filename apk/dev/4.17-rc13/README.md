# MUVIXA 4.17-rc13 — candidate à la version stable (canal Dev)

Treizième candidate à la version stable de la 4.17 : **la rc12, avec les correctifs de la Freebox Pop (blocage de l'écran, fermetures, son décalé) et des rapports bien plus complets**. Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4336. Construite depuis le commit [`ee1c94d`](https://github.com/Julhid/muvixa-app/commit/ee1c94d) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 709 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc13-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc13/MUVIXA-4.17-rc13-arm64-v8a.apk) | 29,7 Mo | `7bbbb9052a9562d4da3d26161678d18045519e65788955ffb5a980fe42e21b30` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc13-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc13/MUVIXA-4.17-rc13-armeabi-v7a.apk) | 28,5 Mo | `e9f857c15f71d90c3a0c36d6279ee31030b452074b12990033334374bfa3678c` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc13-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc13-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc13-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4336' versionName='4.17-rc13'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes, aucune autorisation d'installer des applis.

## Ce qui change depuis la rc12

| Changement | Trouvé dans | Vérifié par |
|---|---|---|
| **Plus de blocage de 5 s pendant la lecture** : chaque minute regardée était notée depuis l'affichage ; sur une box occupée à actualiser ses listes, l'écran restait bloqué, puis l'appli se fermait. C'est maintenant fait en arrière-plan. | 2 rapports Freebox Pop | tests automatiques |
| **Son recalé après un changement de chaîne** : avec VLC sur le direct, le son pouvait rester décalé de plusieurs secondes après un zapping. VLC se recale maintenant tout de suite. | Freebox Pop | à confirmer sur la Pop |
| **Son décalé réglable** : dans le menu Audio du lecteur, « Son plus tôt » et « Son plus tard » par pas de 0,1 s (jusqu'à 3 s), retenu pour la chaîne ou pour toutes les chaînes. | Freebox Pop | tests automatiques |
| **Fermetures repérées sur Android 10** : Android 10 et moins ne disent pas pourquoi une appli s'est fermée. MUVIXA le note maintenant au lancement suivant (lecteur ou menus, mémoire, durée). | 2 fermetures sans trace sur la Pop | tests automatiques |
| **Appareil plein** : un enregistrement ne commence plus sous 200 Mo libres et s'arrête net si l'appareil se remplit (ce qui est enregistré est gardé, une notification le dit) ; un téléchargement ne se relance plus en boucle. | téléphone avec 12 Mo libres | tests automatiques |
| **Rapports bien plus complets** : journal plus long, écran, son HDMI, décodeurs, réseau, mémoire, lecture en cours, avertissements Android de l'appli. Le moteur qui lit chaque chaîne est noté dans le journal. | demande de Julien | tests automatiques |

> Comme depuis la rc10, cette version ne s'installe pas toute seule : le bouton ouvre le fichier dans le navigateur, ou tape **muvixa.app/maj** dans Downloader sur une box sans navigateur.

Version précédente : [4.17-rc12](../4.17-rc12/README.md).
