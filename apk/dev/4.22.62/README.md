# MUVIXA Test 4.22.62 — le message « Lecture impossible » ne retient plus la télécommande

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Version ciblée : la 4.22.62 contient toute la [4.22.61](../4.22.61/README.md) (protection d'urgence de la mémoire), plus une seule série de changements, autour du message d'erreur du lecteur et de ce qui se passe après une lecture qui échoue.

Construite depuis le commit [`388a165`](https://github.com/Julhid/muvixa-app/commit/388a165) (branche `test/4.22.62-p0` : la 4.22.61 et ce seul lot). Code de version 4608.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.62-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.62/test/MUVIXA-Test-4.22.62-arm64-v8a.apk) | 32,0 Mo | `3c6e9284e51cff2aa58a6d69620f73c860f5d120247287ed7629066f2ae4b75b` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.62-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.62/test/MUVIXA-Test-4.22.62-armeabi-v7a.apk) | 30,7 Mo | `82905d6aeaadd14fbb2b39faa235cb84e17e4f310941e66896a8b3bbb51afb33` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.62-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.62-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.62-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4608' versionName='4.22.62-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.61

Le point de départ : sur une box, le message « Lecture impossible » s'affichait avec ses choix (Réessayer, essayer avec l'autre lecteur, chaîne suivante…) et la télécommande ne permettait plus d'en sortir.

| Changement | Ce qui change |
|---|---|
| **Le message d'erreur ne reprend plus la main** | Quand le fournisseur demande d'attendre, le message affiche un compte à rebours, et son texte change donc chaque seconde. À chaque changement, le choix revenait sur « Réessayer » : « Chaîne suivante » et l'autre lecteur étaient inatteignables. Et juste après un changement de chaîne, la fenêtre ouverte avec OK se refermait à la seconde suivante. Le message est maintenant dessiné dans l'écran de lecture lui-même (plus de fenêtre à part, créée et détruite à chaque essai), le choix reste où tu l'as mis, et la télécommande est lue directement, sans dépendre de l'élément sélectionné. |
| **Toujours une sortie** | Message affiché : Retour le ferme, P+ et P− changent de chaîne, ◀ ▶ déplacent le choix, OK le valide. Un appui sur OK arrivé dans le tiers de seconde où le message apparaît ne valide rien (il visait ce qu'il y avait avant), et OK tenu enfoncé ne lance pas d'essais en rafale. |
| **Plus de tour en rond entre deux sources** | Ta source refuse la lecture, et la chaîne existe aussi chez une autre source dont le portail ne répond pas : MUVIXA affichait l'erreur de ce portail, et chaque nouvel essai refaisait le même tour chez les deux. Elle revient maintenant à la chaîne que tu regardais, avec son vrai motif et la suite prévue pour lui (nouvel essai espacé quand le fournisseur n'a pas encore libéré la connexion), et n'envoie plus d'office de chaîne vers ce portail pendant deux minutes. L'ouvrir toi-même reste possible à tout moment. |
| **Un portail muet ne retient plus l'écran** | La demande du lien de lecture à un portail est attendue 20 secondes au plus ; ensuite un message s'affiche. Pendant l'attente, la télécommande répond. Un nouvel essai pendant que la demande précédente traîne la réutilise : jamais deux demandes pour la même chaîne, et une réponse arrivée trop tard ne relance rien. |
| **Diagnostic des blocages** | Quand l'affichage reste bloqué, le journal dit en plus : l'état du lecteur, si le message d'erreur était affiché et quel choix était sélectionné, la dernière touche reçue, les fichiers ouverts, et si le fil d'affichage attendait un verrou. Chaque choix fait dans le message d'erreur est noté. |

Vérifié par les essais automatiques (écran de lecture réel, lecteurs remplacés par des doublures, configuration « télévision ») :

- le choix reste en place pendant le compte à rebours, et OK valide bien ce choix ;
- fournisseur muet ou lecteur qui ne répond plus : Retour ferme, P+ change de chaîne, « Quitter » ramène à l'accueil ;
- OK tenu ou martelé : une seule lecture lancée ; changements de chaîne rapides avec des pannes entre deux : jamais plus d'un lecteur en service ;
- portail qui ne donne pas de lien : retour à la chaîne regardée avec son message, portail redemandé seulement après deux minutes ;
- portail qui ne répond jamais : message au bout de 20 secondes, une seule demande en cours même après deux « Réessayer ».

**Ce n'est pas encore confirmé sur un appareil.** Ces essais vérifient la logique de l'écran et de la télécommande, pas un vrai décodage ni une vraie box. La cause trouvée dans le code explique un message dont on ne peut plus sortir ; elle n'est pas prouvée être la seule. Si l'écran se fige encore, un rapport envoyé juste après (Plus › À propos) contient maintenant de quoi trouver pourquoi.

Ce que cette version ne règle pas : une source qui refuse la lecture continue de la refuser (le message et les essais espacés sont là pour ça) ; les fermetures par Android sur une TV à 1 Go quand c'est l'appareil entier qui manque de mémoire ; un accueil bloqué une à deux secondes à l'ouverture sur les petits appareils (cause pas encore prouvée) ; une image figée ou noire avec le son sur certaines chaînes H.264 ; une source qui n'envoie que le son. Tout cela est identifié et suivi.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 859 tests (données, lecteur, écrans, captures), tous réussis ; chaque classe de test est contrôlée comme exécutée. Un groupe de tests de données est resté bloqué une fois (blocage propre à l'outil de test, sans rapport avec ce lot) et a été relancé seul : 251 tests réussis. Aucun essai sur appareil de notre côté pour cette version.
