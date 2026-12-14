# MUVIXA Test 4.18-dev.21 — son décalé réglable, moins de blocages sur les petites box

Vingt et unième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev reste en 4.17-rc12.

Construite depuis le commit [`dd0b880`](https://github.com/Julhid/muvixa-app/commit/dd0b880) (branche `feature/4.18`). Code de version 4421.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.21-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.21/test/MUVIXA-Test-4.18-dev.21-arm64-v8a.apk) | 29,8 Mo | `cab8413a843095d79c37779d85667c34d6d93de174da0b18db42ede571b79910` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.21-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.21/test/MUVIXA-Test-4.18-dev.21-armeabi-v7a.apk) | 28,6 Mo | `53ea54caed753730f2d10f1070db726101c8d40a9358254288df6ebd829f1199` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.21-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.21-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.21-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4421' versionName='4.18-dev.21-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.20, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Image et son décalés** | Dans le menu Audio du lecteur : « Son plus tôt » et « Son plus tard », par pas de 0,1 s (jusqu'à 3 s). Le réglage est retenu pour la chaîne, ou pour toutes les chaînes d'un appui. Marche avec les deux moteurs de lecture. |
| **Plus de blocage de l'écran pendant la lecture** | Chaque minute regardée était notée depuis l'affichage. Sur une Freebox Pop occupée à actualiser ses listes, l'écran restait bloqué 5 s, puis l'appli se fermait. C'est maintenant fait en arrière-plan. |
| **Fermetures repérées sur Android 10** | Android 10 et moins ne disent pas pourquoi une appli s'est fermée (Freebox Pop, box anciennes). MUVIXA le repère maintenant elle-même : au lancement suivant, le rapport indique une fermeture survenue à l'écran, où elle s'est produite (lecteur ou menus), la mémoire utilisée et depuis combien de temps l'appli était ouverte. |
| **Journal plus clair** | « Depuis le début » n'est plus noté chaque fois qu'il est proposé, seulement quand tu le lances. |

Tests automatiques : 777, tous réussis sur la machine de build (le banc du démarrage se lance à part).
