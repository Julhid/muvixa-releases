# MUVIXA Test 4.21-dev.8 — relance suivie, retour au MPEG-TS si le HLS fait grimper la mémoire

Huitième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`bfbea54`](https://github.com/Julhid/muvixa-app/commit/bfbea54) (branche `feature/4.18`). Code de version 4528.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.8-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.8/test/MUVIXA-Test-4.21-dev.8-arm64-v8a.apk) | 29,8 Mo | `85a185fc97d99c24877815e04c4f928d5480317a683c430d1a40cc732f8e5deb` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.8-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.8/test/MUVIXA-Test-4.21-dev.8-armeabi-v7a.apk) | 28,6 Mo | `e31edc392e723a653e96b9e37a054d7a5d8d556876ba2b13fa4e067125d84097` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.8-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.8-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.8-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4528' versionName='4.21-dev.8-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.7, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Relance vérifiée** | Après une relance pour cause de mémoire, le journal note la mémoire du lecteur au redémarrage : on voit si elle a bien été rendue. |
| **Pas de relances en boucle** | Si la relance revient en moins d'une heure sur la même source pendant un direct en HLS, cette source repasse en MPEG-TS (le format qui tenait plus d'une heure sans grimper dans le rapport R-CRU6J). |

Tests automatiques : 820 tests, tous réussis.
