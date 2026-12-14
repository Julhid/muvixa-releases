# MUVIXA Test 4.21-dev.2 — guide sur 7 jours, guides gratuits par pays, « Où enregistrer » depuis Mon espace

Deuxième aperçu de la 4.21, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable reste la 4.20.1.

Construite depuis le commit [`90cd487`](https://github.com/Julhid/muvixa-app/commit/90cd487) (branche `feature/4.18`). Code de version 4522.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.21-dev.2-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.2/test/MUVIXA-Test-4.21-dev.2-arm64-v8a.apk) | 29,8 Mo | `441895386bde46795469d399f866eb083536e83aaa2e562283bd71d3c4099fb1` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.21-dev.2-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.21-dev.2/test/MUVIXA-Test-4.21-dev.2-armeabi-v7a.apk) | 28,6 Mo | `ece86358294dfeea5563ce56d7ea3d57d840f8aee1c95607af3979cfa672c61b` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.21-dev.2-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.21-dev.2-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.21-dev.2-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4522' versionName='4.21-dev.2-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.21-dev.1, plus :

| Nouveauté | Ce qui change |
|---|---|
| **Guide sur 7 jours** | Quand ton guide les fournit, les programmes vont jusqu'à 7 jours. Au-delà de 36 h, ils sont rangés sur le stockage et jamais gardés en mémoire : les petites box ne sont pas plus chargées. Sur téléphone, le programme d'une chaîne jour par jour propose les jours suivants, et la recherche trouve les émissions de toute la semaine. |
| **Guide gratuit par pays** | Dans les réglages d'une source (Modifier), une rangée de pays : un toucher ajoute le guide gratuit d'open-epg.com (2 jours) en complément. Ton guide reste prioritaire, le guide gratuit comble les chaînes sans programme. Il est téléchargé au plus une fois par jour, comme le demande le site. |
| **« Où enregistrer » depuis Mon espace** | Sur muvixa.app, Mon espace › Enregistrer une émission : quand l'appareil a plusieurs destinations prêtes (appareil, clé USB, NAS, serveur FTP, cloud), tu choisis où va l'enregistrement. Seuls le nom de la destination et son dossier sont envoyés, jamais d'identifiant ni de mot de passe. |

Tests automatiques : 809 tests, tous réussis.
