# MUVIXA Test 4.22.27 — rapidité : accueil, zapping, actualisations

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.27 contient toute la [4.22.26](../4.22.26/README.md) (Guide TV dans Mon compte, serveurs DLNA, chaînes 4K trop lourdes, image absente, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`250784b`](https://github.com/Julhid/muvixa-app/commit/250784b) (branche `feature/4.22`). Code de version 4573.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.27-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.27/test/MUVIXA-Test-4.22.27-arm64-v8a.apk) | 30,1 Mo | `b0fae00c10edd65a2b5e791941e4e49fd5e117cde62d97d656d0a677023448f6` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.27-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.27/test/MUVIXA-Test-4.22.27-armeabi-v7a.apk) | 28,8 Mo | `ed2a873568026493a0146477303f62dc710c2c29c3cee18e4fa4d816502982e8` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.27-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.27-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.27-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4573' versionName='4.22.27-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.26

| Changement | Ce qui change |
|---|---|
| **Accueil plus tôt** | La liste de la dernière chaîne regardée est lue en premier. Si une autre liste traîne encore 0,8 s après elle, l'accueil s'affiche sans l'attendre ; elle se complète juste après. Sur la TV Qilive, une liste de 32 000 chaînes retardait l'accueil d'environ une seconde. |
| **Adresse retenue** | MUVIXA garde l'adresse du serveur de diffusion d'une chaîne pour y revenir sans repasser par le fournisseur. Chez un fournisseur qui la refuse deux fois d'affilée sans jamais l'accepter, elle n'est plus essayée (chaque refus coûtait une demande de plus). Chez un fournisseur qui l'accepte, elle est gardée 10 minutes au lieu de 2. Un serveur de diffusion qui ne répond plus est abandonné après 1,5 s. |
| **Lecteur gardé ou neuf** | Le lecteur de la chaîne précédente est gardé pour aller plus vite, mais sur certains appareils il est plus lent qu'un neuf (Galaxy A14 : 1,3 s contre 1,1 s). Quand les mesures le montrent (8 zappings de chaque, 150 ms d'écart), MUVIXA prend un lecteur neuf à chaque chaîne. Le rapport détaille maintenant l'écart. |
| **Chaîne suivante prête plus tôt** | Quand l'abonnement permet plusieurs connexions, la chaîne suivante se prépare 1,5 s après l'image, au lieu de 4 à 6 s après l'appui. En zappant vite, elle est enfin prête à temps. |
| **Moins de blocages** | Les mesures du zapping ne sont plus lues ni écrites sur le disque au moment où l'image apparaît (affichage figé relevé 12 fois dans les rapports). |
| **Films et séries** | Deux listes qui changent simplement de place ne relancent plus le tri de tous les films au démarrage, sauf si « un seul titre par film » est activé (Galaxy A14 : 5,7 s). |
| **Actualisation** | Une liste qu'on actualise depuis Sources continue si on quitte l'écran. Avant, elle s'arrêtait (65 s de téléchargement perdues sur une liste de 215 000 titres). |

Tests automatiques : lecteur, base des films, mesures, envoi vers la TV et écrans principaux réussis.
