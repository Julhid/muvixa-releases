# MUVIXA Test 4.21-dev.3 — le guide sur 7 jours aussi sur TV, toutes les chaînes dans le guide des petites box

Troisième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`0ffdc6b`](https://github.com/Julhid/muvixa-app/commit/0ffdc6b) (branche `feature/4.18`). Code de version 4523.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.3-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.3/test/MUVIXA-Test-4.21-dev.3-arm64-v8a.apk) | 29,8 Mo | `daee37bdb09341247f9252f25829e18d29d3f7041720bf0a93bf5ee35b9b980a` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.3-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.3/test/MUVIXA-Test-4.21-dev.3-armeabi-v7a.apk) | 28,6 Mo | `63ed198726b6f94c5a86cead44dff436658d51e47b885792f278a736daec02a2` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.3-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.3-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.3-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4523' versionName='4.21-dev.3-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.2, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Guide sur TV : les jours suivants** | Dans le guide en grille, à côté des jours de replay : Demain, Après-demain et les jours suivants, jusqu'à 7 jours quand ton guide les donne. Les programmes de ces jours sont lus sur le stockage, ligne par ligne au fil du défilement. |
| **Petites box (Freebox Pop…) : toutes les chaînes dans le guide** | Avant, le guide d'une petite box se limitait aux favoris, à la TNT et aux chaînes récentes, faute de mémoire. Les autres chaînes ont maintenant leurs programmes dans la base du guide, sur le stockage : elles apparaissent dans le guide, sans prendre de mémoire. |
| **Base du guide de taille raisonnable** | 400 000 programmes au plus (environ 100 Mo), et 3 jours seulement quand le stockage de l'appareil est presque plein. |

Tests automatiques : 810 tests, tous réussis.
