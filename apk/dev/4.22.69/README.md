# MUVIXA Test 4.22.69 — Mes chaînes, Match du soir, et un avis avant de lancer un film que l'appareil lira mal

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.9.

Elle contient toute la [4.22.68](../4.22.68/README.md), plus les changements ci-dessous.

Construite depuis le commit [`dce4c7a5`](https://github.com/Julhid/muvixa-app/commit/dce4c7a5) (branche `feature/4.22`). Code de version 4615.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.69-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.69/test/MUVIXA-Test-4.22.69-arm64-v8a.apk) | 32,3 Mo | `8d2f62eaf8005aa1259f20a8fd451646f013e4c7ee9d9ee237c0192e86e494f8` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.69-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.69/test/MUVIXA-Test-4.22.69-armeabi-v7a.apk) | 31,0 Mo | `b17b674bde7ea3535afe7f09fb8d73f18cb5d81136816ba8d55890b1db11b886` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Ce qui change depuis la 4.22.68

| Changement | Ce qui change |
|---|---|
| **Mes chaînes** | Dans Ma liste : jusqu'à six chaînes à thème par profil, composées avec les films de tes sources, chacune avec son programme sur 8 heures. Tu peux rejoindre le film en cours ou le prendre depuis le début. Un film rejoint en cours ne change ni ta position de lecture ni « vu ». « Ma chaîne » reste comme avant. |
| **Match du soir** | Dans Ma liste, pour les soirs où tu hésites : une envie, un temps disponible, quatre films, deux demi-finales et une finale. La raison de chaque proposition est affichée, et rien n'est enregistré. |
| **Avis avant la lecture d'un film** | Sur la fiche d'un film, MUVIXA prévient quand l'image annoncée par le serveur ne passe pas par les décodeurs de ton appareil, et propose la version adaptée d'une autre source quand il y en a une. C'est un avis, jamais un blocage, et il ne demande rien de plus au serveur quand tout va bien. |
| **Positions de lecture mieux protégées** | Lors d'un envoi sur la TV, avec les portails, et quand le lecteur change de source en route. |
| **Sport Center depuis ton téléphone** | Déjà dans la 4.22.68 côté appli ; l'onglet Sport de la télécommande du téléphone et le bloc Sport de Mon espace sont en ligne depuis le 29/12. |

## Ce qui reste à confirmer ou à faire

- **Rien de cette version n'a encore tourné sur un appareil.**
- **Mes chaînes** : créer une chaîne, « Rejoindre en cours », « Depuis le début », à la télécommande et au doigt ; vérifier que la position du film n'a pas bougé après un passage en cours.
- **Match du soir** : tout le parcours à la télécommande.
- **Avis avant la lecture** : à voir sur un film que l'appareil ne sait pas décoder ; nous n'en avons pas eu sous la main.
- **« Continuer sur la TV »** depuis un téléphone : la position reprise sur la TV.
- **Sport depuis le téléphone**, **Mon forfait**, **favoris d'une autre appli** (4.22.68), **favoris à la première synchronisation** (4.22.66) : toujours pas confirmés sur un appareil.
- Toujours ouverts : une image figée avec le son sur certaines chaînes, le plus souvent juste après une coupure du flux (réparée seule en une dizaine de secondes), les fermetures par Android sur une TV à 1 Go, et des changements de source trop rapprochés quand un serveur coupe sans arrêt.

MUVIXA utilise Trakt mais n'est ni approuvé ni certifié par Trakt.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.69-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.69-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.69-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4615' versionName='4.22.69-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis, bibliothèques 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 2 123 tests réussis sur l'ensemble, chaque classe de test contrôlée comme exécutée. La suite complète a tourné sur ce code ; depuis, seuls des documents ont changé. Aucun essai sur appareil de notre côté pour cette version.
