# MUVIXA Test 4.22.48 — accueil plus compact, suppression hors ligne plus simple à la télécommande, refus du fournisseur mieux gérés

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.48 contient toute la [4.22.47](../4.22.47/README.md) (lecteur créé à part sur les petites box, chaîne muette réparée, Trakt refait, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`0929aab`](https://github.com/Julhid/muvixa-app/commit/0929aab) (branche `feature/4.22`). Code de version 4594.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.48-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.48/test/MUVIXA-Test-4.22.48-arm64-v8a.apk) | 31,9 Mo | `c0cf43c008066f68a922ff4f93c14cfdd6c2f0d5571cd86791d7c734c7dd32d6` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.48-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.48/test/MUVIXA-Test-4.22.48-armeabi-v7a.apk) | 30,6 Mo | `22ca78472102c1a190f59e3ee9946b8a9a8b3c508d8352d9597d544ca89bcfab` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.48-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.48-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.48-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4594' versionName='4.22.48-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.47

| Changement | Ce qui change |
|---|---|
| **Accueil : les trois compteurs prennent moins de place** | Sur un écran large (TV, tablette), « Direct », « Films » et « Séries » étaient trois grands blocs presque vides. Chacun tient maintenant sur une ligne : l'icône, le nombre, le nom. Sur téléphone, rien ne change. |
| **Hors ligne : supprimer un téléchargement à la télécommande** | Dans la fenêtre d'un téléchargement, « Supprimer » est maintenant le premier bouton et il est sélectionné à l'ouverture ; viennent ensuite « Pause » ou « Reprendre », puis « Annuler ». |
| **Chaîne refusée par le fournisseur** | Quand une source refuse une chaîne alors que le compte se dit libre, MUVIXA réessaie après quelques secondes. Trois corrections : un refus ancien n'empêche plus de réessayer plus tard (le message d'arrêt pouvait s'afficher tout de suite) ; un nouvel essai ne part plus pendant que tu zappes vers une autre chaîne ; si une autre de tes sources propose la chaîne, MUVIXA y passe après un seul essai court. Le nombre de demandes envoyées à ton fournisseur n'augmente pas. |
| **Rapports plus exacts** | Le rapport écrit ce qui est observé (le refus, ce que le compte annonce, si une autre source existe) au lieu de supposer que l'ancienne connexion n'est pas encore libérée. |

Ce que cette version ne règle pas encore : une chaîne que ton fournisseur refuse et qu'aucune autre de tes sources ne propose reste refusée, MUVIXA ne peut que réessayer ; l'import des films et séries d'un gros portail qui repart de zéro quand il est interrompu (correction en cours de relecture) ; une image figée avec le son après plusieurs coupures du flux par le fournisseur ; une source qui n'envoie que le son. Tout cela est identifié et suivi.

À confirmer sur de vrais appareils : aucun de ces changements n'a encore tourné sur un appareil. Tout est vérifié par des tests automatiques. Votre retour compte toujours sur la 4.22.47 : un zapping devenu lent sur Fire TV Stick ou Chromecast, une chaîne rouverte sans raison, un son revenu tout seul. Un rapport (Plus › À propos) juste après aide beaucoup.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 585 tests réussis (données, lecteur, écrans, captures), dont 15 nouveaux ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
