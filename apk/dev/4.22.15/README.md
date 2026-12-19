# MUVIXA Test 4.22.15 — plus de canal Dev

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.15 contient toute la [4.22.14](../4.22.14/README.md) (médiathèque du NAS, vidéos du NAS enchaînées, recherche des partages, codes plus faciles à taper, zapping sans blocage, partages et favoris dans le menu, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`da30ac2`](https://github.com/Julhid/muvixa-app/commit/da30ac2) (branche `feature/4.22`). Code de version 4561.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.15-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.15/test/MUVIXA-Test-4.22.15-arm64-v8a.apk) | 30,1 Mo | `520e640e0a837798799af04b6e7b340c665a726b0b2149af435f2b663fd1ec54` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.15-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.15/test/MUVIXA-Test-4.22.15-armeabi-v7a.apk) | 28,8 Mo | `de3137f24f8c21d139d4cc0f92d810eb41a69a423c42bbe4a4230d522eda054b` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.15-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.15-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.15-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4561' versionName='4.22.15-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.14

| Changement | Ce qui change |
|---|---|
| **Plus de canal Dev** | Il n'y a plus que deux applis : MUVIXA (Google Play, ou l'APK du site) et MUVIXA Test. Le choix « Canal » disparaît des réglages de mise à jour. Comme avant, chaque nouvelle MUVIXA Test se télécharge sur cette page et s'installe par-dessus la précédente. |
| **Rapports automatiques** | Dans MUVIXA Test, l'envoi automatique d'un rapport anonyme après un plantage ou une appli figée reste activé par défaut (il se coupe dans Réglages › Diagnostic). Dans MUVIXA, il est désormais désactivé par défaut. Si tu avais déjà choisi, ton choix est gardé. |
| **À propos** | Le texte sur les mises à jour ne parle plus du canal Dev. |

Tests automatiques ciblés (rapports automatiques, mises à jour, traductions) : tous réussis.
