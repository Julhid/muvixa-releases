# MUVIXA Test 4.22.58 — une mémoire du lecteur qui s'emballe n'est plus relancée en boucle

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.58 contient toute la [4.22.57](../4.22.57/README.md) (l'écran Films et Séries ne se fige plus quand le catalogue change), plus les changements ci-dessous.

Construite depuis le commit [`3f28a21`](https://github.com/Julhid/muvixa-app/commit/3f28a21) (branche `feature/4.22`). Code de version 4604.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.58-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.58/test/MUVIXA-Test-4.22.58-arm64-v8a.apk) | 32,0 Mo | `34697851072b4807f6c1cc9c723106ac5a7e18310837d32c6348a0d1bbc43fb4` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.58-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.58/test/MUVIXA-Test-4.22.58-armeabi-v7a.apk) | 30,7 Mo | `feb9a50e6ec86cb8ada7315c22480d9711367799d94b117dd70425e3c2c9650e` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.58-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.58-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.58-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4604' versionName='4.22.58-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.57

| Changement | Ce qui change |
|---|---|
| **Une mémoire du lecteur qui s'emballe n'est plus relancée en boucle** | Cas relevé : une chaîne en très haute définition sur un appareil dont les décodeurs ne la prennent pas. MUVIXA passait sur VLC, qui la décodait sans l'aide de l'appareil ; sa mémoire gagnait plus d'un gigaoctet en quelques dizaines de secondes, MUVIXA relançait le lecteur, et tout recommençait, jusqu'à la fermeture de l'appli par Android. Désormais la hausse est relevée toutes les 5 secondes (15 avant), et une version qui atteint la limite moins de 90 secondes après son ouverture, ou de nouveau moins de 5 minutes après une relance, n'est plus relancée : MUVIXA essaie une autre qualité de la chaîne s'il y en a une, sinon l'écrit clairement. Une hausse lente, elle, reste traitée comme avant (lecteur relancé). |
| **Seuil adapté à la mémoire réellement libre** | La limite était fixe : 40 % de la mémoire de l'appareil, 500 Mo au moins. Sur un appareil à 1 Go, elle n'était jamais atteinte avant la fermeture par Android. MUVIXA regarde maintenant aussi la mémoire libre de l'appareil : si le lecteur a gagné 300 Mo et que l'appareil approche de son seuil de mémoire basse, elle agit sans attendre. |
| **Sous pression, MUVIXA rend plus et mesure moins** | Quand Android réclame de la mémoire, la mémoire des bases de données est rendue en plus des images et des caches du catalogue. La mesure de la mémoire totale de l'appli, qui prend plusieurs secondes sur une petite TV et partait à chaque demande d'Android (plusieurs par seconde dans les moments difficiles), est espacée : une par minute, une toutes les cinq minutes sur les petits appareils. Sur Android 14 et plus, où l'appli n'est plus prévenue quand la mémoire manque pendant qu'elle est à l'écran, elle le relève elle-même (au plus une fois par minute). |

Mesuré dans les essais automatiques (sur notre machine de test, pas sur un appareil) :

- emballement rejoué avec les chiffres du rapport reçu : arrêt à 535 Mo après 10 secondes, au lieu de 1 480 à 1 515 Mo relevés sur l'appareil ;
- 500 demandes de mémoire d'Android en 10 secondes : 1 mesure coûteuse au lieu de 500 ;
- images décodées en mémoire ordinaire (plafond des fichiers ouverts de la 4.22.54) : 3 000 logos passés par le cache, jamais plus de 600 Ko gardés pour un budget de 655 Ko. Le plafond ne déplace donc pas le problème vers la mémoire ;
- deux heures simulées de lecture à mémoire haute mais stable : aucune relance.

Rien ne change pour la lecture elle-même. Pas encore essayé sur un appareil de notre côté.

Ce que cette version ne règle pas encore : les fermetures par Android sur une TV à 1 Go quand c'est l'appareil entier qui manque de mémoire (MUVIXA y occupe déjà moins de 90 Mo) ; un accueil bloqué une à deux secondes à l'ouverture sur ces mêmes appareils ; une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée ou noire avec le son sur certaines chaînes H.264 ; une source qui n'envoie que le son. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 815 tests (données, lecteur, écrans, captures), tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
