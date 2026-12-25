# MUVIXA Test 4.22.50 — les programmes dès l'ouverture, et l'heure à l'écran pendant la lecture

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

La 4.22.50 contient toute la [4.22.49](../4.22.49/README.md), plus les changements ci-dessous.

Construite depuis le commit [`7271965`](https://github.com/Julhid/muvixa-app/commit/7271965) (branche `feature/4.22`). Code de version 4596.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.50-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.50/test/MUVIXA-Test-4.22.50-arm64-v8a.apk) | 31,9 Mo | `3dbd5857cae38e2bc934c8ab4f22ff63c12edb8840bdb2e4f7e4083b38d67e4f` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.50-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.50/test/MUVIXA-Test-4.22.50-armeabi-v7a.apk) | 30,6 Mo | `39866877c119bc625bab885cb5f170c0d7436889349dfba1fb790e95bc81e6f1` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.50-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.50-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.50-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4596' versionName='4.22.50-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.49

| Changement | Ce qui change |
|---|---|
| **Les programmes dès l'ouverture, sur les petites box** | Sur une petite box, les programmes déjà enregistrés de tes favoris, de la TNT et de tes chaînes récentes n'étaient lus qu'après le rangement du catalogue (jusqu'à deux minutes avec beaucoup de sources), et parfois pas du tout de la session. Ils sont maintenant lus dès que l'accueil est affiché, sans attendre ni le rangement ni ton fournisseur. |
| **Heure à l'écran pendant la lecture** | Dans Plus › Sources & réglages › Lecture, « Heure à l'écran » : l'heure reste affichée par-dessus la vidéo quand les menus du lecteur ont disparu. Éteinte au départ. Tu choisis le coin, la taille, l'opacité, le format 12 ou 24 h, les secondes, la date, un fond sombre, et un léger déplacement de temps en temps pour ménager les écrans OLED. Quand les menus du lecteur sont affichés, elle se masque. |
| **Télécommande** | Le rapport note quel signal ta télécommande envoie pour P+ et P−, pour vérifier que le sens corrigé dans la 4.22.49 s'applique bien à ta box. |

Retiré par prudence : une retouche de la 4.22.49 sur l'import des portails (retrait du point de reprise quand une source est supprimée pendant son import), soupçonnée de rendre des tests instables ; le reste de la reprise des imports est inchangé.

Limites connues : l'heure n'a pas encore de bouton dans le lecteur ni de touche de télécommande, elle s'allume dans les réglages. Le guide n'est pas encore relu plus vite depuis ton fournisseur : ce qui change, c'est l'affichage de ce qui est déjà enregistré.

À confirmer sur de vrais appareils : aucun de ces changements n'a encore tourné sur un appareil. Si les programmes apparaissent plus vite à l'ouverture chez toi, ou pas, ton retour compte ; un rapport (Plus › À propos) juste après le lancement aide beaucoup.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 668 tests réussis (données, lecteur, écrans, captures), dont 16 nouveaux ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté pour cette version.
