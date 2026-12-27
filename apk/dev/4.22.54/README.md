# MUVIXA Test 4.22.54 — ce qui remplissait l'appli de fichiers ouverts est trouvé

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.54 contient toute la [4.22.53](../4.22.53/README.md) (VLC protégé quand trop de fichiers sont ouverts), plus les changements ci-dessous.

Construite depuis le commit [`fb6f8e3`](https://github.com/Julhid/muvixa-app/commit/fb6f8e3) (branche `feature/4.22`). Code de version 4600.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.54-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.54/test/MUVIXA-Test-4.22.54-arm64-v8a.apk) | 32,0 Mo | `281a4ee956dbecb7362ea98f052bfc2c64651233eead186e4cc8fcd95a3bf91a` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.54-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.54/test/MUVIXA-Test-4.22.54-armeabi-v7a.apk) | 30,7 Mo | `68c4117b4dcf34b726e22c2ba324bb6b582743d47b15e7f7cc718df3ae5f05aa` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.54-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.54-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.54-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4600' versionName='4.22.54-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.53

| Changement | Ce qui change |
|---|---|
| **Fichiers ouverts : la cause est trouvée, et elle est plafonnée** | La 4.22.53 empêchait VLC de fermer l'appli, sans dire pourquoi l'appli avait autant de fichiers ouverts. Un rapport reçu sur cette version l'a montré : chaque logo de chaîne et chaque affiche gardés en mémoire ouvrait un fichier, et il n'y avait aucune limite en nombre (361 après six minutes dans les affiches sur une box ; bien plus de 1 000 possibles sur un téléphone avec un gros catalogue). Désormais, au-delà de 600 fichiers ouverts, une nouvelle image est gardée d'une autre façon, qui n'ouvre aucun fichier. En dessous, rien ne change. Les images déjà affichées ne sont pas rechargées. |
| **Les rapports suivent les ressources de l'appli** | Nouvelle section « Ressources » : fichiers ouverts (nombre, maximum, familles), connexions, fils, mémoire, leur évolution sur une heure, les limites du système, les moteurs de lecture en cours et les dernières opérations avant une hausse. Une hausse anormale est notée dans le journal au moment où elle se produit. Aucun nom de fichier, de chaîne ou de fournisseur n'y figure. |
| **Son sans image : un rapport plus parlant** | Quand le son passe sans l'image, le journal note ce que le décodeur a fait des six secondes écoulées. C'est ce qui manquait pour comprendre ces cas. |

Où on en est sur ce sujet, sans rien enjoliver :

- **Identifié** : ce qui faisait fermer l'appli au lancement de VLC, et ce qui remplissait l'appli de fichiers ouverts.
- **Corrigé dans le code et vérifié par des essais automatiques** : le plafond sur les images, le choix du lecteur quand VLC présente un risque, et le fait que les connexions, les reprises après coupure et les mises à jour du guide rendent bien ce qu'elles ouvrent (neuf essais de tenue, fichiers ouverts mesurés avant et après).
- **Pas encore confirmé sur un vrai appareil** : rien de tout cela n'a tourné chez nous sur une box ou un téléphone. Ce sont vos rapports qui le diront, la section « Ressources » est faite pour ça.

Ce que cette version ne règle pas encore : une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée ou noire avec le son sur certaines chaînes H.264 ; une source qui n'envoie que le son ; un accueil lent sur Chromecast HD avec un très gros catalogue. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 786 tests (données, lecteur, écrans, captures), tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
