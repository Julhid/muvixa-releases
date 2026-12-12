# MUVIXA Test 4.18-dev.4 — ouverture plus rapide, zapping en rafale, langues

Quatrième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test 4.18-dev.3 si tu l'as. Rien ne change sur le canal Dev (4.17-rc8), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`e5d4f81`](https://github.com/Julhid/muvixa-app/commit/e5d4f81) (branche `feature/4.18`). Code de version 4404.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.4-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.4/test/MUVIXA-Test-4.18-dev.4-arm64-v8a.apk) | 29,7 Mo | `f83841a4d7b4473f34896d6c0f3cd04a9ac2fa1f7bf7ddc304cfd2f993c8a1c9` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.4-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.4/test/MUVIXA-Test-4.18-dev.4-armeabi-v7a.apk) | 28,5 Mo | `17a44d5ba6c2a0f2a02ed222e9806b3d503fb989f3dd66cf25162f4247aee2ff` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.4-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.4-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.4-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4404' versionName='4.18-dev.4-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA).

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.3 (mémoire du direct, serveurs qui coupent, Hors ligne), plus :

| Nouveauté | Ce qui change |
|---|---|
| **Ouverture plus rapide** | Les catégories et les rangées des films (Box-office, Nouveautés…) sont gardées d'un lancement à l'autre au lieu d'être recomptées sur toute la base. Banc d'essai (moitié du catalogue d'une Freebox Pop : 9 sources, 48 800 chaînes, 208 600 films et séries, sur la machine de test) : rangement jusqu'à l'accueil **449 ms → 33 ms**, travail après l'accueil **618 ms → 13 à 33 ms**. |
| **Grosses listes d'avant la 4.18** | Dès le premier lancement, seul le direct est relu aux lancements suivants (avant : tout le catalogue jusqu'à la prochaine actualisation). |
| **Zapping en rafale** | Appuis rapprochés ou touche maintenue : le nom de la chaîne visée s'affiche, seule la chaîne où l'on s'arrête est ouverte. Fini les refus du fournisseur sur un abonnement à une connexion. |
| **Fluidité** | Fonds flous plus légers (rien de recalculé à chaque image sur les petites box), rangement des films après une actualisation en priorité basse. La fluidité de chaque écran est maintenant mesurée dans les rapports (ligne « Fluidité »). |
| **Langues** | Audio et sous-titres retenus par série et par profil ; langues propres à chaque profil dans Sources & réglages. |
| **Sous-titres « Désactivés »** | Plus aucun sous-titre imposé par le flux. |
| **Quitter** | Ferme vraiment l'appli ; sur l'Accueil, la touche Retour propose bien « Quitter MUVIXA ? ». |

Les chiffres du banc viennent de la machine de test : sur ta box, le détail du démarrage est dans le rapport de diagnostic (lignes « DÉMARRAGE » et « Fluidité »). Envoie un rapport après deux ou trois ouvertures.

Tests automatiques : 740, tous réussis sur la machine de build (le banc du démarrage se lance à part).
