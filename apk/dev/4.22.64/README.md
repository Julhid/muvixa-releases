# MUVIXA Test 4.22.64 — le résumé de tes matchs, et deux blocages de l'affichage en moins

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Elle contient toute la [4.22.63](../4.22.63/README.md) (le Sport Center), plus les changements ci-dessous.

Construite depuis le commit [`075500d`](https://github.com/Julhid/muvixa-app/commit/075500d) (branche `feature/4.22`). Code de version 4610.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.64-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.64/test/MUVIXA-Test-4.22.64-arm64-v8a.apk) | 32,1 Mo | `0f5ee2201e3b4b446c8534e505d79cbdc52e5fd051714dfff601ed8198af4fe2` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.64-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.64/test/MUVIXA-Test-4.22.64-armeabi-v7a.apk) | 30,8 Mo | `0a5a1ea75eb1b86db347bd82570584aff42bee576f92707ced705abfccfd0183` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Ce qui change depuis la 4.22.63

| Changement | Ce qui change |
|---|---|
| **Sport Center : le résumé de tes matchs** | Une notification résume les matchs des équipes que tu suis : chaque matin vers 9 h, ou le vendredi vers 18 h pour le week-end. Jamais de score. Coupé au départ : le réglage est dans Sport › Mes équipes. |
| **Rappels sportifs** | Un match avancé ou reculé de moins de 2 heures dans le guide gardait son rappel à l'ancienne heure : le rappel suit maintenant. Un rappel livré après le coup d'envoi dit « a commencé ». |
| **L'ouverture du lecteur n'attend plus le disque** | En ouvrant une chaîne, l'appli lit un petit fichier de réglages (la mémoire tampon apprise pour cette chaîne). Android charge ce fichier à sa première lecture, et celui qui le demande attend. Sur une box dont le disque était occupé à ranger le catalogue, l'écran est resté bloqué 3,1 secondes. Ces fichiers sont maintenant lus dès l'ouverture de l'appli, sur un fil à part. Et s'ils ne sont pas encore prêts quand tu ouvres une chaîne, le lecteur prend le réglage général au lieu d'attendre. |
| **VLC préparé hors de l'affichage** | La toute première création de VLC prépare tous ses modules : 2,1 secondes sur cette box, et cela se passait sur le fil de l'affichage, au premier P+ vers une chaîne lue par VLC. L'appli garde maintenant une instance de VLC en réserve, créée en avance sur un fil à part : les modules restent prêts, et la création suivante n'a plus ce travail à faire. Seulement sur les appareils d'au moins 1,5 Go où VLC a déjà servi ; la réserve est rendue si Android manque de mémoire. |

Les deux dernières lignes viennent d'une nuit d'essai de la 4.22.62 sur une box, en mode endurance : 11 heures, 90 changements de chaîne, aucun écran noir, aucun gel de l'affichage. Le diagnostic ajouté dans la 4.22.62 a montré ces deux blocages courts, juste avant, qui ne venaient pas du message d'erreur.

## Ce qui reste à confirmer ou à faire

- **Rien de cette version n'a encore tourné sur un appareil.**
- **VLC** : les essais automatiques ne peuvent pas créer un vrai VLC. Le gain sur son premier lancement n'est donc pas mesuré : il se lira dans le journal (« VLC : modules préparés en avance en … ms ») et dans la disparition, ou non, du blocage.
- **Message « Lecture impossible »** (revu dans la 4.22.62) : toujours pas essayé télécommande en main.
- **Résumé des matchs** : préparé pour trois jours au plus après la dernière ouverture de l'appli ; après un changement de fuseau horaire, les heures restent celles de l'ancien fuseau jusqu'à la prochaine ouverture ; l'affichage des notifications sur Android TV n'est pas vérifié.
- Toujours ouverts : l'accueil long à s'afficher à l'ouverture sur les box, les zappings les plus lents (un sur vingt dépasse 5 secondes sur la box d'essai), les fermetures par Android sur une TV à 1 Go, une image figée ou noire avec le son sur certaines chaînes H.264.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.64-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.64-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.64-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4610' versionName='4.22.64-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis, bibliothèques 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 933 tests, tous réussis ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
