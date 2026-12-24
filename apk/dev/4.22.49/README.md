# MUVIXA Test 4.22.49 — CH+ et CH− dans le bon sens, import des gros portails repris là où il s'est arrêté

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.49 contient toute la [4.22.48](../4.22.48/README.md), plus les changements ci-dessous.

Construite depuis le commit [`bac68dd`](https://github.com/Julhid/muvixa-app/commit/bac68dd) (branche `feature/4.22`). Code de version 4595.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.49-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.49/test/MUVIXA-Test-4.22.49-arm64-v8a.apk) | 31,9 Mo | `00f332eda91250b5195c983206014904f7e4cec142cf5ddda4263dfffaa41fc6` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.49-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.49/test/MUVIXA-Test-4.22.49-armeabi-v7a.apk) | 30,6 Mo | `fa673f8d3efb68532ed907954b00175169cd2ef55fda52ffee6bcddfbac088a6` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.49-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.49-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.49-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4595' versionName='4.22.49-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.48

| Changement | Ce qui change |
|---|---|
| **Télécommande : CH+ et CH− étaient inversés** | CH+ faisait baisser le numéro de chaîne et CH− le faisait monter. CH+ va maintenant au numéro supérieur et CH− au numéro inférieur, dans le lecteur comme dans le guide (où CH+ descend vers les numéros supérieurs). Les flèches haut et bas ne changent pas. |
| **Gros portails : l'import des films et séries reprend là où il s'est arrêté** | Sur un portail avec des dizaines de milliers de films, l'import dure parfois des heures. S'il était interrompu (appli mise en arrière-plan, TV en veille), tout était perdu et la source restait à « 0 films / 0 séries ». Chaque catégorie lue en entier est maintenant gardée : à la reprise, seules les catégories manquantes sont redemandées, et la reprise se fait toute seule au lancement suivant. Les films et séries apparaissent quand l'import est allé au bout. |
| **Pages perdues signalées** | Une page que le portail ne renvoie pas n'est plus ignorée en silence : la catégorie est notée incomplète, ses titres déjà connus sont gardés, et elle est redemandée plus tard (jamais tout de suite, pour ne pas charger ton fournisseur). |
| **État de l'import affiché** | Sous les compteurs de la source : « Films et séries : import en cours, N titres lus » ou « import incomplet, reprise à la prochaine actualisation », au lieu d'un « 0 films » trompeur. |
| **Portail en panne : les chaînes ne disparaissent plus** | Si le portail accepte la connexion mais ne renvoie aucune chaîne, MUVIXA garde le catalogue tel qu'il est et affiche l'erreur. |

Limites connues : la reprise se fait par catégorie, pas par page ; une catégorie énorme interrompue avant sa fin est relue en entier. Pendant un premier import, les titres ne s'affichent pas au fur et à mesure.

Ce que cette version ne règle pas encore : une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée avec le son après plusieurs coupures du flux ; une source qui n'envoie que le son. Tout cela est identifié et suivi.

À confirmer sur de vrais appareils : aucun de ces changements n'a encore tourné sur un appareil. Si tu as une télécommande avec les touches CH+ et CH−, ou un gros portail qui restait à 0 film, ton retour compte. Un rapport (Plus › À propos) juste après aide beaucoup.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 652 tests réussis (données, lecteur, écrans, captures), dont 67 nouveaux ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
