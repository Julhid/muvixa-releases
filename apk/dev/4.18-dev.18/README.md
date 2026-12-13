# MUVIXA Test 4.18-dev.18 — moins d'attente quand une chaîne ne démarre pas

Dix-huitième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev reste en 4.17-rc12.

Construite depuis le commit [`c152322`](https://github.com/Julhid/muvixa-app/commit/c152322) (branche `feature/4.18`). Code de version 4418.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.18-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.18/test/MUVIXA-Test-4.18-dev.18-arm64-v8a.apk) | 29,8 Mo | `6408dcde64f3736b661d7d52476275246d0550944bf1dc799a14cb35ea23c3c2` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.18-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.18/test/MUVIXA-Test-4.18-dev.18-armeabi-v7a.apk) | 28,5 Mo | `5bf9857fc2af6b69cfb29db8fec090d743dd5db88090e716fb87bb79d02b0e67` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.18-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.18-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.18-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4418' versionName='4.18-dev.18-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.17, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Fin des longues attentes sur une chaîne qui ne démarre nulle part** | Sur une TV, MUVIXA a essayé 5 versions de la même chaîne pendant 2 min 30, 30 s chacune, sans image. Maintenant, après 45 s d'essais sans image, MUVIXA s'arrête et le dit ; « Réessayer » repart de zéro. |
| **Écran noir sur une box au décodeur fragile** | Quand le son passe mais pas l'image, et qu'une autre chaîne a déjà perdu l'image sur la même box dans la semaine, MUVIXA passe tout de suite sur VLC au lieu de réessayer 6 s. |

Tests automatiques : 768, tous réussis sur la machine de build (le banc du démarrage se lance à part).
