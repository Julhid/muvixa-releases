# MUVIXA Test 4.18-dev.25 — un direct plus solide

Vingt-cinquième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev est en 4.17-rc14.

Construite depuis le commit [`660b130`](https://github.com/Julhid/muvixa-app/commit/660b130) (branche `feature/4.18`). Code de version 4425.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.25-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.25/test/MUVIXA-Test-4.18-dev.25-arm64-v8a.apk) | 29,8 Mo | `e440896edae852a7942b8d1affbfffd9f87e5c2decfc9b794fbbe9e9eb34e717` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.25-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.25/test/MUVIXA-Test-4.18-dev.25-armeabi-v7a.apk) | 28,6 Mo | `cf1f45bae094bbf4191439faac55c1f891e4569ff2a21bb9b70fe1296e52d73c` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.25-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.25-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.25-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4425' versionName='4.18-dev.25-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.24, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Serveur qui tourne en boucle** | Certaines chaînes (Gulli par exemple) renvoyaient pendant des minutes des images déjà vues : l'écran se figeait alors que des données arrivaient toujours. Après 20 secondes sans rien de neuf, MUVIXA reconnecte la chaîne d'elle-même. |
| **Fournisseur qui refuse** | Quand ton fournisseur refuse une connexion (trop d'écrans, limite atteinte), MUVIXA espace ses nouvelles tentatives (1, puis 5, puis 15 minutes) au lieu d'insister et d'aggraver le blocage. |
| **Rattrapage du direct** | Après 10 minutes sans coupure, si l'image a pris du retard sur le direct, ExoPlayer accélère imperceptiblement (2 à 3 %) jusqu'à le rattraper, puis revient à la vitesse normale. |

Tests automatiques : 785 tests, tous réussis.
