# MUVIXA Test 4.22.29 — vos retours du forum, gros catalogues plus rapides

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.29 contient toute la [4.22.28](../4.22.28/README.md) (audit : guide TV, démarrage, fiabilité des fournisseurs, DLNA, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`1cb080f`](https://github.com/Julhid/muvixa-app/commit/1cb080f) (branche `feature/4.22`). Code de version 4575.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.29-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.29/test/MUVIXA-Test-4.22.29-arm64-v8a.apk) | 30,1 Mo | `90d896604059c11ef20cc8ae2d652ed647770c5a2294e78e56ebb6bb53fb238e` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.29-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.29/test/MUVIXA-Test-4.22.29-armeabi-v7a.apk) | 28,9 Mo | `c936cb6ff19ddee0e03d4652b4b7895f7191932dd42f4793974ecaf1b4f0ab1f` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.29-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.29-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.29-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4575' versionName='4.22.29-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.28

| Changement | Ce qui change |
|---|---|
| **Téléphone tourné** | En passant de la hauteur à la largeur, chaque écran garde ce qu'on y avait choisi : catégorie du direct, recherche tapée, position des listes. Avant, Direct › Ciné et séries revenait sur TNT. |
| **Recherche** | Des filtres sous le champ : Chaînes, Films, Séries, Guide TV, avec le nombre de résultats de chacun. Seuls ceux qui ont des résultats s'affichent. |
| **« Reprendre » à l'accueil** | Le grand bandeau du dernier titre regardé a un bouton « Retirer », et la carte « Reprendre là où tu t'es arrêté » se retire d'un appui long. Un nouveau réglage masque « Reprendre » et « Continuer » à l'accueil (Sources & réglages, et Mon compte sur muvixa.app). |
| **Liste des chaînes pendant la lecture** | Elle se prépare hors de l'écran : sur un catalogue de 47 000 chaînes, l'ouvrir figeait l'image près de 2 secondes. La catégorie de la chaîne en cours s'affiche tout de suite. |
| **Gros catalogues** | Les catégories intelligentes (Sports, Info, TNT…) et le regroupement des versions d'une chaîne (HD, FHD, 4K) ne sont plus recalculés à chaque actualisation. Mesuré sur 48 000 chaînes : catégories intelligentes environ 5 fois plus rapides et regroupement des versions environ 7 fois plus rapide dès la deuxième fois. |
| **Démarrage et zapping** | Le code de la lecture et du premier lancement fait partie de ce qu'Android compile à l'avance, au lieu de l'être au fil de l'eau. Le gain reste à mesurer sur les appareils. |
| **Rapport de diagnostic** | Il indique les profils (sans leurs noms) et, après une synchronisation, les sources du compte qui n'ont pas été ajoutées et pourquoi. |

Tests automatiques : les 921 tests de la suite (données, lecteur, écrans, captures) réussis, avec un test ajouté pour chaque correction.
