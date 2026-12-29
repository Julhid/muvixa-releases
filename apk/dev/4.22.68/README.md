# MUVIXA Test 4.22.68 — le Sport Center depuis ton téléphone, tes favoris d'une autre appli, un forfait gratuit plus souple

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Elle contient toute la [4.22.66](../4.22.66/README.md), plus les changements ci-dessous. Il n'y a pas eu de Test 4.22.67.

Construite depuis le commit [`8311b674`](https://github.com/Julhid/muvixa-app/commit/8311b674) (branche `feature/4.22`). Code de version 4614.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.68-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.68/test/MUVIXA-Test-4.22.68-arm64-v8a.apk) | 32,2 Mo | `2b695ad4165857f1d1d8dc42e810d8236a5d567ad8fc608d5aadcd068ae1b7a5` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.68-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.68/test/MUVIXA-Test-4.22.68-armeabi-v7a.apk) | 30,9 Mo | `1bd898e82725a18776ecae0797fd71300cf4304ce02d75335e74eba633a35f21` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Ce qui change depuis la 4.22.66

| Changement | Ce qui change |
|---|---|
| **Le Sport Center depuis ton téléphone** | La télécommande du téléphone (le QR code de « Utiliser mon téléphone ») sait piloter le Sport Center de la TV : les matchs du moment avec la chaîne qui les diffuse chez toi, un match touché et la TV ouvre la chaîne, plus trois boutons (écran Sport, mosaïque des matchs en direct, panneau Sport). La même chose depuis Mon espace, sur le site. **La partie de l'appli est dans cette version ; l'onglet du téléphone et le bloc de Mon espace arrivent avec une mise à jour du site, pas encore en ligne.** |
| **Tes favoris d'une autre appli** | Ma liste › Importer une liste › Favoris d'une autre appli : fichiers M3U, XSPF, Enigma2, Kodi, JSON ou texte. Tu vois un aperçu, tu choisis, les doublons sont repérés, un rapport dit ce qui a été retrouvé, et tu peux annuler. |
| **Forfait gratuit plus souple** | « Utiliser ici à la place » pour changer d'appareil, une réinstallation sur le même appareil est reconnue, et un code d'aide à donner si tu as besoin d'un coup de main. |
| **Licence Premium** | Ta clé reste en place après un refus, elle revient seule après un renouvellement, et un bouton « Réactiver ma licence » est là au besoin. |
| **Trakt** | Une synchronisation coupée en route reprend sans rien perdre ni compter deux fois ; toutes les adresses du serveur sont essayées avant d'abandonner. |
| **Chaînes : moins de rangement pour rien** | Quand une actualisation ne change rien chez ton fournisseur (mêmes chaînes, mêmes films, mêmes réglages de la source), le catalogue est gardé tel quel au lieu d'être rangé de nouveau. Au moindre écart, tout se range comme avant. |
| **Statistiques anonymes** | Pour une nouvelle installation, les grandes étapes (première ouverture, première source, première lecture, utilisation régulière) sont comptées, sans identifiant ni contenu. Statistiques anonymes coupées : rien n'est noté. |

## Ce qui reste à confirmer ou à faire

- **Rien de cette version n'a encore tourné sur un appareil.**
- **Sport depuis le téléphone** : utilisable seulement quand le site sera à jour. À essayer alors : l'onglet Sport du téléphone relié à une box, un match touché, la mosaïque, le panneau ; et « Regarder » depuis Mon espace.
- **Mon forfait** : le bouton, le code d'aide, « Réactiver ma licence », à la télécommande et au doigt.
- **Favoris d'une autre appli** : l'import d'un vrai fichier venu d'une autre appli, à la télécommande et au doigt.
- **Rangement** : mesuré sur notre machine de construction seulement (60 000 chaînes, 20 000 films : 0,35 à 0,8 s de rangement évitées par actualisation). Les listes M3U lues par adresse ne sont pas encore concernées.
- **Favoris à la première synchronisation** (4.22.66), **accueil** (4.22.65), **blocages à l'ouverture du lecteur** (4.22.64) et **message « Lecture impossible »** (4.22.62) : toujours pas confirmés sur un appareil.
- Toujours ouverts : une image figée avec le son sur certaines chaînes, le plus souvent juste après une coupure du flux (réparée seule en une dizaine de secondes), les fermetures par Android sur une TV à 1 Go.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.68-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.68-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.68-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4614' versionName='4.22.68-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis, bibliothèques 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 2 042 tests réussis sur l'ensemble, chaque classe de test contrôlée comme exécutée. La suite complète a tourné sur ce code juste avant le changement du numéro de version (deux lignes) ; les tests qui lisent ce numéro ont été relancés après. Aucun essai sur appareil de notre côté pour cette version.
