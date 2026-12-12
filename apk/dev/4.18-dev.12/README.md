# MUVIXA Test 4.18-dev.12 — fin des allers-retours entre sources, installation sans blocage

Douzième aperçu de la 4.18, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. Rien ne change sur le canal Dev (4.17-rc9), ni sur Google Play, ni sur la version stable (4.16).

Construite depuis le commit [`e7bfbaf`](https://github.com/Julhid/muvixa-app/commit/e7bfbaf) (branche `feature/4.18`). Code de version 4412.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.18-dev.12-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.12/test/MUVIXA-Test-4.18-dev.12-arm64-v8a.apk) | 29,8 Mo | `4d65b650634e2233dde8839f3ee75840e63c48e6f56eef12e025d3cdc711bd00` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.18-dev.12-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.18-dev.12/test/MUVIXA-Test-4.18-dev.12-armeabi-v7a.apk) | 28,5 Mo | `3247a19e6d562adcc80289410bd48be2090c2b80c8ffc0adcacfc252f1d8cbe9` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.18-dev.12-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.18-dev.12-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.18-dev.12-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4412' versionName='4.18-dev.12-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test` (jamais confondu avec MUVIXA), et plus d'autorisation d'installer des applis.

## Ce qu'il y a à essayer

Tout ce qui était dans la 4.18-dev.11 (partages réseau SMB et FTP, moins de gels sur le direct, lecteur gardé au zapping), plus :

| Nouveauté | Ce qui change |
|---|---|
| **Fin des allers-retours entre sources** | Quand une chaîne coupait sans arrêt, MUVIXA passait sur une autre source, puis revenait sur celle qui coupait, puis repartait… un gel toutes les 5 à 9 secondes. Désormais : un seul changement de source pour coupures toutes les 10 minutes, jamais de retour automatique vers une source qui coupe, et si la source de remplacement échoue, MUVIXA revient proprement sur la première au lieu de boucler. |
| **Installation sans blocage Play Protect** | Google Play Protect bloquait MUVIXA Test parce qu'elle avait le droit d'installer des applis (pour ses mises à jour). MUVIXA Test n'a plus ce droit : Plus › Mises à jour ouvre simplement cette page, tu télécharges et tu installes par-dessus. La MUVIXA habituelle ne change pas. |

> Si Play Protect bloque encore l'installation de cette version, touche « Plus d'infos » puis « Installer quand même » si le bouton est proposé. Sinon, désactive Play Protect le temps de l'installation et **réactive-le juste après**.

Pour aider : regarde une chaîne qui gelait souvent, et dis-moi si les gels ont diminué, en joignant un rapport (Plus › Aide et MUVIXA › Envoyer un rapport).

Tests automatiques : 753, tous réussis sur la machine de build (le banc du démarrage se lance à part).
