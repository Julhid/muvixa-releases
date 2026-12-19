# MUVIXA Test 4.22.14 — la médiathèque du NAS

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.14 contient toute la [4.22.13](../4.22.13/README.md) (vidéos du NAS enchaînées, recherche des partages, codes plus faciles à taper, retour au dossier après une vidéo, zapping sans blocage, partages et favoris dans le menu, vidéos FTP à la suite, vieux NAS en SMB1, et toute la 4.22), plus la nouveauté ci-dessous.

Construite depuis le commit [`623696c`](https://github.com/Julhid/muvixa-app/commit/623696c) (branche `feature/4.22`). Code de version 4560.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.14-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.14/test/MUVIXA-Test-4.22.14-arm64-v8a.apk) | 30,1 Mo | `80d0ba707494d3741c958d98bafe568c46ec0a48567674080ef4ca74f24d258f` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.14-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.14/test/MUVIXA-Test-4.22.14-armeabi-v7a.apk) | 28,8 Mo | `8fbfafcd3b7eb9678eb331e0fd713471f3334b0b5b0019b18a8069ec504a664d` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.14-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.14-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.14-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4560' versionName='4.22.14-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.13

| Nouveauté | Ce qui change |
|---|---|
| **Médiathèque du NAS** | Nouveau bouton « Médiathèque » sur chaque partage réseau. MUVIXA parcourt le partage et range ses vidéos en **Films** et **Séries**, avec affiche, résumé, note et genres (les mêmes fiches que pour les films des sources). Les films sont reconnus d'après le nom du fichier (« Le Grand Bleu (1988).mkv », « Inception.2010.1080p.mkv »…) ; en double, le plus gros fichier est gardé. Les épisodes sont reconnus d'après leur nom (S01E02, 1x02, « Saison 1 Épisode 2 ») ou leur dossier (« Série / Saison 1 / E02.mkv ») et rangés par saison. Sur la page d'une série, les épisodes vus ou en cours sont marqués, « Lire » reprend au premier épisode pas fini et les suivants s'enchaînent. L'analyse est gardée sur l'appareil ; « Actualiser » la refait après avoir ajouté des vidéos. Les vidéos non reconnues restent dans « Autres vidéos », et « Dossiers » ramène à l'arborescence. |

Pour trouver les affiches, seul le titre reconnu (et l'année) est envoyé à la base de films, comme pour les films des sources : ni l'adresse du NAS, ni ses identifiants, ni le nom des dossiers.

Tests automatiques ciblés (reconnaissance des films et épisodes, regroupement, partages, traductions) : tous réussis.
