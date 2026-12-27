# MUVIXA Test 4.22.60 — la surveillance de la mémoire ne dérange plus une lecture qui tient, et les émojis ne figent plus l'écran des chaînes

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.60 contient toute la [4.22.59](../4.22.59/README.md) (une image trop lourde pour l'appareil est reconnue avant d'être tentée), plus les changements ci-dessous.

Construite depuis le commit [`3e1eb1c`](https://github.com/Julhid/muvixa-app/commit/3e1eb1c) (branche `feature/4.22`). Code de version 4606.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.60-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.60/test/MUVIXA-Test-4.22.60-arm64-v8a.apk) | 32,0 Mo | `24bfa354e003ea9e8ab63df5c01c7eac7364827a9a64d950f12015fb01d993a1` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.60-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.60/test/MUVIXA-Test-4.22.60-armeabi-v7a.apk) | 30,7 Mo | `4393aa85bcd225b046ecd966ef103854b04532b87a54477d4b47b3ef00ca2bc8` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.60-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.60-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.60-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4606' versionName='4.22.60-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.59

Cette version vient d'une relecture des 4.22.58 et 4.22.59 : dans trois cas, la surveillance de la mémoire pouvait écarter une lecture qui tenait. Aucun n'a été signalé ; ils sont corrigés avant.

| Changement | Ce qui change |
|---|---|
| **Un palier de mémoire n'est plus une raison d'agir** | La surveillance n'intervient que si la mémoire du lecteur monte encore (sur les deux derniers relevés, ou régulièrement sur une minute). Une lecture qui garde beaucoup de mémoire mais reste stable est laissée tranquille, même au-dessus du seuil, même sur un appareil qui a peu de mémoire libre. Avant, elle pouvait être relancée, puis écartée comme « trop lourde ». |
| **La mémoire libre n'écarte plus un essai, sauf sur les petits appareils** | Sur un téléphone ou une box de plus de 2 Go, la mémoire libre ne dit pas ce qu'Android peut encore libérer : elle ne sert plus à refuser un essai. Sur les appareils de 2 Go et moins, l'essai n'a pas lieu si les images qu'un décodage garde (24) ne tiennent pas dans la mémoire libre. |
| **Un emballement doit durer 15 secondes pour être retenu comme tel** | Trois relevés de suite au lieu de deux : des réserves d'images longues à remplir ne sont plus prises pour un emballement. |
| **Seul un emballement rapide prouve qu'une image est trop lourde** | Une hausse lente (une fuite) écarte la version jusqu'à la fermeture de l'appli, mais rien n'est retenu pour 30 jours. |
| **Réévaluation après mise à jour** | Ce qui a été retenu comme trop lourd est oublié dès que le lecteur VLC embarqué ou le système de l'appareil change : un nouvel essai, surveillé, dit si c'est toujours vrai. Une simple mise à jour de MUVIXA ne remet rien en question. |
| **Petits appareils : la hausse est examinée plus tôt** | 300 Mo de plus ne sont jamais atteints sur un appareil à 1 Go avant qu'Android ferme l'appli : la hausse y est examinée dès 120 Mo (un huitième de la mémoire de l'appareil). |
| **VLC choisi à la main** | Le choix est toujours respecté, y compris après « Réessayer » ; la surveillance d'urgence reste active et arrête un emballement sans relance automatique. |
| **Les émojis des noms ne figent plus l'écran des chaînes** | La première fois qu'un émoji (un drapeau, le plus souvent) est affiché, la bibliothèque d'affichage vérifie si la police de l'appareil sait le dessiner. Sur une petite box, un écran qui en montre beaucoup d'un coup se figeait plusieurs secondes. Ces vérifications sont faites d'avance, quelques secondes après l'ouverture, hors de l'affichage. Rien ne change à ce qui est affiché. |
| **Blocages mieux situés** | Quand l'appli n'était pas elle-même au travail pendant un blocage, le journal ajoute les deux appels les plus proches. |

Mesuré dans les essais automatiques (sur notre machine de test, pas sur un appareil) :

- lecture stable à 850 Mo sur un appareil à 2 Go, et palier à +350 Mo sur un appareil à court de mémoire : arrêtées par les règles de la 4.22.58, laissées tranquilles deux heures par celles-ci ;
- emballement rejoué avec les chiffres du rapport reçu : arrêt à 770 Mo après 15 secondes (1 480 à 1 515 Mo relevés sur l'appareil avant la 4.22.58 ; 535 Mo après 10 secondes dans la 4.22.59, au prix des faux positifs ci-dessus) ;
- fuite de 2 Mo par seconde sur un appareil à 1 Go : lecteur relancé à 180 Mo, au lieu de jamais ;
- le gain sur les émojis ne peut pas être mesuré hors d'un appareil : le journal note désormais le temps passé à ces vérifications hors de l'affichage.

Pas encore essayé sur un appareil de notre côté.

Ce que cette version ne règle pas encore : les fermetures par Android sur une TV à 1 Go quand c'est l'appareil entier qui manque de mémoire ; un accueil bloqué une à deux secondes à l'ouverture sur les petits appareils (cause pas encore prouvée) ; une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose ; une image figée ou noire avec le son sur certaines chaînes H.264 ; une source qui n'envoie que le son. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 837 tests (données, lecteur, écrans, captures), tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
