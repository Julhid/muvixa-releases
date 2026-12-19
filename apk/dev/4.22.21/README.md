# MUVIXA Test 4.22.21 — corrections pour les box (Quitter, partages SMB)

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.21 contient toute la [4.22.20](../4.22.20/README.md) (profils masqués, corriger une fiche de la médiathèque, mises à jour proposées dans l'appli, médiathèque du NAS, et toute la 4.22), plus les corrections ci-dessous.

Construite depuis le commit [`32b1504`](https://github.com/Julhid/muvixa-app/commit/32b1504) (branche `feature/4.22`). Code de version 4567.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.21-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.21/test/MUVIXA-Test-4.22.21-arm64-v8a.apk) | 30,1 Mo | `80f32cd1fb54e66dc41846cb3c7414d277adddd63de8eee9de2943d18128db6b` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.21-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.21/test/MUVIXA-Test-4.22.21-armeabi-v7a.apk) | 28,8 Mo | `17b2aa767696167504cf5089589d98032529ca34c8b8ca9794c6b25291ff885c` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.21-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.21-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.21-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4567' versionName='4.22.21-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.20

| Correction | Ce qui change |
|---|---|
| **Bouton « Quitter »** | Le bouton « Quitter » du menu (et de Plus, sur téléphone) demande maintenant « Quitter MUVIXA ? » quand « Confirmer avant de quitter » est coché, comme la touche Retour. Avant, il fermait l'appli sans rien demander (cacou13, box SFR). |
| **Partages SMB des vieux serveurs** | Quand un serveur ne parle que l'ancien SMB1 (box, vieux NAS), MUVIXA essaie aussi le port 139, que certains utilisent seul. Avant, la connexion échouait (« Failed to connect ») alors qu'un gestionnaire de fichiers y arrivait. |
| **Ajouter un partage** | La fenêtre défile : avec les appareils trouvés sur le réseau, « Tester et enregistrer » sortait de l'écran sur certaines TV. |

Tests automatiques ciblés (bouton Quitter, touche Retour, partages réseau, recherche sur le réseau) : tous réussis.
