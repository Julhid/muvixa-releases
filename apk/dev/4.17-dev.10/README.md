# MUVIXA 4.17-dev.10 — canal Dev (essais)

Version d'essai, **pas publiée sur Google Play**. La version stable reste la 4.16 (sortie le 11 décembre).
Code de version 4309, signée avec la clé habituelle de MUVIXA (SHA-256 du certificat `0C:01:BC:9F…65:9B:41:65`).

| Appareil | Fichier | Taille | SHA-256 |
|---|---|---|---|
| Téléphones et box récents (64 bits) | [MUVIXA-4.17-dev.10-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.10/MUVIXA-4.17-dev.10-arm64-v8a.apk) | 31,1 Mo | `04d7c9a48520637f8209e984b6350b371a929daed877054a41745a58e74f1290` |
| Box et TV anciennes, Fire TV Stick (32 bits) | [MUVIXA-4.17-dev.10-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.10/MUVIXA-4.17-dev.10-armeabi-v7a.apk) | 29,8 Mo | `307913aeedb303646b0b2a315c324ad69143f099a8a06cde8ba738ac8081dbb0` |

**Version Test séparée** (s'installe à côté de MUVIXA, nom « MUVIXA Test », données à part) :

| Appareil | Fichier | SHA-256 |
|---|---|---|
| 64 bits | [MUVIXA-Test-4.17-dev.10-arm64-v8a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.10/test/MUVIXA-Test-4.17-dev.10-arm64-v8a.apk) | `d489f60b762933289d74a5e8d72fbd982fc61b099f66fc58bef867392ae6f681` |
| 32 bits | [MUVIXA-Test-4.17-dev.10-armeabi-v7a.apk](https://raw.githubusercontent.com/Julhid/muvixa-releases/main/apk/dev/4.17-dev.10/test/MUVIXA-Test-4.17-dev.10-armeabi-v7a.apk) | `f04eebe12deb95d0acfe73ce1d08b8d81746572f17f76f9bafa5f2120d444d47` |

## Nouveautés par rapport à 4.17-dev.9

- **Chromecast en direct** : plus de passages rejoués 2 ou 3 fois. Le fournisseur répartissait chaque demande entre plusieurs serveurs qui ne sont pas au même moment du direct ; le téléphone reste maintenant sur le serveur qui a répondu en premier et écarte une liste qui reviendrait en arrière. Le relais est aussi plus solide sur une longue diffusion (connexions, mémoire et tailles limitées, coupure propre à la fin).
- **Chaîne suivante / précédente** : reste dans la liste d'où tu as ouvert la chaîne, même quand MUVIXA a basculé sur une autre version (qualité allégée, secours). Avant, cette version faisait repartir au début de la liste, souvent dans une autre catégorie. Une chaîne choisie dans le panneau des chaînes du lecteur zappe dans le groupe affiché.
- **Une seule entrée par chaîne** : TF1 HD, TF1 FHD, TF1 4K, TF1 SD… n'apparaissent plus qu'une fois, dans la version la mieux adaptée à l'appareil (pas de 4K sans écran 4K, HD sur les petites box), avec un seul numéro. Les autres versions servent de secours. Réglage « Une seule entrée par chaîne » sous « Qualité des chaînes » (activé par défaut).
- **Remplacement d'abonnement** : tout est enregistré avant que le remplacement soit déclaré terminé ; aucune actualisation des deux sources pendant l'opération.
- **Démarrage** : le journal indique le temps de lecture de chaque source, pour comprendre les démarrages longs des box avec beaucoup de sources.

Version précédente : [4.17-dev.9](../4.17-dev.9/README.md).
