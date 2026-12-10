# MUVIXA 4.17-rc2 — candidate à la version stable (canal Dev)

Deuxième candidate à la version stable de la 4.17 : **la rc1 + quatre corrections remontées par les testeurs du forum**. Elle est publiée sur le canal Dev uniquement : **pas sur Google Play**, pas encore stable. La version stable reste la 4.16, non modifiée.
Code de version 4324. Construite depuis le commit [`1f4b44d`](https://github.com/Julhid/muvixa-app/commit/1f4b44d) (branche `feature/4.17-smart-sources`), le même que celui testé par GitHub Actions ([passage 48657814076](https://github.com/Julhid/muvixa-app/actions/runs/48657814076)).

> **Fire TV, Freebox Pop et autres appareils Android 9 :** si MUVIXA affiche « Fichier de mise à jour illisible », installe cette version **une fois à la main** (fichier 32 bits ci-dessous, avec l'appli Downloader par exemple). La correction est dans la rc2 : les mises à jour suivantes repasseront toutes seules.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc2-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc2/MUVIXA-4.17-rc2-arm64-v8a.apk) | 31,1 Mo | `a15fb35c6dadc38afb34ceee3c99974687329b7134dae8ece8deca1111fdc02c` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc2-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc2/MUVIXA-4.17-rc2-armeabi-v7a.apk) | 29,8 Mo | `f65a2700a7ffa98fdc732f40b2997ab14e270abe8f55114abeca7adcceab8132` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-rc2-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc2/test/MUVIXA-Test-4.17-rc2-arm64-v8a.apk) | `c82cbe4d32f3d9ac9eec916a5832720e5db7dc82760db055eeeecce63f51b826` |
| 32 bits | [MUVIXA-Test-4.17-rc2-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc2/test/MUVIXA-Test-4.17-rc2-armeabi-v7a.apk) | `a9730bf0331419feb2970c3a96714686a8970ad31fa6d5a69dae6568cfff0856` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc2-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc2-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-rc2-arm64-v8a.apk
aapt2 dump badging MUVIXA-4.17-rc2-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4324' versionName='4.17-rc2'
```

Résultat sur les 4 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet et version conformes.

## Ce qui change depuis la rc1

| Correction | Remontée par | Vérifiée par |
|---|---|---|
| **« Fichier de mise à jour illisible »** sur des appareils Android 9 : le fichier téléchargé était lu sans son certificat de signature, et la mise à jour refusée. Il est maintenant lu sous les deux formes de signature (même contrôle de sécurité : même certificat, version, empreinte SHA-256). Une installation à la main est nécessaire une fois (voir l'encadré). | pataboat (Fire TV), Freebox Pop restée en dev.12 | `Rc2FixesTest.anApkReadWithOnlyTheOldSignatureFormIsStillRecognised` |
| **Fenêtre « Mise à jour disponible » défilante** : sur un petit écran, la fin des nouveautés et les boutons passaient sous le bord. | cacou13 | — (affichage) |
| **Pays masqués qui revenaient** après l'ajout ou l'actualisation d'une source : ils étaient appliqués avant que le nouveau catalogue soit prêt ; ils le sont maintenant après. | cmoi_joe (30 sources) | tests existants des pays |
| **Barres de progression jamais « NaN »** (programme du guide sans fin, téléchargement de taille inconnue) : plantage « current must not be NaN » dans une liste. | rapport R-Z8XWU | `Rc2FixesTest.progressNeverNaN` |

Tests automatiques : 683, tous réussis (machine de build et GitHub Actions).

Version précédente : [4.17-rc1](../4.17-rc1/README.md).
