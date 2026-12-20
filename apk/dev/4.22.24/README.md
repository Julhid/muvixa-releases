# MUVIXA Test 4.22.24 — vieux serveurs SMB sur accord, accueil simple proposé

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.24 contient toute la [4.22.23](../4.22.23/README.md) (émissions du direct dès l'ouverture, partages SMB des vieilles box, profils masqués, médiathèque du NAS, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`7fb816e`](https://github.com/Julhid/muvixa-app/commit/7fb816e) (branche `feature/4.22`). Code de version 4570.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.24-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.24/test/MUVIXA-Test-4.22.24-arm64-v8a.apk) | 30,1 Mo | `93792d09b79ac8b3bad466646404bcd548a41231fd226517a1a5f72c882a8ff1` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.24-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.24/test/MUVIXA-Test-4.22.24-armeabi-v7a.apk) | 28,8 Mo | `14f2254d05934428cc9f59b500843e0ca5c7df555582fabc7a63a67499425815` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.24-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.24-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.24-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4570' versionName='4.22.24-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.23

| Changement | Ce qui change |
|---|---|
| **Vieux serveurs SMB sur accord** | Quand un serveur de la maison ne connaît que l'ancien SMB1 (vieille box, ancien NAS), MUVIXA ne s'y connecte plus toute seule : elle explique que cette façon de se connecter est moins protégée et demande « Oui, c'est mon appareil » ou « Non ». L'accord vaut pour ce partage seulement. Les partages déjà acceptés en 4.22.6 à 4.22.23 restent tels quels. |
| **Accueil simple proposé** | Au premier lancement, MUVIXA demande « Quel accueil ? » : complet (direct, films, séries, guide), ou simple et en grand (les chaînes favorites ou la TNT en très grand). Le choix se change ensuite dans les réglages. |
| **Stabilité mieux mesurée** | Les ouvertures et les fermetures anormales vues au démarrage sont comptées une fois le choix des statistiques relu (avant, elles étaient perdues). |

Tests automatiques : toute la suite de l'appli (données, lecteur, écrans) réussie, à part les rendus d'écrans complets, trop longs pour cette machine.
