# MUVIXA Test 4.22.44 — des favoris qui ne se perdent plus entre appareils, des rapports sans nom de chaîne

Aperçu de la 4.22, **uniquement sous forme de « MUVIXA Test »** : une appli à part, avec son nom, son icône « TEST » et ses propres données. Elle s'installe **à côté** de ta MUVIXA habituelle, sans jamais la remplacer ni la modifier, et remplace la MUVIXA Test que tu as peut-être déjà. La version stable est la 4.20.7.

La 4.22.44 contient toute la [4.22.43](../4.22.43/README.md) (lecture prioritaire pendant le rangement des listes, « Tout retirer » qui tient, et toute la 4.22), plus les changements ci-dessous.

Construite depuis le commit [`14f053d`](https://github.com/Julhid/muvixa-app/commit/14f053d) (branche `feature/4.22`). Code de version 4590.

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-Test-4.22.44-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.44/test/MUVIXA-Test-4.22.44-arm64-v8a.apk) | 31,7 Mo | `bb37242578f4074c42b5b34268011d3a679690b3dd9e2e91c88bae45008e81e3` |
| Box et TV anciennes, Freebox Pop, Fire TV Stick (32 bits) | [MUVIXA-Test-4.22.44-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.22.44/test/MUVIXA-Test-4.22.44-armeabi-v7a.apk) | 30,4 Mo | `103d4704c7300c9beb3207fb0e50ade84d1b912e2890ff049c8f94fd4da25bb3` |

> Sur une box sans compte Google ni navigateur : dans Downloader, tape `muvixa.app/maj-test` et choisis « TV et box ».

> Comme ses données sont à part, MUVIXA Test démarre vide : ajoute une source (ou relie-la avec ton code de synchronisation), ou essaie la démo intégrée.

## Vérifier les APK soi-même

```
sha256sum MUVIXA-Test-4.22.44-arm64-v8a.apk
apksigner verify --print-certs MUVIXA-Test-4.22.44-arm64-v8a.apk
#   Signer #1 certificate SHA-256 digest: 0c01bc9f9dba1861b5e1e905e8efc542013bb4412048b7c99ee98ba8659b4165
aapt2 dump badging MUVIXA-Test-4.22.44-arm64-v8a.apk | head -1
#   package: name='app.muvixa.player.test' versionCode='4590' versionName='4.22.44-test'
```

Résultat sur les 2 APK : signature vérifiée (même certificat que toutes les versions de MUVIXA), paquet `app.muvixa.player.test`, aucune autorisation d'installer des applis.

## Ce qui change depuis la 4.22.43

| Changement | Ce qui change |
|---|---|
| **Favoris et « à regarder plus tard » : plus de liste qui en écrase une autre** | Jusqu'ici, quand deux appareils avaient chacun modifié leurs favoris, la liste la plus récente remplaçait l'autre en entier : un favori ajouté sur le téléphone pouvait disparaître parce qu'on en avait retiré un autre sur la box. Les deux listes sont maintenant réunies titre par titre. Un favori retiré exprès ne revient plus depuis un autre appareil à jour, et un favori que vous remettez ensuite reste. |
| **La copie de secours ne s'efface que pour ce que vous retirez vous-même** | Si une donnée disparaît sans que vous l'ayez voulu, la version précédente reste récupérable jusqu'à l'enregistrement suivant. Ce que vous retirez exprès, lui, n'y reste pas. |
| **Fichiers abîmés mis de côté : gardés 30 jours, 20 Mo au plus** | Un fichier de données abîmé est toujours mis de côté et jamais écrasé. Il n'est plus gardé sans limite, et jamais supprimé tant que le fichier qui le remplace n'a pas été relu correctement. |
| **Rapports techniques sans nom de chaîne ni adresse de fournisseur** | Tout rapport envoyé, y compris celui que vous envoyez vous-même depuis Plus › À propos, est maintenant anonymisé : les titres que vous avez regardés et les adresses de vos fournisseurs sont retirés avant l'envoi. Les sources restent distinguées par leur rang (« source1 », « source2 »). |

Ce que cette version ne règle pas encore : la réunion titre par titre ne vaut qu'entre appareils à jour. Tant qu'un appareil du même compte est sur une version plus ancienne (ou sur le PC, la TV, l'espace client du site), sa liste entière peut encore l'emporter comme avant ; rien n'est perdu de plus qu'aujourd'hui. Les catégories masquées et l'ordre des chaînes se synchronisent toujours en bloc.

À confirmer sur de vrais appareils : tout cela est vérifié par des tests automatiques, pas par un essai à plusieurs appareils chez un utilisateur. Votre retour compte, surtout si vous utilisez MUVIXA sur un téléphone et une box avec le même code de synchronisation.

Vérifié pour Google Play : bibliothèques natives 64 bits alignées pour les appareils à pages mémoire de 16 Ko.

Tests automatiques : 1 261 tests réussis (données, lecteur, écrans, captures), dont 71 nouveaux ; chaque classe de test est contrôlée comme exécutée. Aucun essai sur appareil de notre côté.
