# MUVIXA Test 4.22.33 — enregistrements sur les vieux NAS, retour du lecteur plus fiable

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.33 contient toute la [4.22.32](../4.22.32/README.md) (changement de source plus rapide quand le serveur refuse, plus d'écran noir à chaque chaîne, enregistrement à la main, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`7003a04`](https://github.com/Julhid/muvixa-app/commit/7003a04) (branche `feature/4.22`). Code de version 4579.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.33-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.33/test/MUVIXA-Test-4.22.33-arm64-v8a.apk) | 30,2 Mo | `3cd03a91eedaf01050ab0ef025a285b1526ef9fd6501016d05aafb41cf21468b` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.33-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.33/test/MUVIXA-Test-4.22.33-armeabi-v7a.apk) | 28,9 Mo | `7203110f55470f751d5ae2ffc2de2bd063f5596ab095eb5b1bd00911eb854248` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.33-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.33-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.33-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4579' versionName='4.22.33-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.32

| Changement | Ce qui change |
|---|---|
| **Enregistrer sur un vieux NAS** | « Tester et enregistrer » imite maintenant un vrai enregistrement (nom avec espaces et accents, écriture par gros morceaux). Si le serveur refuse les accents, les enregistrements prennent des noms simples. En cas d'échec, l'erreur exacte est notée dans le rapport. |
| **Retour du lecteur** | L'écran principal et le lecteur ne sont plus recréés quand l'affichage change (mode, couleurs) ; le lecteur non plus quand une télécommande ou un clavier se connecte. Si Android recrée quand même l'écran, la raison est notée dans le rapport (dont l'option développeur « Ne pas conserver les activités »). |
| **« Continuer »** | Appui long sur un titre : « Tout retirer » vide la rangée d'un coup, après confirmation. |
| **Téléchargements hors ligne** | Place manquante chiffrée : ce qu'il faut et ce qui reste. |
| **Langues audio** | Plus de recherche (ni d'erreur dans le journal) pour un épisode sans adresse HTTP. |

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : les 953 tests de la suite (données, lecteur, écrans, captures) réussis, dont 5 nouveaux. L'enregistrement sur un serveur SMB1 reste à confirmer sur une vraie box.
