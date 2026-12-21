# MUVIXA Test 4.22.30 — démarrage plus rapide, accueil plus fluide

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.30 contient toute la [4.22.29](../4.22.29/README.md) (rotation du téléphone, filtres de recherche, « Reprendre » retirable, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`931664c`](https://github.com/Julhid/muvixa-app/commit/931664c) (branche `feature/4.22`). Code de version 4576.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.30-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.30/test/MUVIXA-Test-4.22.30-arm64-v8a.apk) | 30,1 Mo | `7055a581ac0b826a4ada5dd678858a20b7538286f99fa98036b4607a4a491024` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.30-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.30/test/MUVIXA-Test-4.22.30-armeabi-v7a.apk) | 28,9 Mo | `fead75351cbb860a961de3abe0751bf8c0ac48d1c7e3a944fce0d73f64c188ad` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.30-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.30-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.30-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4576' versionName='4.22.30-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.29

| Changement | Ce qui change |
|---|---|
| **Démarrage** | Les catalogues enregistrés sur l'appareil sont relus deux fois plus vite : 50 000 chaînes en 40 ms au lieu de 79 ms dans nos mesures (sur PC ; une petite box est plus lente, le gain reste du même ordre). Le format des fichiers ne change pas. |
| **Accueil plus fluide** | Un titre de l'historique qui n'existe plus chez le fournisseur n'est plus recherché à chaque rafraîchissement de l'accueil : avec 60 titres, 120 recherches dans la base évitées à chaque fois. La carte « Reprendre là où tu t'es arrêté » se prépare hors de l'écran. |
| **Supprimer une source** | Quand la synchronisation est active, MUVIXA prévient que la source disparaîtra aussi des autres appareils et de muvixa.app, et propose « Masquer ici seulement ». |
| **Rapport de diagnostic** | Après un plantage du lecteur (code natif), le rapport indique où il s'est produit (bibliothèque et fonction), sans adresse ni donnée personnelle. Android 12 et plus récents. |

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : les 926 tests de la suite (données, lecteur, écrans, captures) réussis, avec un test ajouté pour chaque correction.
