# MUVIXA Test 4.18-dev.17 — zapping, chaînes HLS illisibles, mesures plus fines

Dix-septième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur Google Play ni sur la version stable (4.16) ; le canal Dev reste en 4.17-rc12.

Construite depuis le commit [`f9ecd6e`](https://github.com/Julhid/muvixa-app/commit/f9ecd6e) (branche `feature/4.18`). Code de version 4417.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.17-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.17/test/MUVIXA-Test-4.18-dev.17-arm64-v8a.apk) | 29,8 Mo | `3f785af4c4a8862b40a42249dc2e3b37c92a0ad7c072d63511d125096fa9779d` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.17-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.17/test/MUVIXA-Test-4.18-dev.17-armeabi-v7a.apk) | 28,5 Mo | `b74b577e602504f32e6182d898fc3ac612c2c6c27019e3c18c2e137e55088486` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.17-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.17-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.17-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4417' versionName='4.18-dev.17-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.16, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Chaînes HLS illisibles relancées en .ts** | Quand ExoPlayer ne sait pas lire une chaîne en m3u8 sur une source au format automatique, MUVIXA la relance tout de suite en .ts avec ExoPlayer au lieu de passer sur VLC (2 à 3 s de plus), et la source repasse au .ts. |
| **Lecteur gardé plus souvent** | Passer d'une chaîne d'une source qui coupe (8 s d'avance d'image) à une chaîne normale recréait le lecteur : 2,0 s au lieu de 1,2 s sur un Galaxy Fold. Le lecteur est maintenant gardé, seul son démarrage s'adapte à la chaîne. |
| **Réseau du zapping détaillé** | La ligne Zapping des rapports dit où passe le temps de connexion : nom du serveur, ouverture de la connexion, attente de la réponse, chez le fournisseur et chez le serveur de diffusion. |
| **Petits blocages de l'affichage repérés** | Un blocage de 1,5 à 2,5 s est maintenant noté dans le journal avec l'endroit où il s'est produit (avant, seuls ceux de plus de 2,5 s l'étaient). |

Tests automatiques : 768, tous réussis sur la machine de build (le banc du démarrage se lance à part).
