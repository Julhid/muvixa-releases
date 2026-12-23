# MUVIXA Test 4.22.47 — petites box : le lecteur ne bloque plus l'écran au changement de chaîne, et une chaîne muette est réparée

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.47 contient toute la [4.22.46](../4.22.46/README.md) (Trakt refait, acteurs et réalisateurs, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`46a5f07`](https://github.com/Julhid/muvixa-app/commit/46a5f07) (branche `feature/4.22`). Code de version 4593.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.47-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.47/test/MUVIXA-Test-4.22.47-arm64-v8a.apk) | 31,9 Mo | `db4b23a9c79d9bf70b550feb5e5b8a508a7be718580a915a6149b42dcc6fe507` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.47-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.47/test/MUVIXA-Test-4.22.47-armeabi-v7a.apk) | 30,6 Mo | `e2a98c053166a01a7784e0721eaac262434c34c4da12b1cd5521b7a6afdbc5ff` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.47-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.47-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.47-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4593' versionName='4.22.47-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.46

| Changement | Ce qui change |
|---|---|
| **Petites box : le lecteur VLC ne se crée plus sur le fil de l'écran** | Sur une petite box (TV en mode léger : Freebox Pop, Fire TV Stick, Chromecast d'entrée de gamme…), la création du lecteur pouvait figer l'écran au changement de chaîne, jusqu'à plusieurs secondes dans un rapport. Le lecteur est maintenant créé à part, l'ancienne chaîne est coupée et arrêtée avant. Essayé le 23/12 sur une Freebox Pop : plus aucune ouverture lente à l'écran sur une centaine de changements, aucune création en échec ; en contrepartie le zapping y était un peu plus lent (334 ms au lieu de 281 ms en médiane). Rien ne change sur les téléphones, les tablettes et les box plus puissantes. |
| **Chaîne muette alors que l'image tourne** | Cas vu dans un rapport : le son est décodé mais rien ne sort, et la chaîne restait muette. Après une douzaine de secondes, la piste de son est re-sélectionnée ; si rien ne revient, la chaîne est rouverte. Jamais plus de trois réouvertures par heure pour cette raison, pour ne pas multiplier les connexions chez votre fournisseur. Ne concerne que le lecteur VLC en direct, quand le son est décodé par l'appli, et seulement sur un appareil où MUVIXA a déjà vu ce compteur de son fonctionner. |
| **Rapports plus parlants** | Le rapport dit comment le lecteur a été créé, combien de temps a pris chaque étape, et suit la réparation du son pas à pas. |

Ce que cette version ne règle pas encore : une image figée avec le son après plusieurs coupures du flux par le fournisseur ; une source qui n'envoie que le son (écran noir) et sur laquelle MUVIXA reste au lieu de passer à la suivante. Les deux sont identifiées et suivies.

À confirmer sur de vrais appareils : la création du lecteur à part a été essayée sur une seule box, dans une version d'essai antérieure ; la réparation de la chaîne muette n'a tourné sur aucun appareil. Tout est vérifié par des tests automatiques. Votre retour compte, surtout sur Fire TV Stick et Chromecast : un zapping devenu lent, une chaîne rouverte sans raison, ou au contraire un son revenu tout seul. Un rapport (Plus › À propos) juste après aide beaucoup.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 570 tests réussis (données, lecteur, écrans, captures), dont 184 nouveaux ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
