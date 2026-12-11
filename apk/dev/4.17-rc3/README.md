# MUVIXA 4.17-rc3 — candidate à la version stable (canal Dev)

Troisième candidate à la version stable de la 4.17 : **la rc2 + deux corrections trouvées dans les rapports**. Elle est publiée sur le canal Dev uniquement : **pas sur Google Play**, pas encore stable. La version stable reste la 4.16, non modifiée.
Code de version 4325. Construite depuis le commit [`2bb00ce`](https://github.com/Julhid/muvixa-app/commit/2bb00ce) (branche `feature/4.17-smart-sources`), le même que celui testé par GitHub Actions ([passage 48677241340](https://github.com/Julhid/muvixa-app/actions/runs/48677241340)).

> **Version Dev restée bloquée (par exemple en 4.17-dev.1) :** si MUVIXA ne te propose aucune mise à jour, installe cette version **une fois à la main**, ou active « Canal Dev » dans Réglages. Ensuite, les mises à jour Dev repassent toutes seules, même interrupteur coupé.
>
> **Fire TV, Freebox Pop et autres appareils Android 9** encore avant la rc2 : même chose, une installation à la main (fichier 32 bits ci-dessous).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-rc3-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc3/MUVIXA-4.17-rc3-arm64-v8a.apk) | 31,1 Mo | `e2666216ffc50beb952579abe71c041439386e6dd62585407fbda864c3cba739` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-rc3-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc3/MUVIXA-4.17-rc3-armeabi-v7a.apk) | 29,8 Mo | `c9452e5bed259fd511db1f2a15864bfe88171078b8d0763f2932380dd9cf6afd` |

**Version Test séparée** (« MUVIXA Test », s'installe à côté, données à part ; même commit) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-rc3-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc3/test/MUVIXA-Test-4.17-rc3-arm64-v8a.apk) | `501b4e6f69acde93d6a6f46daea41321e3212c76e5e27c7fb03c7717cc922d0f` |
| 32 bits | [MUVIXA-Test-4.17-rc3-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-rc3/test/MUVIXA-Test-4.17-rc3-armeabi-v7a.apk) | `ccb3d0038fb0a982ff2acb795a5a5af4fc1d6539e5ac3584d5fb781a5aafc662` |

## Vérifier les APK soi-même

```
sha256sum MUVIXA-4.17-rc3-arm64-v8a.apk          # empreinte du tableau
apksigner verify --print-certs MUVIXA-4.17-rc3-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
zipalign -c -P 16 4 MUVIXA-4.17-rc3-arm64-v8a.apk
aapt2 dump badging MUVIXA-4.17-rc3-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player' versionCode='4325' versionName='4.17-rc3'
```

Résultat sur les 4 APK publiés : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet et version conformes.

## Ce qui change depuis la rc2

| Correction | Trouvée dans | Vérifiée par |
|---|---|---|
| **Versions Dev qui ne se mettaient plus à jour** : une version Dev ou candidate installée à la main, sans l'interrupteur « Canal Dev », ne regardait que le canal stable (plus ancien) et ne trouvait jamais de mise à jour. Elle suit maintenant le canal Dev d'office, jusqu'à ce qu'une version stable plus récente arrive. | rapports d'un OnePlus 8T et d'un Galaxy A53 restés en 4.17-dev.1 | `UpdatesChannelTest` |
| **Portails Stalker sur petite box** : la liste des chaînes arrivait en une seule réponse de plusieurs Mo, et chaque catégorie de films était gardée en entier avant d'être triée ; la mémoire manquait sur une TV à 224 Mo. Chaque page est maintenant triée dès sa lecture, et les petites box lisent les chaînes page par page. | rapports R-PW9UC, R-SC6BY (TV Qilive, plantages à l'ajout d'un portail) | `StalkerTest.smallBoxReadsChannelsPageByPage` |

Tests automatiques : 685, tous réussis (machine de build et GitHub Actions).

Version précédente : [4.17-rc2](../4.17-rc2/README.md).
