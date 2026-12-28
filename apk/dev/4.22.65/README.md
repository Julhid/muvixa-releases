# MUVIXA Test 4.22.65 — un accueil qui n'attend plus pour rien

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Elle contient toute la [4.22.64](../4.22.64/README.md), plus le changement ci-dessous.

Construite depuis le commit [`cbed373c`](https://github.com/Julhid/muvixa-app/commit/cbed373c) (branche `feature/4.22`). Code de version 4611.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.65-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.65/test/MUVIXA-Test-4.22.65-arm64-v8a.apk) | 32,1 Mo | `572a2ccd268adfb0a3ab79d28717cb020b551e99154f86a722a9636e6f2db1cc` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.65-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.65/test/MUVIXA-Test-4.22.65-armeabi-v7a.apk) | 30,8 Mo | `30449013b01467b32ccbb9242f3b83c1effc4bab2480e94499aff0c68df137e0` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Ce qui change depuis la 4.22.64

| Changement | Ce qui change |
|---|---|
| **L'accueil n'attend plus les autres sources pour rien** | À l'ouverture, MUVIXA lit d'abord la source de ta dernière chaîne, puis laisse 0,8 seconde aux autres pour arriver, afin de ne ranger le catalogue qu'une fois. Sur une box avec plusieurs gros abonnements, les autres sources mettent bien plus longtemps : cette attente retardait l'accueil sans rien apporter. L'appli retient maintenant, à chaque démarrage, si les autres sources sont arrivées à temps. Si ce n'était pas le cas, elle n'attend plus au démarrage suivant. Le gain se voit donc **à partir du deuxième démarrage** après la mise à jour. |
| **Mise à jour depuis la 4.20 : vérifiée par des tests** | Rien ne change pour toi dans cette version Test. De notre côté, des données écrites par la vraie 4.20.9 (sources, réglages, favoris, historique, reprises, profils, rappels, licence) sont maintenant relues et réécrites par la 4.22 dans les tests automatiques, avant que la 4.22 ne remplace un jour la version stable. |

Mesure de départ, sur une box avec 12 sources : accueil affiché en 5,0 secondes, dont 0,8 seconde de cette attente. Le gain réel n'est pas encore mesuré sur un appareil.

## Ce qui reste à confirmer ou à faire

- **Rien de cette version n'a encore tourné sur un appareil.**
- **Accueil** : à comparer dans le journal (« Accueil affiché après … en X s ») entre le premier et le troisième démarrage.
- **Blocages de la 4.22.64** (ouverture du lecteur, premier passage sur VLC) : les préparations en avance sont bien visibles dans un premier journal de box, mais aucun zapping n'y figure encore.
- **Message « Lecture impossible »** (revu dans la 4.22.62) : toujours pas essayé télécommande en main.
- **Rangement du catalogue en arrière-plan** : sur une box avec 41 000 titres, il prend encore plus de deux minutes et revient trop souvent. Pas corrigé dans cette version.
- Toujours ouverts : l'accueil long à s'afficher sur les box, les fermetures par Android sur une TV à 1 Go, une image figée ou noire avec le son sur certaines chaînes H.264.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.65-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.65-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.65-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4611' versionName='4.22.65-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis, bibliothèques 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 946 tests, tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
