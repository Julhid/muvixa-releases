# MUVIXA Test 4.18-dev.23 — moins de retard sur le direct, rapports complets

Vingt-troisième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev est en 4.17-rc13.

Construite depuis le commit [`70527b5`](https://github.com/Julhid/muvixa-app/commit/70527b5) (branche `feature/4.18`). Code de version 4423.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.23-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.23/test/MUVIXA-Test-4.18-dev.23-arm64-v8a.apk) | 29,8 Mo | `f532e617067ce0a4382e0fc280d439c12d575c44c238765790bf94a4f81a267c` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.23-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.23/test/MUVIXA-Test-4.18-dev.23-armeabi-v7a.apk) | 28,6 Mo | `4c3623ca7cb337cdffce5059069f26cf6015eb4b512650cbe2a2220410e5a0ad` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.23-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.23-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.23-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4423' versionName='4.18-dev.23-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.22, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Moins de retard sur le direct** | Une chaîne qui avait saccadé gardait pour toujours 10 ou 15 s d'avance en mémoire, donc autant de retard sur le direct (gênant pour le sport). Cette avance redescend maintenant d'un cran (15 → 10 → 5 s → réglage normal) après 30 min de direct sans gel, ou 7 jours sans saccade. |
| **Rapports bien plus complets** | Le rapport envoyé contient maintenant l'écran, le son HDMI, les décodeurs, le réseau, la mémoire, la lecture en cours (images et sons perdus, débit), un journal bien plus long et les avertissements Android de l'appli. Le moteur qui lit chaque chaîne est noté au journal. |

Tests automatiques : 780, tous réussis sur la machine de build (le banc du démarrage se lance à part).
