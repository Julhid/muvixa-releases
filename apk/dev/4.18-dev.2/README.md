# MUVIXA Test 4.18-dev.2 — gros catalogues : démarrage et stockage

Deuxième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test 4.18-dev.1 si tu l'as. Rien ne change sur le canal Dev (qui reste sur la 4.17-rc4), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`e534ab7`](https://github.com/Julhid/muvixa-app/commit/e534ab7) (branche `feature/4.18`). Code de version 4401.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.2-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.2/test/MUVIXA-Test-4.18-dev.2-arm64-v8a.apk) | 29,7 Mo | `118dbfdf4259993aefb81471e0a9395f31e81e44f42ece4c3dc646b72beb7e11` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.2-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.2/test/MUVIXA-Test-4.18-dev.2-armeabi-v7a.apk) | 28,5 Mo | `43d8be9276b59ea8c3d1882fc143429561e26fa5ad125e53937e873160e8d25f` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.2-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.2-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.2-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4401' versionName='4.18-dev.2-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), alignement correct, paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA).

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.1 (menu de la TV, touche Retour, réglages repliables, pause du direct, générique, recherche, catégories masquées), plus :

| Nouveauté | Ce qui change |
|---|---|
| **Démarrage des gros catalogues** | Au lancement, seules les chaînes et la liste des catégories sont relues ; les films et séries d'un genre écarté ne sont plus décodés. |
| **Rangement du direct** | Catégories intelligentes, numéros et versions des chaînes calculés plus vite : 2,3 fois plus rapide sur 129 600 chaînes (machine de test). |
| **Stockage** | Base des films et séries 31 % plus petite (mesuré sur 20 000 titres), compactée plus tôt ; ancien cache d'affiches « image_cache » effacé au ménage quotidien. |
| **Recherche** | Quand rien ne correspond exactement : « Rien d'exact pour… : voici les résultats approchants ». |

Les chiffres viennent de la machine de test : les vrais gains sur ta box se lisent dans **Sources & réglages › Stockage** et dans le rapport de diagnostic (ligne « Stockage », avec maintenant le détail des catalogues).

Tests automatiques : 724, tous réussis sur la machine de build.
