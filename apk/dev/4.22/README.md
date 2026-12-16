# MUVIXA Test 4.22 — 22 widgets et la box qui se réveille sur ta chaîne

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

La 4.22 contient toute la 4.21 (jusqu'à la dev.14). Si elle tient bien, c'est elle qui succédera directement à la 4.20.1.

Construite depuis le commit [`e924e0b`](https://github.com/Julhid/muvixa-app/commit/e924e0b) (branche `feature/4.22`). Code de version 4544.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22/test/MUVIXA-Test-4.22-arm64-v8a.apk) | 30,0 Mo | `10152f1fdce02d332449192717e77be5a7dabc83aefe449e8aa19ae2af2b230a` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22/test/MUVIXA-Test-4.22-armeabi-v7a.apk) | 28,8 Mo | `90d9dfd5aaba07252a0a14780d858a4b12826a65a8bfd1a1fd9c5aff534da3c1` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4544' versionName='4.22-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.14, plus :

| Nouveauté | Ce qui change |
|---|---|
| **22 widgets pour l'écran d'accueil** (téléphone et tablette) | Ce qui passe sur tes chaînes (En ce moment, Ce soir à la TV, Ça commence bientôt, Sport live, Séries à suivre…), et la TV pilotée sans ouvrir l'appli : télécommande, zappeur, minuteur, Continuer sur la TV, Dis-le à ta TV, Réveil TV, le duel de ce soir… Les widgets qui pilotent la TV passent par le lien chiffré de « Sur la TV » : même code de synchronisation sur le téléphone et la TV. |
| **Écran Widgets** (Plus › Widgets) | Les 5 pour commencer, les 17 autres, un bouton « Ajouter » pour poser un widget sur l'écran d'accueil, et l'heure du coucher pour « Le bon film pour ce soir ». Noms des widgets traduits dans la liste d'Android. |
| **La chaîne repart au réveil de la box** (TV) | Si la box se met en veille pendant le direct (veille automatique de la Freebox Pop, par exemple), MUVIXA relance la chaîne quand tu la rallumes, au lieu de te laisser sur l'accueil ou le guide. Réglable : « Reprendre la chaîne au réveil ». |
| **Ouverture un peu plus rapide** | La base du guide s'ouvre pendant la lecture des catalogues, plus avant. Le journal détaille maintenant chaque étape de l'ouverture. |

Tests automatiques : 855 tests, tous réussis.
