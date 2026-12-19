# MUVIXA Test 4.22.7 — vieux NAS en SMB1

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.7 contient toute la [4.22.6](../4.22.6/README.md) (lecture FTP corrigée, guide plus riche, et toute la 4.22), plus la nouveauté ci-dessous.

Construite depuis le commit [`1adc621`](https://github.com/Julhid/muvixa-app/commit/1adc621) (branche `feature/4.22`). Code de version 4553.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.7-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.7/test/MUVIXA-Test-4.22.7-arm64-v8a.apk) | 30,1 Mo | `1f7709d213bbe48f19de6baad5789c02b87655b02b0c6c8728b317178a07fb44` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.7-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.7/test/MUVIXA-Test-4.22.7-armeabi-v7a.apk) | 28,8 Mo | `faf5fddb7d241cb6c682c2a64004c9373a54c5f5db8a6965b1306fb0c0d842c1` |

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.7-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.7-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.7-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4553' versionName='4.22.7-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.6

| Nouveauté | Ce qui change |
|---|---|
| **Vieux NAS en SMB1** | Certains anciens NAS ne parlent que l'ancienne version du partage Windows (SMB1) : MUVIXA refusait la connexion (« Failed to connect »), alors que Windows y accédait. Sur le réseau de la maison seulement (adresse 192.168…, 10…, nom sans domaine), MUVIXA réessaie maintenant en SMB1, et le partage s'en souvient. Les vidéos de ces partages sont lues par MUVIXA puis passées au lecteur, comme en FTP. Jamais de SMB1 vers un serveur sur internet. |

À tester : ce secours n'a pas encore pu être essayé sur un vrai NAS SMB1. Un rapport (Plus › Aide et MUVIXA › Envoyer un rapport) dira tout de suite ce qui coince.

Tests automatiques ciblés (partages réseau, relais) : tous réussis.
