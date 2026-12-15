# MUVIXA Test 4.21-dev.7 — fermeture après une longue lecture évitée

Septième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`0f22bad`](https://github.com/Julhid/muvixa-app/commit/0f22bad) (branche `feature/4.18`). Code de version 4527.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.7-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.7/test/MUVIXA-Test-4.21-dev.7-arm64-v8a.apk) | 29,8 Mo | `cb7cbd410b49bff02564572876cf5504a6984d68ccbd1eccab18e0085722797b` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.7-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.7/test/MUVIXA-Test-4.21-dev.7-armeabi-v7a.apk) | 28,6 Mo | `6c2b7cb6401e2f98d43a3d061420596994bb9030609085f169eb69c8e7436f9e` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.7-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.7-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.7-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4527' versionName='4.21-dev.7-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.6, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Fermeture évitée après une longue lecture** | Sur une Freebox Pop, après 32 minutes de direct en HLS avec VLC, la mémoire utilisée par le lecteur était montée à 1 450 Mo et Android avait fermé MUVIXA (rapport R-CRU6J). Le lecteur surveille maintenant cette mémoire : si elle dépasse 40 % de celle de l'appareil après avoir beaucoup grimpé, la chaîne est relancée (une coupure de 2 s environ) au lieu d'une fermeture. |
| **Journal plus parlant** | Toutes les 5 minutes de lecture, le journal note la mémoire utilisée par le lecteur : un rapport envoyé après une coupure montrera si elle grimpe, et avec quel flux. |

Tests automatiques : 819 tests, tous réussis.
