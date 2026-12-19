# MUVIXA Test 4.22.19 — profils masqués appareil par appareil

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.19 contient toute la [4.22.18](../4.22.18/README.md) (profils masqués, corriger une fiche de la médiathèque, mises à jour proposées dans l'appli, médiathèque du NAS, et toute la 4.22), plus le changement ci-dessous.

Construite depuis le commit [`ea13216`](https://github.com/Julhid/muvixa-app/commit/ea13216) (branche `feature/4.22`). Code de version 4565.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.19-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.19/test/MUVIXA-Test-4.22.19-arm64-v8a.apk) | 30,1 Mo | `4c738afe46f022d3044a93d7c80376e0ee845f7769977077cc47c249488b042c` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.19-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.19/test/MUVIXA-Test-4.22.19-armeabi-v7a.apk) | 28,8 Mo | `2701283260231d6385e588af57e7c72b46664dab7d600ef1e7ac5c482b648c0c` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.19-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.19-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.19-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4565' versionName='4.22.19-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.18

| Changement | Ce qui change |
|---|---|
| **Profils masqués appareil par appareil** | Un profil protégé par un code se masque maintenant sur les appareils de ton choix, plus sur tous d'un coup (rico). Dans l'appli : Plus › Profils, sur ce profil, « Masquer ce profil sur cet appareil ». Depuis un ordinateur : espace client sur muvixa.app › Réglages de mes appareils › « Profils masqués », une case par appareil. Sur un appareil où il est masqué, il n'apparaît ni dans « Qui regarde ? » ni dans la liste des profils ; on y entre avec « Saisir un code ». |

> Un profil masqué avec la 4.22.18 redevient visible : masque-le de nouveau sur les appareils voulus.

Tests automatiques ciblés (profils masqués, réglages envoyés depuis l'espace client, verrouillage des profils, traductions) : tous réussis.
