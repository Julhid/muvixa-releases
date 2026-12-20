# MUVIXA Test 4.22.26 — Guide TV dans Mon compte, ouverture sur la TV choisie

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.26 contient toute la [4.22.25](../4.22.25/README.md) (serveurs DLNA, chaînes 4K trop lourdes, image absente, vieux serveurs SMB sur accord, accueil simple, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`045af90`](https://github.com/Julhid/muvixa-app/commit/045af90) (branche `feature/4.22`). Code de version 4572.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.26-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.26/test/MUVIXA-Test-4.22.26-arm64-v8a.apk) | 30,1 Mo | `c26190c6908f8641f202cd9c5931a404214ed38152fa47eaaa1d73f7ad7fc71e` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.26-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.26/test/MUVIXA-Test-4.22.26-armeabi-v7a.apk) | 28,8 Mo | `37e093b4cf6555a868927d4de16203273f085247196c07f53ae8ec9ce883224b` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.26-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.26-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.26-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4572' versionName='4.22.26-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.25

| Changement | Ce qui change |
|---|---|
| **Guide TV dans Mon compte** | Sur muvixa.app, Mon compte › Réglages de mes appareils › Guide TV : ce qui passe en ce moment et ensuite sur les chaînes favorites et la TNT, avec une recherche. « Regarder » ouvre la chaîne sur la TV ou la box choisie, si MUVIXA y est ouverte ou en écoute (« Recevoir les vidéos même fermée »). « Enregistrer… » mène à l'onglet Enregistrer, sur cette chaîne. |
| **Une seule TV visée** | À partir de cette version, seule la TV choisie ouvre la chaîne ; les autres TV allumées l'ignorent. Celles qui ont une version plus ancienne l'ouvrent aussi : la page le signale. |
| **Chaîne retrouvée par son nom** | Si la TV n'a pas la chaîne sous le même identifiant (autre source, catégorie non importée), elle ouvre la chaîne du direct qui porte le même nom. |

Tests automatiques : lecteur, données, partages réseau, envoi vers la TV et écrans principaux réussis.
