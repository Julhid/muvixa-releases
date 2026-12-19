# MUVIXA Test 4.22.20 — profils masqués par défaut

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.20 contient toute la [4.22.19](../4.22.19/README.md) (profils masqués appareil par appareil, corriger une fiche de la médiathèque, mises à jour proposées dans l'appli, médiathèque du NAS, et toute la 4.22), plus le changement ci-dessous.

Construite depuis le commit [`00649ea`](https://github.com/Julhid/muvixa-app/commit/00649ea) (branche `feature/4.22`). Code de version 4566.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.20-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.20/test/MUVIXA-Test-4.22.20-arm64-v8a.apk) | 30,1 Mo | `8f1436ebed510524abcace09c87724a6874d2e89b0682c1cb0061f19d330c0ed` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.20-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.20/test/MUVIXA-Test-4.22.20-armeabi-v7a.apk) | 28,8 Mo | `77378dfe1e0f4ec6437755ca211de80d2338096423040fa76d12e5c345aec615` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.20-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.20-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.20-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4566' versionName='4.22.20-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.19

| Changement | Ce qui change |
|---|---|
| **Masqué par défaut** | Un profil protégé par un code peut maintenant être « masqué par défaut sur tous les appareils », y compris ceux ajoutés plus tard, puis montré seulement là où tu le veux (rico). Dans l'appli : Plus › Profils, sur ce profil, « Masqué par défaut sur tous les appareils », et « Masquer ce profil sur cet appareil » pour une exception. Depuis un ordinateur : espace client sur muvixa.app › Réglages de mes appareils › « Profils masqués » : une case pour le réglage par défaut, et une case par appareil. |

> Les appareils en 4.22.19 apparaissent « à mettre à jour » dans l'espace client tant qu'ils n'ont pas la 4.22.20 (MUVIXA Test la propose toute seule).

Tests automatiques ciblés (profils masqués par défaut et par appareil, réglages envoyés depuis l'espace client, verrouillage des profils, traductions) : tous réussis.
