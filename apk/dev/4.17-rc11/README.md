# MUVIXA 4.17-rc11 — candidate à la version stable (canal Dev)

Onzième candidate à la version stable de la 4.17 : **la rc10 + trois corrections trouvées en relisant tous les rapports** (zapping de 21 s sur un refus du fournisseur, fermeture sur une box sans sélecteur de fichiers, favoris d'une catégorie écartée). Elle est publiée sur le canal Dev uniquement : pas encore stable. La version stable est la 4.16.
Code de version 4334. Construite depuis le commit [`77049c3`](https://github.com/Julhid/muvixa-app/commit/77049c3) (branche `feature/4.17-smart-sources`).

> **Vérification :** les 700 tests automatiques ont tous réussi sur la machine de build.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc11-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc11/MUVIXA-4.17-rc11-arm64-v8a.apk) | 29,7 Mo | `2e23017270187fa7f113166f5de083087a15a391bb3acf95410d954bcd7f9259` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc11-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc11/MUVIXA-4.17-rc11-armeabi-v7a.apk) | 28,4 Mo | `0249417bff9cba91433b97e746cd356d5f77494a960ea8a7f78f8fdf1867c931` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc11-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc11-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-4.17-rc11-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4334' versionName='4.17-rc11'
```

Résultat sur les 2 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet et version conformes, aucune autorisation d'installer des applis.

## Ce qui change depuis la rc10

| Correction | Trouvée dans | Vérifiée par |
|---|---|---|
| **Refus du fournisseur signalés tout de suite** : sur un refus HTTP 401, 403 ou 407 (abonnement refusé, trop de connexions), le lecteur réessayait jusqu'à 6 fois, avec des pauses, avant d'abandonner : jusqu'à 21 s pour changer de chaîne. Maintenant MUVIXA passe aussitôt à une autre version de la chaîne, ou fait elle-même un nouvel essai quand ton compte n'a qu'une connexion. Les coupures réseau et les erreurs du serveur sont toujours réessayées. | rapports Galaxy Fold, Galaxy A14, Galaxy A12 | test automatique |
| **Plus de fermeture en exportant une sauvegarde** sur une box sans sélecteur de fichiers : un message s'affiche à la place. Le partage du rapport de diagnostic est protégé de la même façon. | rapport d'une box T95MAX | revue du code |
| **Favoris gardés quand tu écartes une catégorie depuis Mon espace** : selon le moment, un catalogue recalculé pendant l'opération pouvait faire tomber les favoris de cette catégorie. | test automatique qui échouait par moments | tests automatiques |

> Comme la rc10, cette version ne s'installe plus toute seule : pour les mises à jour suivantes, le bouton ouvre le fichier dans le navigateur, ou tape **muvixa.app/maj** dans Downloader sur une box sans navigateur.

Version précédente : [4.17-rc10](../4.17-rc10/README.md).
