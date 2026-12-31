# Journal des versions

Toutes les évolutions notables de MUVIXA. Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/).

## MUVIXA Test 4.22.73 – 2026-12-31 (appli à part)

- Direct : quand une source tarde ou se fige, la même chaîne est préparée chez un autre fournisseur et prend l'écran toute seule ; le bandeau « Source lente » est retiré. Un refus du serveur fait changer de source tout de suite. Une adresse injoignable depuis 6 h passe après les autres. Correction du carré autour des boutons du lecteur. Contient la 4.22.72.

## MUVIXA Test 4.22.72 – 2026-12-31 (appli à part)

- Direct sans image : la même chaîne est cherchée chez une autre source après 8 s environ, au lieu de 16 à 41 s, avec un bandeau « Source lente ». Correction pour ▲ ou ▼ gardée appuyée, qui figeait l'appli dans les longues listes. Une source reçue par synchronisation respecte les pays et catégories masqués. Contient la 4.22.71.

## MUVIXA Test 4.22.71 – 2026-12-29 (appli à part)

- Écran Sport sur TV : « Utiliser mon téléphone » ouvre le QR code directement. Accueil : la bande-annonce en fond attend que la télécommande soit posée. Zapping rapide : une source refusée par le serveur est évitée 10 min au lieu de 24 h. Une source actualisée garde son rang, sans retri de toute la base des films. Journal plus précis pour les rapports. Contient la 4.22.70.

## MUVIXA Test 4.22.70 – 2026-12-29 (appli à part)

- Premier lancement : choix des pays trouvés dans la liste (installations neuves). Catégories : Belgique, Suisse, Québec et les autres pays un par un. Import de favoris : CSV et PLS. Masquer une catégorie ou une source ne relance plus le tri de toute la médiathèque. Journal plus précis pour les rapports. Contient la 4.22.69.

## MUVIXA Test 4.22.69 – 2026-12-29 (appli à part)

- Mes chaînes : jusqu'à six chaînes à thème par profil, avec programme, « Rejoindre en cours » ou « Depuis le début ». Match du soir : quatre films, deux demi-finales, une finale. Fiche d'un film : avis quand l'appareil risque de ne pas le lire, avec la version adaptée d'une autre source. Positions de lecture mieux protégées (envoi sur la TV, portails, changement de source). Contient la 4.22.68.

## MUVIXA Test 4.22.68 – 2026-12-29 (appli à part)

- Sport Center piloté depuis la télécommande du téléphone et Mon espace (côté appli ; l'onglet et le bloc arrivent avec le site). Import des favoris d'une autre appli (M3U, XSPF, Enigma2, Kodi, JSON, texte). Forfait gratuit : « Utiliser ici à la place », réinstallation reconnue, code d'aide. Licence Premium : clé gardée après un refus, « Réactiver ma licence ». Trakt : reprise sans perte après une coupure. Chaînes : une actualisation qui ne change rien ne relance plus le rangement. Contient la 4.22.66 ; pas de 4.22.67.

## MUVIXA Test 4.22.66 – 2026-12-28 (appli à part)

- Sport Center : fiches de compétition (classement, buteurs, résultats), d'équipe et de match, Formule 1, mosaïque au choix, panneau Sport pendant la lecture, équipes suivies synchronisées entre appareils. Synchronisation : sans état commun entre l'appareil et le compte, les favoris sont réunis au lieu d'être remplacés. Grandes médiathèques : une actualisation qui ne change rien ne relance plus le tri des films. Contient la 4.22.65. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.66](apk/dev/4.22.66/README.md).

## MUVIXA Test 4.22.65 – 2026-12-28 (appli à part)

- Démarrage : l'accueil n'attend plus 0,8 seconde les autres sources quand elles étaient en retard au démarrage précédent (box à plusieurs gros abonnements) ; gain à partir du deuxième démarrage. Tests de mise à jour depuis la 4.20 ajoutés de notre côté. Contient la 4.22.64. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.65](apk/dev/4.22.65/README.md).

## MUVIXA Test 4.22.64 – 2026-12-28 (appli à part)

- Sport Center : résumé des matchs des équipes suivies, chaque matin ou pour le week-end, sans score (coupé au départ, réglage dans Sport › Mes équipes) ; un rappel suit maintenant un match avancé ou reculé de moins de 2 heures. Deux blocages de l'affichage relevés sur une box : à l'ouverture du lecteur, l'écran n'attend plus un fichier de réglages quand le disque est occupé (3,1 s) ; la préparation de VLC, qui se faisait sur le fil de l'affichage au premier passage sur une chaîne lue par VLC (2,1 s), est faite en avance sur les appareils d'au moins 1,5 Go. Pas encore confirmé sur un appareil. Fichiers : [apk/dev/4.22.64](apk/dev/4.22.64/README.md).

## MUVIXA Test 4.22.63 – 2026-12-28 (appli à part)

- Sport Center : les matchs et les courses du guide, par jour, sport et compétition, avec les chaînes de tes sources qui les annoncent et le degré de certitude. Équipes suivies reconnues sous plusieurs noms, option sans spoiler, rappels 2, 5, 15 minutes ou 1 heure avant (un seul par match, temps restant exact). Ancien écran Sport disponible dans les réglages. Contient la 4.22.62. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.63](apk/dev/4.22.63/README.md).

## MUVIXA Test 4.22.62 – 2026-12-27 (appli à part)

- Version ciblée sur le message d'erreur du lecteur. Le message « Lecture impossible » est dessiné dans l'écran de lecture et la télécommande est lue directement : le choix ne revient plus sur « Réessayer » à chaque seconde du compte à rebours, Retour ferme toujours le message, P+ et P− changent de chaîne. Une chaîne refusée n'est plus renvoyée d'office vers un portail qui ne répond pas (écarté deux minutes), et c'est le motif de la chaîne regardée qui s'affiche. La demande d'un lien de lecture à un portail est attendue 20 secondes au plus et n'est jamais doublée. Journal des blocages plus complet. Pas encore confirmé sur un appareil. Fichiers : [apk/dev/4.22.62](apk/dev/4.22.62/README.md).

## MUVIXA Test 4.22.61 – 2026-12-27 (appli à part)

- Mémoire du lecteur : protection d'urgence indépendante des trois relevés de 5 s. Pendant les 30 premières secondes d'une lecture, un relevé par seconde ; arrêt immédiat si la mémoire monte vite depuis trois secondes et que la mémoire libre de l'appareil va manquer (essais automatiques, appareil à 1 Go : arrêt à 248 Mo après 4 s au lieu de 15 s). Jamais sur une lecture stable. Émojis des noms vérifiés par petits lots, hors démarrage et hors lecture. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.61](apk/dev/4.22.61/README.md).

## MUVIXA Test 4.22.60 – 2026-12-27 (appli à part)

- Relecture des 4.22.58 et 4.22.59 : la surveillance de la mémoire du lecteur n'intervient plus que si la mémoire monte encore (une lecture stable, même haute, est laissée tranquille) ; la mémoire libre n'écarte un essai que sur les appareils de 2 Go et moins ; ce qui était retenu comme trop lourd est réévalué quand le lecteur VLC ou le système change. Petites box : les émojis des noms de chaînes sont vérifiés hors de l'affichage (écran des chaînes figé plusieurs secondes). Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.60](apk/dev/4.22.60/README.md).

## MUVIXA Test 4.22.59 – 2026-12-27 (appli à part)

- Image trop grande pour les décodeurs de l'appareil : avant de la confier à VLC, qui la décode sans leur aide, MUVIXA vérifie ce qu'elle sait. Un genre d'image qui s'est déjà emballé sur l'appareil est retenu 30 jours et n'est plus tenté ; sans preuve, l'essai a toujours lieu, sous surveillance resserrée (essais automatiques : arrêt à 535 Mo au lieu de 3 040 Mo sur un appareil à 7,6 Go). Parcours de l'utilisateur après un emballement rejoué sur l'écran de lecture. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.59](apk/dev/4.22.59/README.md).

## MUVIXA Test 4.22.58 – 2026-12-27 (appli à part)

- Mémoire : une version dont la mémoire du lecteur s'emballe (très haute définition décodée sans l'aide de l'appareil) n'est plus relancée en boucle ; autre qualité s'il y en a une, sinon message clair. Seuil adapté à la mémoire libre de l'appareil, mémoire des bases de données rendue quand Android en réclame, mesures coûteuses espacées sous pression. Essais automatiques : arrêt à 535 Mo au lieu de 1 480 Mo et plus. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.58](apk/dev/4.22.58/README.md).

## MUVIXA Test 4.22.57 – 2026-12-27 (appli à part)

- Films et séries : l'écran ne se fige plus quand le catalogue change. L'ancienne et la nouvelle liste étaient comparées titre par titre, en relisant toute la base ; elles le sont maintenant sans lire un seul titre (essais automatiques, 20 000 films : 351 ms puis 0,03 ms). Une connexion lente au zapping note ses étapes dans le journal, sans nom de serveur. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.57](apk/dev/4.22.57/README.md).

## MUVIXA Test 4.22.56 – 2026-12-27 (appli à part)

- Un refus du fournisseur n'est plus demandé deux fois quand la chaîne est lue avec VLC : une demande au lieu de deux. Une connexion locale muette est fermée au bout de 10 secondes. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.56](apk/dev/4.22.56/README.md).

## MUVIXA Test 4.22.55 – 2026-12-27 (appli à part)

- Son : là où MUVIXA était passé pour toujours au son décodé après une simple coupure de la sortie son, le son envoyé tel quel (Dolby vers la TV ou l'ampli) est réessayé une fois, seulement si le journal de l'appareil le prouve. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.55](apk/dev/4.22.55/README.md).

## MUVIXA Test 4.22.54 – 2026-12-27 (appli à part)

- Fichiers ouverts : la cause est trouvée et plafonnée. Chaque logo ou affiche gardé en mémoire ouvrait un fichier, sans limite en nombre ; au-delà de 600 fichiers ouverts, les nouvelles images n'en ouvrent plus.
- Rapports : nouvelle section « Ressources » (fichiers ouverts, connexions, fils, mémoire, évolution, dernières opérations avant une hausse), sans aucun nom de fichier ni de fournisseur.
- Son sans image : le journal note ce que le décodeur a fait. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.54](apk/dev/4.22.54/README.md).

## MUVIXA Test 4.22.53 – 2026-12-26 (appli à part)

- L'appli ne se ferme plus au premier lancement de VLC quand elle a trop de fichiers ouverts : VLC est chargé en avance, sinon la lecture passe par ExoPlayer ou un message s'affiche.
- Rapports : nombre et sorte des fichiers ouverts par l'appli, noms des bibliothèques gardés après un plantage, arrêt d'un processus du navigateur intégré plus noté comme une fermeture. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.53](apk/dev/4.22.53/README.md).

## MUVIXA Test 4.22.52 – 2026-12-26 (appli à part)

- Trakt : un compte tout juste relié ne se délie plus (un refus arrivé en retard pouvait le délier).
- Guide : l'appli ne se ferme plus quand on associe plusieurs chaînes au guide à la suite ; le guide n'est lu qu'une fois à la fois.
- Son : une coupure passagère de la sortie son (AC3, E-AC3 envoyés tels quels) ne fait plus rouvrir la chaîne ni passer pour de bon au son décodé par l'appli.
- Rapports : une appli mise en veille par Android n'est plus notée « affichage bloqué ». Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.52](apk/dev/4.22.52/README.md).

## MUVIXA Test 4.22.51 – 2026-12-26 (appli à part)

- Réglages à distance plus fiables : l'appareil répond aux réglages et aux commandes envoyés depuis Mon compte, et une version dépassée des réglages est refusée au lieu d'écraser la plus récente. Pas encore essayé sur un appareil. Fichiers : [apk/dev/4.22.51](apk/dev/4.22.51/README.md).

## MUVIXA Test 4.22.50 – 2026-12-25 (appli à part)

- Petites box : les programmes déjà enregistrés des favoris, de la TNT et des chaînes récentes sont lus dès que l'accueil est affiché, sans attendre le rangement du catalogue ni le fournisseur. Lecteur : heure à l'écran pendant la lecture, à allumer dans Plus › Sources & réglages › Lecture (coin, taille, opacité, 12 ou 24 h, secondes, date, fond, léger déplacement). Télécommande : le rapport note le signal reçu pour P+ et P−. Rien de tout cela n'a encore tourné sur un appareil. Fichiers : [apk/dev/4.22.50](apk/dev/4.22.50/README.md).

## MUVIXA Test 4.22.49 – 2026-12-24 (appli à part)

- Télécommande : CH+ va au numéro de chaîne supérieur et CH− au numéro inférieur (les deux touches étaient inversées), dans le lecteur et dans le guide. Gros portails : l'import des films et séries est gardé catégorie par catégorie et reprend là où il s'est arrêté, tout seul au lancement suivant ; une page que le portail ne renvoie pas n'est plus ignorée en silence ; l'état de l'import s'affiche sous les compteurs de la source ; un portail en panne ne fait plus disparaître les chaînes. Rien de tout cela n'a encore tourné sur un appareil. Fichiers : [apk/dev/4.22.49](apk/dev/4.22.49/README.md).

## MUVIXA Test 4.22.48 – 2026-12-24 (appli à part)

- Accueil : sur grand écran, les compteurs Direct, Films et Séries tiennent chacun sur une ligne au lieu de trois grands blocs presque vides. Hors ligne : « Supprimer » est le premier bouton de la fenêtre d'un téléchargement, sélectionné à l'ouverture. Chaîne refusée par le fournisseur alors que le compte se dit libre : un refus ancien n'empêche plus de réessayer, aucun nouvel essai pendant un zapping, passage sur une autre source après un seul essai court quand il y en a une ; pas plus de demandes chez le fournisseur. Rapports : le refus est décrit tel qu'observé. Rien de tout cela n'a encore tourné sur un appareil. Fichiers : [apk/dev/4.22.48](apk/dev/4.22.48/README.md).

## MUVIXA Test 4.22.47 – 2026-12-23 (appli à part)

- Petites box (TV en mode léger) : le lecteur VLC est créé hors du fil de l'écran, l'ancienne chaîne coupée et arrêtée avant ; essayé sur une Freebox Pop, plus d'ouverture lente à l'écran, zapping un peu plus lent (334 ms contre 281 en médiane). Chaîne muette alors que le son est décodé : piste de son re-sélectionnée, puis chaîne rouverte, trois réouvertures par heure au plus. Rapports plus détaillés sur le lecteur et le son. À confirmer sur appareil, surtout Fire TV Stick et Chromecast. Fichiers : [apk/dev/4.22.47](apk/dev/4.22.47/README.md).

## MUVIXA Test 4.22.46 – 2026-12-23 (appli à part)

- Trakt refait : favoris, « à regarder », listes personnelles, vus, reprises et notes synchronisés dans les deux sens (jusqu'ici, seul l'historique était lu, et un favori ajouté sur Trakt n'arrivait jamais). Compte qui reste relié, historique complet avec les épisodes, un compte par profil. Première synchronisation sans aucun retrait ; retrait venu de Trakt annulable 30 jours. Acteurs et réalisateurs avec photos, page de personne, filmographie rapprochée de vos sources, recherche par nom (compte Trakt relié). Contient la 4.22.45, jamais publiée seule. À confirmer avec un vrai compte et sur appareil. Fichiers : [apk/dev/4.22.46](apk/dev/4.22.46/README.md).

## MUVIXA Test 4.22.44 – 2026-12-23 (appli à part)

- Favoris et « à regarder plus tard » réunis titre par titre entre appareils à jour, au lieu d'une liste qui remplace l'autre ; un favori retiré exprès ne revient plus, un favori remis reste. Copie de secours purgée seulement pour un retrait voulu ; fichiers abîmés mis de côté gardés 30 jours, 20 Mo au plus. Rapports techniques anonymisés avant tout envoi : ni nom de chaîne, ni adresse de fournisseur. À confirmer sur appareil. Fichiers : [apk/dev/4.22.44](apk/dev/4.22.44/README.md).

## MUVIXA Test 4.22.43 – 2026-12-23 (appli à part)

- Le rangement des listes après une actualisation laisse la priorité à la lecture : petits lots, repos pendant une lecture, pause pendant un zapping. « Tout retirer » de la rangée Continuer tient : une synchronisation n'écrase plus un changement fait pendant son aller-retour, et un titre retiré de l'historique ne revient plus depuis un autre appareil à jour. La copie de secours ne garde rien de retiré. À confirmer sur appareil. Fichiers : [apk/dev/4.22.43](apk/dev/4.22.43/README.md).

## MUVIXA Test 4.22.42 – 2026-12-23 (appli à part)

- Un fichier de données abîmé (réglages, sources, profils, associations du guide) n'est plus écrasé : il est mis de côté et la dernière version valide est relue. Plus de plantage si le stockage refuse un enregistrement. Lecteur VLC : mémoire mieux rendue. À confirmer sur appareil. Fichiers : [apk/dev/4.22.42](apk/dev/4.22.42/README.md).

## MUVIXA Test 4.22.41 – 2026-12-22 (appli à part)

- Deux mesures internes ne retiennent plus l'écran au lancement d'une lecture (petites box surtout). À confirmer sur appareil. Fichiers : [apk/dev/4.22.41](apk/dev/4.22.41/README.md).

## MUVIXA Test 4.22.40 – 2026-12-22 (appli à part)

- Son coupé en direct avec VLC : piste de son re-sélectionnée après 12 secondes, chaîne rouverte ensuite si besoin, une fois par dix minutes ; rapport enrichi pour en trouver la cause. Relevé de mémoire qui ne retient plus l'écran au lancement d'une lecture. Accueil qui ne reste plus à 24 Hz après un film ; mosaïque sans changement de fréquence. Tout reste à confirmer sur appareil. Fichiers : [apk/dev/4.22.40](apk/dev/4.22.40/README.md).

## MUVIXA Test 4.22.39 – 2026-12-22 (appli à part)

- Son coupé en direct avec VLC alors que le flux arrive : la chaîne est rouverte après 20 secondes, comme pour une image figée. Fichiers : [apk/dev/4.22.39](apk/dev/4.22.39/README.md).

## MUVIXA Test 4.22.38 – 2026-12-22 (appli à part)

- Nouveau réglage « Contraste renforcé » : textes d'aide, textes secondaires et séparations plus clairs dans toute l'appli ; éteint par défaut. Fichiers : [apk/dev/4.22.38](apk/dev/4.22.38/README.md).

## MUVIXA Test 4.22.37 – 2026-12-22 (appli à part)

- Plantage au test d'une source en rtsp:// ou udp:// corrigé ; appli figée à l'ouverture d'un épisode corrigée ; enregistrements : espace libre du NAS, chaîne non HTTP refusée clairement, déroulement noté dans le rapport. Fichiers : [apk/dev/4.22.37](apk/dev/4.22.37/README.md).

## MUVIXA Test 4.22.36 – 2026-12-21 (appli à part)

- Refus du fournisseur (HTTP 410, 450 à 499) : plus d'essai inutile avec VLC, version suivante tout de suite ; message qui donne le code. Fichiers : [apk/dev/4.22.36](apk/dev/4.22.36/README.md).

## MUVIXA Test 4.22.35 – 2026-12-21 (appli à part)

- Mémoire réservée à l'ouverture d'une chaîne en direct ramenée de 2 Mo à 128 Ko (zapping plus léger sur les petites box) ; essai de résistance simulé de 1 000 zappings. Fichiers : [apk/dev/4.22.35](apk/dev/4.22.35/README.md).

## MUVIXA Test 4.22.34 – 2026-12-21 (appli à part)

- Assistant de diagnostic après l'envoi d'un rapport ; rapports plus complets (zappings les plus lents détaillés, 90e centile, processeur, tâches de fond). Fichiers : [apk/dev/4.22.34](apk/dev/4.22.34/README.md).

## MUVIXA Test 4.22.33 – 2026-12-21 (appli à part)

- Test d'écriture du NAS fidèle à un vrai enregistrement, noms simples pour les vieux serveurs SMB1 ; écran principal et lecteur plus recréés quand l'affichage change ; « Tout retirer » dans Continuer ; place manquante chiffrée pour les téléchargements. Fichiers : [apk/dev/4.22.33](apk/dev/4.22.33/README.md).

## MUVIXA Test 4.22.32 – 2026-12-21 (appli à part)

- Serveur qui ne renvoie plus qu'une page d'erreur en plein direct : autre essai dès la deuxième fois, au lieu d'une dizaine de secondes d'image figée ; rapport qui ne confond plus « Quitter » ou la mémoire libérée en arrière-plan avec un plantage. Fichiers : [apk/dev/4.22.32](apk/dev/4.22.32/README.md).

## MUVIXA Test 4.22.31 – 2026-12-21 (appli à part)

- Plus d'écran noir à chaque lancement de chaîne avec la fréquence d'image automatique ; enregistrement programmé à la main (chaîne, jour, début, fin) ; sources triables de A à Z ; enregistrements sur un partage réseau déjà ajouté, sans rien retaper. Fichiers : [apk/dev/4.22.31](apk/dev/4.22.31/README.md).

## MUVIXA Test 4.22.30 – 2026-12-21 (appli à part)

- Catalogues relus deux fois plus vite au démarrage ; accueil plus fluide (titres disparus de l'historique plus recherchés à chaque fois) ; avertissement avant de supprimer une source synchronisée, avec « Masquer ici seulement » ; plantages du lecteur mieux décrits dans le rapport. Fichiers : [apk/dev/4.22.30](apk/dev/4.22.30/README.md).

## MUVIXA Test 4.22.29 – 2026-12-21 (appli à part)

- Téléphone tourné : la catégorie choisie et la recherche restent ; filtres Chaînes, Films, Séries et Guide TV dans la recherche ; « Reprendre » retirable et masquable à l'accueil ; liste des chaînes du lecteur sans blocage sur les gros catalogues ; catégories intelligentes et versions des chaînes plus rapides à chaque actualisation. Fichiers : [apk/dev/4.22.29](apk/dev/4.22.29/README.md).

## MUVIXA Test 4.22.28 – 2026-12-21 (appli à part)

- Audit : guide TV sans blocage sur les grosses listes, démarrage plus léger (logo posé d'emblée sur les petites box), chaînes que l'appareil ne sait pas décoder qui ne comptent plus contre le fournisseur, DLNA limité au réseau de la maison, vidéo suivante d'un partage réseau retrouvée en relisant le dossier. Fichiers : [apk/dev/4.22.28](apk/dev/4.22.28/README.md).

## MUVIXA Test 4.22.27 – 2026-12-20 (appli à part)

- Rapidité : accueil sans attendre une liste lente, adresse retenue adaptée au fournisseur, lecteur neuf là où le gardé est plus lent, chaîne suivante prête plus tôt, moins de blocages à l'image, tri des films non refait pour un simple changement d'ordre, actualisation qui continue en quittant Sources. Fichiers : [apk/dev/4.22.27](apk/dev/4.22.27/README.md).

## MUVIXA Test 4.22.26 – 2026-12-20 (appli à part)

- Guide TV dans Mon compte sur muvixa.app, « Regarder » sur la TV choisie (seule elle ouvre la chaîne) ; chaîne retrouvée par son nom si la TV ne l'a pas sous le même identifiant. Fichiers : [apk/dev/4.22.26](apk/dev/4.22.26/README.md).

## MUVIXA Test 4.22.25 – 2026-12-20 (appli à part)

- Serveurs multimédias DLNA dans les partages réseau ; chaîne 4K trop lourde pour l'appareil : autre qualité tout de suite ; image absente avec ExoPlayer : VLC relit la chaîne autrement après 10 s. Fichiers : [apk/dev/4.22.25](apk/dev/4.22.25/README.md).

## MUVIXA Test 4.22.24 – 2026-12-20 (appli à part)

- Vieux serveurs SMB1 seulement après accord ; choix de l'accueil (complet ou simple) au premier lancement ; ouvertures et plantages mieux comptés. Fichiers : [apk/dev/4.22.24](apk/dev/4.22.24/README.md).

## MUVIXA Test 4.22.23 – 2026-12-20 (appli à part)

- Émissions du direct affichées dès l'ouverture, et pour toutes les chaînes sur les petites box. Fichiers : [apk/dev/4.22.23](apk/dev/4.22.23/README.md).

## MUVIXA Test 4.22.22 – 2026-12-19 (appli à part)

- Partages SMB des vieilles box : connexion acceptée quand le serveur ne connaît pas NTLMv2. Fichiers : [apk/dev/4.22.22](apk/dev/4.22.22/README.md).

## MUVIXA Test 4.22.21 – 2026-12-19 (appli à part)

- « Quitter » respecte « Confirmer avant de quitter » ; partages SMB des vieux serveurs par le port 139 ; fenêtre d'ajout de partage défilante. Fichiers : [apk/dev/4.22.21](apk/dev/4.22.21/README.md).

## MUVIXA Test 4.22.20 – 2026-12-19 (appli à part)

- Profils masqués par défaut sur tous les appareils, y compris les nouveaux, avec des exceptions appareil par appareil. Fichiers : [apk/dev/4.22.20](apk/dev/4.22.20/README.md).

## MUVIXA Test 4.22.19 – 2026-12-19 (appli à part)

- Profils masqués appareil par appareil, aussi depuis l'espace client sur muvixa.app. Fichiers : [apk/dev/4.22.19](apk/dev/4.22.19/README.md).

## MUVIXA Test 4.22.18 – 2026-12-19 (appli à part)

- Profils masqués : un profil protégé par un code peut disparaître de « Qui regarde ? » ; « Saisir un code » pour y entrer. Fichiers : [apk/dev/4.22.18](apk/dev/4.22.18/README.md).

## MUVIXA Test 4.22.17 – 2026-12-19 (appli à part)

- Médiathèque du NAS : « Corriger la fiche » quand une affiche ne correspond pas (appui long sur l'affiche, ou bouton sur la page d'une série). Fichiers : [apk/dev/4.22.17](apk/dev/4.22.17/README.md).

## MUVIXA Test 4.22.16 – 2026-12-19 (appli à part)

- MUVIXA Test propose de nouveau ses mises à jour dans l'appli, comme avant. Fichiers : [apk/dev/4.22.16](apk/dev/4.22.16/README.md).

## MUVIXA Test 4.22.15 – 2026-12-19 (appli à part)

- Plus de canal Dev : les nouveautés s'essaient uniquement dans MUVIXA Test. Les rapports de problèmes automatiques restent activés par défaut dans MUVIXA Test (désactivés par défaut dans MUVIXA). Fichiers : [apk/dev/4.22.15](apk/dev/4.22.15/README.md).

## MUVIXA Test 4.22.14 – 2026-12-19 (appli à part)

- Médiathèque du NAS : films et séries d'un partage réseau reconnus d'après leurs noms, avec affiches, résumés et saisons. Fichiers : [apk/dev/4.22.14](apk/dev/4.22.14/README.md).

## MUVIXA Test 4.22.13 – 2026-12-18 (appli à part)

- Partages réseau : à la fin d'une vidéo, la suivante du dossier s'enchaîne (réglage « Épisode suivant automatique »). Fichiers : [apk/dev/4.22.13](apk/dev/4.22.13/README.md).

## MUVIXA Test 4.22.12 – 2026-12-18 (appli à part)

- Partages réseau : recherche des NAS, box et PC de la maison ; codes de synchronisation et clés MUVX : tiret tout seul tous les 4 caractères. Fichiers : [apk/dev/4.22.12](apk/dev/4.22.12/README.md).

## MUVIXA Test 4.22.11 – 2026-12-18 (appli à part)

- En quittant une vidéo, retour au dossier (ou à la fiche) au lieu de l'accueil ; cases des icônes du menu déplacées dans Apparence › Menu de gauche. Fichiers : [apk/dev/4.22.11](apk/dev/4.22.11/README.md).

## MUVIXA Test 4.22.10 – 2026-12-18 (appli à part)

- Zapping : une chaîne en panne affiche un petit bandeau au lieu de la grande fenêtre, et CH+ / CH− continuent de changer de chaîne. Fichiers : [apk/dev/4.22.10](apk/dev/4.22.10/README.md).

## MUVIXA Test 4.22.9 – 2026-12-18 (appli à part)

- Menu de gauche (TV et tablette) : icônes Partages réseau et Favoris à ajouter dans les réglages, absentes par défaut. Fichiers : [apk/dev/4.22.9](apk/dev/4.22.9/README.md).

## MUVIXA Test 4.22.8 – 2026-12-18 (appli à part)

- Partages FTP : la vidéo suivante se lance après une première vidéo, sans avoir à relancer MUVIXA (connexion au NAS libérée tout de suite). Fichiers : [apk/dev/4.22.8](apk/dev/4.22.8/README.md).

## MUVIXA Test 4.22.7 – 2026-12-18 (appli à part)

- Partages SMB : vieux NAS qui ne parlent que SMB1 acceptés en secours, sur le réseau de la maison seulement, vidéos lues par MUVIXA. Fichiers : [apk/dev/4.22.7](apk/dev/4.22.7/README.md).

## MUVIXA Test 4.22.6 – 2026-12-18 (appli à part)

- Partages FTP : les vidéos se lancent à nouveau (aucune ne passait en 4.22.4 et 4.22.5), taille des fichiers lue sur les vieux serveurs. Fichiers : [apk/dev/4.22.6](apk/dev/4.22.6/README.md).

## MUVIXA Test 4.22.5 – 2026-12-18 (appli à part)

- Guide : badges Direct, Inédit, 1re diffusion et Rediffusion, titre de l'épisode et genre, titres nettoyés (ᴸᶦᵛᵉ, « Live: », « Série - S02E05 »), « Aperçu du guide » avant de l'enregistrer. Fichiers : [apk/dev/4.22.5](apk/dev/4.22.5/README.md).

## MUVIXA Test 4.22.4 – 2026-12-18 (appli à part)

- Partages réseau : « Ajouter ce dossier aux partages » depuis un dossier ouvert, qui s'ouvre ensuite directement (même serveur, mêmes identifiants). Fichiers : [apk/dev/4.22.4](apk/dev/4.22.4/README.md).

## MUVIXA Test 4.22.3 – 2026-12-18 (appli à part)

- Partages FTP : les vidéos dont le dossier ou le nom a un accent se lancent (lues par MUVIXA puis passées au lecteur), avance et retour possibles, identifiants plus dans l'adresse du lecteur. Fichiers : [apk/dev/4.22.3](apk/dev/4.22.3/README.md).

## MUVIXA Test 4.22.2 – 2026-12-18 (appli à part)

- Code des profils verrouillés demandé quel que soit le chemin d'entrée, « Quitter MUVIXA ? » au toucher (réglage « Confirmer avant de quitter »), « Mes sources » repliable. Fichiers : [apk/dev/4.22.2](apk/dev/4.22.2/README.md).

## MUVIXA Test 4.22.1 – 2026-12-18 (appli à part)

- « Qui regarde ? » utilisable à la télécommande, code des profils verrouillés demandé à chaque ouverture, pays masqués appliqués dès l'ajout d'une source, source masquée sur l'appareil sans ses films et séries. Fichiers : [apk/dev/4.22.1](apk/dev/4.22.1/README.md).

## MUVIXA Test 4.22 – 2026-12-16 (appli à part)

- 22 widgets pour l'écran d'accueil, écran Widgets (Plus › Widgets), chaîne relancée au réveil de la box, ouverture un peu plus rapide. Contient toute la 4.21. Fichiers : [apk/dev/4.22](apk/dev/4.22/README.md).

## MUVIXA Test 4.21-dev.14 – 2026-12-16 (appli à part)

- Connexion pas encore libérée par le fournisseur : nouveaux essais automatiques espacés avec compte à rebours (5 minutes au plus), « Réessayer » limité à un essai toutes les 5 s. Fichiers : [apk/dev/4.21-dev.14](apk/dev/4.21-dev.14/README.md).

## MUVIXA Test 4.21-dev.13 – 2026-12-16 (appli à part)

- Directs HLS lus en MPEG-TS (petites box) : retour au HLS seulement sur un vrai refus du serveur ou 2 échecs à moins de 10 minutes d'écart. Fichiers : [apk/dev/4.21-dev.13](apk/dev/4.21-dev.13/README.md).

## MUVIXA Test 4.21-dev.12 – 2026-12-15 (appli à part)

- Compte refusé par le fournisseur : plus d'essais en boucle des autres qualités de la même source. Fichiers : [apk/dev/4.21-dev.12](apk/dev/4.21-dev.12/README.md).

## MUVIXA Test 4.21-dev.11 – 2026-12-15 (appli à part)

- Enregistrements dans Google Drive et OneDrive (option « Enregistrement cloud ») ; l'audiodescription n'est plus prise d'office ni en secours. Fichiers : [apk/dev/4.21-dev.11](apk/dev/4.21-dev.11/README.md).

## MUVIXA Test 4.21-dev.10 – 2026-12-15 (appli à part)

- Directs Xtream en HLS lus en MPEG-TS par VLC : fin des fermetures de l'appli sur certains serveurs (retour au HLS si le serveur refuse le MPEG-TS). Fichiers : [apk/dev/4.21-dev.10](apk/dev/4.21-dev.10/README.md).

## MUVIXA Test 4.21-dev.9 – 2026-12-15 (appli à part)

- Garde-fou mémoire affiné : retour au MPEG-TS après 2 relances en HLS seulement, mémoire comparée sur la même chaîne, récidive signalée à part. Fichiers : [apk/dev/4.21-dev.9](apk/dev/4.21-dev.9/README.md).

## MUVIXA Test 4.21-dev.8 – 2026-12-15 (appli à part)

- Mémoire notée après une relance ; deux relances en moins d'une heure en HLS : retour au MPEG-TS pour cette source. Fichiers : [apk/dev/4.21-dev.8](apk/dev/4.21-dev.8/README.md).

## MUVIXA Test 4.21-dev.7 – 2026-12-15 (appli à part)

- Mémoire du lecteur VLC surveillée : chaîne relancée au lieu d'une fermeture après une longue lecture (R-CRU6J). Fichiers : [apk/dev/4.21-dev.7](apk/dev/4.21-dev.7/README.md).

## MUVIXA Test 4.21-dev.6 – 2026-12-15 (appli à part)

- À qualité égale, la version de la chaîne qui démarre le plus vite passe devant. Fichiers : [apk/dev/4.21-dev.6](apk/dev/4.21-dev.6/README.md).

## MUVIXA Test 4.21-dev.5 – 2026-12-15 (appli à part)

- Nouvelle icône (bannière Android TV comprise), temps de démarrage de chaque version pris en compte, correction des mesures par version. Fichiers : [apk/dev/4.21-dev.5](apk/dev/4.21-dev.5/README.md).

## MUVIXA Test 4.21-dev.4 – 2026-12-15 (appli à part)

- La version proposée de chaque chaîne tient compte de sa fiabilité mesurée sur l'appareil ; guide gratuit ajouté d'un toucher depuis le diagnostic ; nouvel écran de démarrage. Fichiers : [apk/dev/4.21-dev.4](apk/dev/4.21-dev.4/README.md).

## MUVIXA Test 4.21-dev.3 – 2026-12-15 (appli à part)

- Guide sur TV jusqu'à 7 jours, toutes les chaînes dans le guide des petites box (programmes sur le stockage). Fichiers : [apk/dev/4.21-dev.3](apk/dev/4.21-dev.3/README.md).

## MUVIXA Test 4.21-dev.2 – 2026-12-15 (appli à part)

- Guide sur 7 jours (rangé sur le stockage au-delà de 36 h), guides gratuits par pays (open-epg.com) en complément, « Où enregistrer » choisi depuis Mon espace. Fichiers : [apk/dev/4.21-dev.2](apk/dev/4.21-dev.2/README.md).

## 4.20.9 – 2026-12-23

- Trakt : le compte ne se délie plus tout seul (le jeton était renouvelé à chaque appel), et les épisodes vus arrivent de nouveau dans l'historique, en entier. Connexion sur la nouvelle adresse de Trakt, avant le retrait de l'ancienne le 1er février 2027. La synchronisation des favoris et des listes arrive avec la 4.22
- L'appli ne se fige plus à l'ouverture d'un épisode sur certaines box (la série était cherchée pendant que l'écran attendait)
- Fréquence d'écran : celle de la chaîne est gardée entre deux chaînes et sur l'accueil, au lieu de revenir à 60 Hz à chaque sortie du lecteur
- Image figée avec le lecteur VLC : la surveillance reste efficace après 2 Go reçus sur la même chaîne
- Contient la 4.20.8, qui n'a pas été publiée seule

## 4.20.7 – 2026-12-19

- Partages réseau : à la fin d'une vidéo, la suivante du dossier se lance toute seule (réglage « Épisode suivant automatique »)

## 4.20.6 – 2026-12-18

- Zapping : une chaîne indisponible affiche un petit bandeau au lieu de la grande fenêtre, et CH+ / CH− continuent de changer de chaîne (aussi depuis la fenêtre « Lecture impossible »)
- En quittant une vidéo, retour au dossier ou à la fiche au lieu de l'accueil, même quand Android a recréé l'écran pendant la lecture

## 4.20.5 – 2026-12-18

- Partages réseau FTP : en quittant une vidéo, la connexion au NAS est libérée tout de suite ; la vidéo suivante ne tombe plus sur « serveur injoignable » (erreur 421) jusqu'à relancer l'appli, et un NAS encore occupé est réessayé quelques fois

## 4.20.4 – 2026-12-18

- Lecture longue avec VLC : la mémoire est surveillée, et le lecteur est relancé avant qu'Android ne ferme l'appli faute de mémoire (petites box comme la Freebox Pop, après 30 à 80 minutes de direct) ; une source qui en abuse passe au format MPEG-TS, plus économe
- Partages réseau FTP : les vidéos sont lues par MUVIXA puis passées au lecteur, donc les dossiers et fichiers avec accents se lancent, et l'identifiant du NAS n'est plus dans l'adresse du lecteur

## 4.20.3 – 2026-12-18

- Profils : un profil protégé par un code le demande à chaque lancement, même quand MUVIXA démarre avec la box, reprend la dernière chaîne, s'ouvre depuis une notification ou que « Qui regarde ? » est désactivé
- Téléphone et tablette : sur l'accueil, la touche Retour demande « Quitter MUVIXA ? » au lieu de fermer l'appli d'un coup (réglage « Confirmer avant de quitter », activé par défaut)
- Version Google Play : les fonctions Premium indiquent que Premium se prend sur le site, sans lien

## 4.20.2 – 2026-12-18

- Profils : l'écran « Qui regarde ? » se pilote à la télécommande (avant, il fallait une souris sur certaines TV)
- Profils : un profil protégé par un code le demande à chaque ouverture, même s'il était déjà le profil en cours
- Pays masqués : ils restent masqués dans une source qu'on vient d'ajouter, sans attendre sa première actualisation

## 4.20.1 – 2026-12-14

- Direct : une chaîne dont le serveur renvoie en boucle les mêmes images est abandonnée au bout de 20 s et rouverte
- Direct : un abonnement qui refuse « trop de connexions » à répétition est laissé tranquille 5 puis 15 minutes
- Ces deux correctifs étaient dans la 4.17-rc15 à rc18 du canal Dev ; ils reviennent dans la version stable

## 4.20 – 2026-12-14

- **Zapping plus rapide** et **beaucoup moins de gels sur le direct** : lecture qui s'adapte puis revient près du direct, serveur qui coupe évité, bascule sur une autre source
- **Image figée ou écran noir** rattrapés tout seuls, y compris avec VLC
- **Son décalé** recalé au changement de chaîne et réglable dans le menu Audio
- **Petites box** (Freebox Pop, Fire TV) : plus de blocage pendant la lecture ; très grosses listes plus rapides
- **Refus du fournisseur** signalés tout de suite ; abonnement bloqué ou expiré jamais pris en secours
- Appareil plein géré proprement, téléchargements hors ligne repris après une coupure, sous-titres « Désactivés » respectés
- **Mises à jour** : MUVIXA prévient, ton navigateur ou Downloader (`muvixa.app/maj`) télécharge — plus de blocage par Play Protect
- Même version que sur Google Play

## MUVIXA Test 4.21-dev.1 – 2026-12-14 (appli à part)

- Premier aperçu de la 4.21 : image figée de VLC rattrapée, abonnement refusé écarté des secours. Fichiers : [apk/dev/4.21-dev.1](apk/dev/4.21-dev.1/README.md).

## 4.16 – 2026-12-11

- **Hub Sport** : tous les matchs et courses du guide, en direct et sur 36 h, filtrés par sport, rappel d'un toucher
- **Guide refait** pour la télécommande : haut et bas restent à la même heure, la case choisie est bien visible, titres toujours lisibles
- **Regarder ensemble** : le même film au même moment chez un ami (code à 6 caractères ou lien), avec réactions en emoji
- **Ma chaîne** : tes films et séries enchaînés comme une vraie chaîne
- **Modes** Sport, TNT, Info, Jeunesse, Musique, Cinéma ou Séries seulement, par profil
- **Langues et catégories en 3 étapes** : ma langue, en plus, catégories à masquer ; une seule barre Filtres avec « Tout remettre par défaut »
- **Langue audio réelle** des films et des séries sur leur fiche, avec filtre pour masquer ceux qui n'ont pas ta langue
- **Zapping pub**, **Ce soir à la TV**, fiabilité de chaque abonnement et bascule sur une source qui marche
- **Démo intégrée** pour essayer sans abonnement, **Donner mon avis** depuis l'appli
- **Beaucoup moins de place** sur l'appareil, plus de passages répétés en direct, moins de gels
- Enregistrements sur clé USB et partage réseau, même sur les box sans sélecteur de dossiers
- Son Dolby et DTS décodé par l'appli sur Fire TV, touches de la télécommande réglables, tuners HDHomeRun

## 4.17-rc18 – 2026-12-14 (canal Dev — candidate à la version stable)

- Direct : image figée avec VLC détectée (chaîne rouverte toute seule) ; un abonnement refusé par le fournisseur (« Banned »…) ne sert plus de secours. Fichiers : [apk/dev/4.17-rc18](apk/dev/4.17-rc18/README.md).

## 4.17-rc17 – 2026-12-14 (canal Dev — candidate à la version stable)

- Enregistrements sur un NAS de nouveau possibles (ils ne commençaient plus depuis la rc13). Fichiers : [apk/dev/4.17-rc17](apk/dev/4.17-rc17/README.md).

## 4.17-rc16 – 2026-12-14 (canal Dev — candidate à la version stable)

- Direct VLC de nouveau stable : le réglage ajouté le 14/12 pour recaler le son (rc13 à rc15) faisait jeter le son et les images au moindre à-coup du réseau ; il est retiré. Fichiers : [apk/dev/4.17-rc16](apk/dev/4.17-rc16/README.md).

## 4.17-rc15 – 2026-12-14 (canal Dev — candidate à la version stable)

- Direct plus solide : une chaîne dont le serveur renvoie en boucle les mêmes images (Gulli) est reconnectée toute seule ; un fournisseur qui refuse à répétition est laissé tranquille 5 puis 15 minutes. Fichiers : [apk/dev/4.17-rc15](apk/dev/4.17-rc15/README.md).

## 4.17-rc14 – 2026-12-14 (canal Dev — candidate à la version stable)

- Son de VLC corrigé sur les box comme la Freebox Pop : plus de son perdu ni décalé quand MUVIXA décode le son. Fichiers : [apk/dev/4.17-rc14](apk/dev/4.17-rc14/README.md).

## 4.17-rc13 – 2026-12-14 (canal Dev — candidate à la version stable)

- Freebox Pop et petites box : plus de blocage de l'écran pendant la lecture, son recalé après un changement de chaîne (VLC), son décalé réglable dans le menu Audio.
- Appareil plein : enregistrement arrêté proprement, téléchargement sans reprises en boucle ; rapports bien plus complets. Fichiers : [apk/dev/4.17-rc13](apk/dev/4.17-rc13/README.md).

## 4.17-rc12 – 2026-12-13 (canal Dev — candidate à la version stable)

- Moins d'images figées sur Fire TV et Freebox Pop : quand une autre chaîne a déjà figé sur la box dans la semaine, MUVIXA réagit en 4 s et passe tout de suite sur VLC.
- Démarrage plus rapide avec les très grosses listes. Fichiers : [apk/dev/4.17-rc12](apk/dev/4.17-rc12/README.md).

## 4.17-rc11 – 2026-12-13 (canal Dev — candidate à la version stable)

- Changement de chaîne : un refus du fournisseur (HTTP 401, 403, 407) est signalé tout de suite, sans 6 nouveaux essais (jusqu'à 21 s d'attente avant).
- Box sans sélecteur de fichiers : plus de fermeture en exportant une sauvegarde.
- Favoris gardés quand une catégorie est écartée depuis Mon espace. Fichiers : [apk/dev/4.17-rc11](apk/dev/4.17-rc11/README.md).

## 4.17-rc10 – 2026-12-13 (canal Dev — candidate à la version stable)

- Mises à jour : MUVIXA ne les installe plus elle-même, pour ne plus être bloquée par Google Play Protect. Le bouton ouvre le fichier dans le navigateur ; sur une box sans navigateur, tape muvixa.app/maj dans l'appli Downloader.
- Plus d'appli figée avec les très grosses listes (écran Catégories, tri des catégories par pays).
- Direct : un refus « trop de connexions » (HTTP 407) n'écarte plus la source que 1 minute. Fichiers : [apk/dev/4.17-rc10](apk/dev/4.17-rc10/README.md).

## 4.17-rc9 – 2026-12-12 (canal Dev — candidate à la version stable)

- Direct : plus d'allers-retours entre deux sources (un gel toutes les 5 à 9 s quand la source de remplacement ne lisait pas la chaîne).
- Direct : passage en HLS quand le serveur coupe le flux sans arrêt ; sinon 8 s d'avance d'image pour toute la source. Fichiers : [apk/dev/4.17-rc9](apk/dev/4.17-rc9/README.md).

## 4.17-rc8 – 2026-12-12 (canal Dev — candidate à la version stable)

- Sous-titres « Désactivés » respectés : plus de traduction imposée par le flux à chaque épisode.
- Quitter ferme vraiment MUVIXA (services arrêtés, plus de relance en arrière-plan). Fichiers : [apk/dev/4.17-rc8](apk/dev/4.17-rc8/README.md).

## 4.17-rc7 – 2026-12-11 (canal Dev — candidate à la version stable)

- Direct : une source dont le serveur coupe sans arrêt est évitée 24 h, les chaînes s'ouvrent directement ailleurs.
- Hors ligne : Pause, Reprendre et la corbeille atteignables à la télécommande ; appui long sur OK pour supprimer.
- Stockage : fichiers restés après un téléchargement proposés au ménage, ancien cache d'affiches effacé.
- Contrôle parental renforcé, bandes-annonces et serveurs locaux sécurisés. Fichiers : [apk/dev/4.17-rc7](apk/dev/4.17-rc7/README.md).

## 4.17-rc6 – 2026-12-11 (canal Dev — candidate à la version stable)

- Direct : quand le serveur d'une source coupe sans arrêt (gels en série), MUVIXA passe tout seul sur la même chaîne chez une autre source.
- Plus d'allers-retours entre deux versions d'une chaîne après des gels.
- Téléchargements hors ligne coupés : repris tout seuls là où ils s'étaient arrêtés.
- Flèches de la grande affiche : la sélection y reste ; « À propos » indique version Google Play ou version du site. Fichiers : [apk/dev/4.17-rc6](apk/dev/4.17-rc6/README.md).

## 4.17-rc5 – 2026-12-11 (canal Dev — candidate à la version stable, pas sur Google Play)

- Démarrage bien plus rapide avec beaucoup de films et séries : le rangement (jusqu'à 76 s sur un téléphone avec 486 000 titres) n'est plus refait au redémarrage quand rien n'a changé. Fichiers : [apk/dev/4.17-rc5](apk/dev/4.17-rc5/README.md).

## 4.17-rc4 – 2026-12-11 (canal Dev — candidate à la version stable, pas sur Google Play)

- Gros portails Stalker : plus d'appli figée à l'actualisation (liste des chaînes lue au fil de l'eau).
- Lecteur VLC : plus d'écran bloqué en quittant une chaîne dont le serveur ne répond plus. Fichiers : [apk/dev/4.17-rc4](apk/dev/4.17-rc4/README.md).

## 4.17-rc3 – 2026-12-11 (canal Dev — candidate à la version stable, pas sur Google Play)

- Les versions Dev installées à la main se mettent de nouveau à jour, même sans l'interrupteur « Canal Dev » : si la tienne est restée bloquée (par exemple en 4.17-dev.1), installe cette version une fois à la main.
- Portails Stalker sur petite box : plus de manque de mémoire à l'ajout du portail. Fichiers : [apk/dev/4.17-rc3](apk/dev/4.17-rc3/README.md).

## 4.17-rc2 – 2026-12-10 (canal Dev — candidate à la version stable, pas sur Google Play)

- Mises à jour de nouveau possibles sur les Fire TV et box Android 9 (« Fichier de mise à jour illisible ») : installe cette version une fois à la main.
- Fenêtre de mise à jour défilante ; pays masqués qui restent masqués après l'ajout d'une source ; plus de plantage d'une barre de progression sans durée. Fichiers : [apk/dev/4.17-rc2](apk/dev/4.17-rc2/README.md).

## 4.17-rc1 – 2026-12-10 (canal Dev — candidate à la version stable, pas sur Google Play)

- Première candidate à la version stable de la 4.17 (audit : aucun bloquant), à essayer sur tes appareils avant la version stable.
- Corrige l'appli figée quand on ouvre une chaîne ou touche un favori pendant le chargement du catalogue (avec beaucoup de sources). Fichiers : [apk/dev/4.17-rc1](apk/dev/4.17-rc1/README.md).

## 4.17-dev.23 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Correctif unique (audit de la dev.22), à soumettre à un audit limité avant toute RC1. Statistiques anonymes : seul ton choix explicite (interrupteur, ou commande depuis l'espace client) les active ou les coupe ; une modification d'un autre réglage, même faite à partir d'une ancienne copie, ne peut plus les réactiver ni les couper. Fichiers : [apk/dev/4.17-dev.23](apk/dev/4.17-dev.23/README.md).

## 4.17-dev.22 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Stabilisation (audit de la dev.21), à soumettre à un nouvel audit avant toute RC1. Statistiques anonymes : ton dernier choix enregistré l'emporte toujours, même si les réglages ont été perdus ; les couper ne dépend plus d'aucune autre opération en cours.
- Changement d'abonnement : catégories masquées ou épinglées pendant l'opération, favoris en attente abandonnés et changement de profil toujours respectés ; l'annulation ne défait que ce que le remplacement a fait.
- Réglages : toujours enregistrés dans leur dernière version. Fichiers : [apk/dev/4.17-dev.22](apk/dev/4.17-dev.22/README.md).

## 4.17-dev.21 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Stabilisation finale (audit de la dev.20), à soumettre à un nouvel audit avant toute RC1. Statistiques anonymes : une purge ratée est refaite avant toute nouvelle mesure, même après un arrêt brutal ; l'écran suit toujours exactement ce qui est collecté.
- Changement d'abonnement : toutes les modifications (vu, historique, favoris en attente, catégories masquées ou épinglées, positions…) attendent la fin de l'opération ; aucune n'est perdue ni défaite par erreur.
- Mesures : un signal en attente d'une version précédente est envoyé avec sa date d'origine et reste reconnu en doublon. Fichiers : [apk/dev/4.17-dev.21](apk/dev/4.17-dev.21/README.md).

## 4.17-dev.20 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Stabilisation seulement (audit de la dev.19). Statistiques anonymes : chaque choix porte un numéro, le dernier l'emporte toujours, même après un arrêt brutal ; l'écran dit quand une activation ou une désactivation est vraiment enregistrée.
- Changement d'abonnement : renommer, déplacer une chaîne, reprendre une lecture ou décaler le guide pendant l'opération ne perd plus rien ; un échec d'enregistrement remet tout comme avant.
- Mesures : un signal trop ancien ou daté dans le futur (horloge changée) ne part jamais ; le serveur vérifie aussi sa date. Fichiers : [apk/dev/4.17-dev.20](apk/dev/4.17-dev.20/README.md).

## 4.17-dev.19 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Stabilisation seulement (audit de la dev.18). Statistiques anonymes : une désactivation l'emporte toujours, même tombée au milieu d'un envoi ou suivie d'un arrêt de l'appli ; l'écran dit si elle est bien enregistrée.
- Changement d'abonnement : ses modifications et leur origine sont enregistrées ensemble ; aucune sauvegarde faite en même temps ne peut les séparer.
- Mesures : un signal abandonné l'est pour de bon, même après un redémarrage ou un changement d'heure. Fichiers : [apk/dev/4.17-dev.19](apk/dev/4.17-dev.19/README.md).

## 4.17-dev.18 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Stabilisation seulement (audit de la dev.17). Statistiques anonymes : rien n'est mesuré au démarrage tant que le choix enregistré n'est pas relu ; désactiver ne fait plus attendre l'écran ; plusieurs désactivations de suite ne se gênent plus.
- Changement d'abonnement : après une coupure, une donnée dont l'origine n'est pas certaine est toujours gardée.
- Mesures et lecture : un signal abandonné ne repart jamais, même après redémarrage ; les surveillances du son et de l'image d'ExoPlayer et VLC ne touchent plus à une lecture terminée. Fichiers : [apk/dev/4.17-dev.18](apk/dev/4.17-dev.18/README.md).

## 4.17-dev.17 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Stabilisation seulement (audit de la dev.16). Statistiques anonymes : signal et mesures automatiques obéissent au même consentement, vérifié jusqu'à la dernière milliseconde ; un effacement raté bloque tout envoi jusqu'à sa reprise.
- Changement d'abonnement : ce qui est modifié pendant l'opération (autre appareil, position enregistrée) n'est jamais écrasé ; une appli coupée à n'importe quel moment retrouve tout au redémarrage.
- Lecture : chaque rappel d'ExoPlayer et de VLC vérifie d'abord qu'il appartient à la lecture en cours ; une coupure réseau ou une panne du fournisseur n'est plus jamais prise pour la fin d'un épisode. Fichiers : [apk/dev/4.17-dev.17](apk/dev/4.17-dev.17/README.md).

## 4.17-dev.16 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Stabilisation seulement (audit de la dev.15). Statistiques anonymes : désactiver puis réactiver aussitôt ne peut plus rien mélanger ; une mesure n'est jamais envoyée deux fois ni comptée deux fois après minuit.
- Annulation d'un changement d'abonnement : une position, un nom ou un guide modifiés depuis ne sont jamais écrasés ; une appli fermée en plein remplacement retrouve tout au démarrage.
- Lecture : erreurs et fins d'une lecture précédente reconnues par le moteur lui-même ; pas de fausse fin d'épisode sur un Wi-Fi sans Internet ou une panne du fournisseur. Fichiers : [apk/dev/4.17-dev.16](apk/dev/4.17-dev.16/README.md).

## 4.17-dev.15 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Stabilisation seulement (audit de la dev.14). Statistiques anonymes désactivées : rien de ce qui attendait d'être envoyé ne partira, même après réactivation ; mesures gardées intactes en cas d'arrêt brutal, jamais comptées deux fois.
- Remplacement d'abonnement : un film ou une chaîne présents dans les deux abonnements gardent leurs positions, noms, guides et ordres ; l'annulation rend exactement les valeurs d'origine.
- Lecture : la fin d'un épisode n'est admise qu'après deux erreurs rapprochées au même endroit, hors coupure du réseau ; relances et événements d'une lecture précédente ignorés. Fichiers : [apk/dev/4.17-dev.15](apk/dev/4.17-dev.15/README.md).

## 4.17-dev.14 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Mesures : un envoi non confirmé est gardé et renvoyé tel quel (jamais compté deux fois) ; statistiques anonymes désactivées = aucune mesure collectée.
- Mesures automatiques : chaque lot garde sa version d'origine et n'est retiré qu'après la confirmation du serveur.
- Fin de vidéo admise seulement dans les 20 dernières secondes ; un moteur remplacé ne peut plus déclencher d'erreur ni d'épisode suivant. Fichiers : [apk/dev/4.17-dev.14](apk/dev/4.17-dev.14/README.md).

## 4.17-dev.13 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Mesures visibles tout de suite : nouvelle version comptée dès son lancement, mesures envoyées toutes les 15 min sur les versions d'essai ; bouton « Envoyer les mesures maintenant ».
- Mesures automatiques par lots confirmés (rien de perdu ni de compté deux fois) ; journal de remplacement relu depuis sa copie de secours.
- Annulation d'un remplacement : liste M3U retéléchargée et catégories rendues (testé). Fichiers : [apk/dev/4.17-dev.13](apk/dev/4.17-dev.13/README.md).

## 4.17-dev.12 – 2026-12-09 (canal Dev, essais — pas sur Google Play)

- Stabilisation : remplacement d'abonnement (enregistrements vérifiés, réimport lors d'une annulation), Chromecast (transferts coupés, mémoire bornée), numéros et zapping selon le réglage « Une seule entrée par chaîne ».
- Séries : coupure en toute fin retentée, « Épisode suivant automatique » respecté ; mises à jour vérifiées (signature, empreinte SHA-256 publiée).
- Statistiques anonymes désactivables, chaque mesure envoyée une seule fois. Fichiers : [apk/dev/4.17-dev.12](apk/dev/4.17-dev.12/README.md).

## 4.17-dev.11 – 2026-12-08 (canal Dev, essais — pas sur Google Play)

- Mise à jour : fenêtre courte avec les boutons toujours visibles ; fichier abîmé retéléchargé au lieu d'être reproposé en boucle.
- Épisode suivant fiable (liste rechargée, fin de fichier mal annoncée gérée) ; mesures de performance envoyées automatiquement, sans identifiant.
- Moteur et son : rien n'est appris après un échec réseau, choix manuel gardé ; volume égal et mode nuit appliqués tout de suite. Fichiers : [apk/dev/4.17-dev.11](apk/dev/4.17-dev.11/README.md).

## 4.17-dev.10 – 2026-12-08 (canal Dev, essais — pas sur Google Play)

- Chromecast en direct : plus de passages rejoués (le téléphone reste sur le même serveur du fournisseur) ; relais limité et coupé proprement.
- Chaîne suivante/précédente dans la liste d'origine, même sur une version de secours ; une seule entrée et un seul numéro par chaîne (HD, FHD, 4K, SD regroupées).
- Remplacement d'abonnement enregistré avant d'être déclaré terminé. Version Test séparée fournie. Fichiers : [apk/dev/4.17-dev.10](apk/dev/4.17-dev.10/README.md).

## 4.17-dev.9 – 2026-12-08 (canal Dev, essais — pas sur Google Play)

- Changement de chaîne plus rapide : un refus du fournisseur ou une coupure réseau ne fait plus passer tout le direct sur VLC ; bascules apprises remises à zéro une fois, puis limitées à 7 jours.
- Nouveau réglage Volume : « Volume égal » entre chaînes et pubs, ou « Mode nuit » ; synchronisé entre tes appareils. Fichiers : [apk/dev/4.17-dev.9](apk/dev/4.17-dev.9/README.md).

## 4.17-dev.8 – 2026-12-08 (canal Dev, essais — pas sur Google Play)

- Chromecast : la chaîne passe par le téléphone, au format accepté par le Chromecast ; refus expliqué.
- Plus de son de l'ancienne chaîne en écho au changement de chaîne ; compteur de la mosaïque juste.
- Appli plus légère (3,1 Mo de moins en 64 bits). Fichiers : [apk/dev/4.17-dev.8](apk/dev/4.17-dev.8/README.md).

## 4.17-dev.7 – 2026-12-08 (canal Dev, essais — pas sur Google Play)

- Remplacement d'abonnement : annulation plus complète (catégories, favoris communs) et retentée si elle échoue.
- Mon espace : commande annulée qui ne revient plus, relance qui n'écrase pas les changements récents, expiration fiable.
- Ajout de source qui continue hors de l'écran ; refus « HTTP 407 » expliqué ; import sélectif proposé sur les petits appareils. Fichiers : [apk/dev/4.17-dev.7](apk/dev/4.17-dev.7/README.md).

## 4.17-dev.6 – 2026-12-08 (canal Dev, essais — pas sur Google Play)

- Télécommande : la sélection ne saute plus toute seule dans le menu de gauche ni en haut de l'écran ; elle revient sur l'élément quitté.
- Guide des programmes : grille stable pendant la navigation, sélection gardée sur sa chaîne quand le guide se recharge.
- TV : option « Recevoir les vidéos même fermée » pour « Sur la TV ». Fichiers : [apk/dev/4.17-dev.6](apk/dev/4.17-dev.6/README.md).

## 4.17-dev.5 – 2026-12-08 (canal Dev, essais — pas sur Google Play)

- La clé de licence du forum n'est plus acceptée comme code de synchronisation.
- Compte à une connexion : nouvel essai automatique quand le fournisseur n'a pas encore libéré la connexion précédente.
- Stockage : le ménage retrouve aussi les fichiers oubliés ; « Oublier les ajustements » remet les compteurs à zéro. Fichiers : [apk/dev/4.17-dev.5](apk/dev/4.17-dev.5/README.md).

## 4.17-dev.4 – 2026-12-08 (canal Dev, essais — pas sur Google Play)

- Mon espace : nombre de chaînes, films ou séries à côté de chaque catégorie.
- Alerte sur l'accueil quand il reste moins de 300 Mo sur l'appareil.
- Chaînes 24/7 sans guide : le nom du programme diffusé s'affiche. Fichiers : [apk/dev/4.17-dev.4](apk/dev/4.17-dev.4/README.md).

## 4.17-dev.3 – 2026-12-07 (canal Dev, essais — pas sur Google Play)

- Si ExoPlayer fige l'image sur plusieurs chaînes d'un appareil, le direct s'ouvre directement avec VLC sur cet appareil (moteur Automatique).
- Fire TV : plus de fermeture sur « Choisir un fichier » ou « Restaurer » (pas de sélecteur de fichiers). Fichiers : [apk/dev/4.17-dev.3](apk/dev/4.17-dev.3/README.md).

## 4.17-dev.2 – 2026-12-07 (canal Dev, essais — pas sur Google Play)

- **Catégories depuis Mon espace** : choix des catégories à importer pour plusieurs sources de milliers de catégories, réparties équitablement ; une source trop grande est signalée au lieu de disparaître.
- Un changement fait sur l'appareil n'est plus écrasé par une demande plus ancienne du site ; une demande attend la fin d'une actualisation ou de la lecture, puis s'applique.
- « Appliquée » n'est affiché qu'après vérification sur l'appareil ; demandes gardées 7 jours et annulables.
- Version Test séparée (« MUVIXA Test ») installable à côté de MUVIXA. Fichiers : [apk/dev/4.17-dev.2](apk/dev/4.17-dev.2/README.md).

## 4.17-dev.1 – 2026-12-07 (canal Dev, essais — pas sur Google Play)

- Adresses de secours du fournisseur, import sélectif (pays, langues, catégories), favoris gardés en changeant de fournisseur, santé des abonnements, guides TV fusionnés, assistant de remplacement d'abonnement annulable, rapport de test 4.17.

## 4.15.1 – 2026-12-05

- **Correction** : plus de plantage sur Android 15 et plus quand Android arrête un service de fond (actualisation, téléchargement, enregistrement) qui dure trop longtemps.
- **Portails MAC** : le journal de diagnostic note la réponse exacte du portail pour le direct, et le test de source explique pourquoi une chaîne ne démarre pas.

## 4.15 – 2026-12-05

- **Réglages à distance** : tous les réglages de l'appareil se changent depuis muvixa.app ; bouton « Réglages à distance » (téléphone : ouvre la page avec le code ; TV : QR code à scanner).
- **Synchronisation** : un nouvel appareil reprend pays, langues et doublons du dernier appareil utilisé ; des listes jamais ouvertes sur un nouvel appareil n'effacent plus les catégories masquées et favoris des autres ; les portails MAC gardent leur identifiant d'origine. Une source supprimée puis rajoutée ne disparaît plus.
- **Portails MAC** : direct plus fiable (nouveau lien à chaque essai, HLS reconnu, adresse directe en secours) ; aide « MAG » précisée.
- **Écran Stockage** : place prise par usage, vider les affiches ; cache d'affiches adapté à l'appareil.
- **Continuer à regarder** : appui long « Retirer » ; suit la série en cours.
- **Espace client** : modifications de sources envoyées depuis le site (nom, mot de passe, guide TV, format du direct).
- Décodeur audio officiel de Media3 (AC3, E-AC3, DTS…), mêmes formats. Avertissement pour les sources en http://.
- Rapports automatiques anonymes des problèmes (désactivables) et mesures de performance.
- **Corrections** : plus de plantage en revenant vite dans le lecteur avec le son en arrière-plan (Freebox Pop) ; plus de plantage quand une actualisation échoue tout de suite ; listes M3U en HTTP 302 mal formé suivies. Merci aux testeurs du forum !

## 4.02 – 2026-12-02

- À propos : carte « 💜 Merci aux soutiens » avec les pseudos de ceux qui l'acceptent. Merci rico !
- Espace client : chaque appareil affiche son nombre de chaînes, films et séries ; un avertissement apparaît si les appareils n'ont pas les mêmes réglages de contenu (Seulement ma langue, pays, doublons), avec un bouton pour les aligner.

## 4.01 – 2026-12-02

- DNS sécurisé (Sources & réglages) : Automatique (DNS de l'appareil, Cloudflare en secours), Cloudflare, Google ou Quad9, pour les listes, le guide et la lecture ExoPlayer ; bouton vers le « DNS privé » d'Android pour VLC. Merci mimijoe.
- Accueil : « Reprendre ici à 42 min » pour un film ou un épisode commencé sur un autre appareil ces 3 derniers jours.
- Rapport : une ligne « Diagnostic » en tête (liste jamais à jour, actualisation qui recommence, horloge décalée, serveurs introuvables, saccades répétées, plantages, abonnement qui expire…).

## 4.00 – 2026-12-02

- Diagnostic : dans la fenêtre du code de rapport, les boutons sont empilés (Copier le code, puis Envoyer et Fermer) ; sur téléphone, « Envoyer » était coupé et « Fermer » invisible.

## 3.99 – 2026-12-02

- Espace client : chaque appareil a sa propre fiche dans la synchronisation, la liste « Mes appareils » ne perd plus un appareil quand deux se synchronisent en même temps (merci cacou13). Aide « Un appareil manque ? » et lien « Ajouter une source » sur la page des réglages.
- Rapport : une horloge d'appareil décalée (date ou heure fausse, qui fausse le guide et le replay) est signalée.

## 3.98 – 2026-12-02

- Diagnostic : après « Envoyer le rapport à MUVIXA », le code R-XXXXX s'affiche en grand dans une fenêtre (Copier le code, Envoyer…) et reste visible sous le bouton. Avant, il apparaissait en haut de la page, hors de vue.

## 3.97 – 2026-12-02

- Lecteur : le bouton Format agit aussi avec le moteur VLC (souvent utilisé pour les films et séries) : Adapter, Remplir (l'image remplit l'écran, les bords sont rognés) et Étirer, comme avec ExoPlayer. Merci cacou13.

## 3.96 – 2026-12-02

- Sources : l'actualisation de la liste se termine même si on quitte MUVIXA juste après l'avoir ouverte (avant, elle recommençait à zéro à chaque ouverture). Une notification discrète s'affiche pendant la mise à jour.
- Rapport : résultat de chaque actualisation (durée, nombre de chaînes, films, séries ou erreur), raison de la dernière fermeture de l'appli (Android 11+), et « appli en arrière-plan » distinguée d'un vrai manque de mémoire.

## 3.95 – 2026-12-02

- 🎄 Habillage de Noël jusqu'au 6 janvier : icône et bannière TV au bonnet, neige sur l'accueil, écran de démarrage festif, rangée « Spécial Noël » (films et séries de Noël de ton fournisseur). Désactivable : Sources & réglages › Décor de Noël.
- Télécommande téléphone : sur TV, bouton 📱 à côté de chaque champ de texte ; le texte tapé sur le téléphone s'y écrit même sans ouvrir le clavier de la TV.
- Enregistrements : supprime depuis le téléphone ceux faits sur la box.

## 3.94 – 2026-12-02

- Télécommande téléphone : passe désormais par muvixa.app ; nouvel onglet **Clavier** (le texte tapé s'écrit dans le champ sélectionné sur la TV, Entrée valide) et flèches, OK, retour, menu.
- Mises à jour (Plus › Mises à jour) : installation **automatique**, **en quittant** l'appli ou **manuelle** (demande de str35m).
- Enregistrements : ceux faits sur la box se regardent sur le téléphone, à la maison (Sur mes autres appareils).
- Ma liste : **Partager ma liste** (code ou lien muvixa.app/l/…) et **Importer une liste** ; seuls les noms sont partagés.

## 3.93 – 2026-12-02

- Menu Plus : la tuile « Mises à jour » ouvre une fenêtre avec le canal (Stable / Dev), la vérification et l'installation.
- Réglages : la section « Mises à jour » (en doublon) est retirée.
- Une vérification qui échoue (réseau, serveur) est signalée au lieu d'afficher « Tu as la dernière version ».

## 3.92 – 2026-12-02

- Espace client : le guide TV et la recherche d'émission s'affichent aussi quand aucun favori n'est une chaîne du direct (chaînes TNT, puis premières chaînes affichées ayant un guide).

## 3.91 – 2026-12-02

- **Enregistrer depuis l'espace client** : le guide envoyé au site comprend maintenant la TNT en plus des favoris, pour avoir toujours un guide où chercher. Le journal indique ce qui a été envoyé (utile si le guide reste vide).

## 3.90 – 2026-12-02

- **Correction** : avec beaucoup de chaînes, les favoris pouvaient manquer dans la liste envoyée à l'espace client, et le guide « Enregistrer une émission » restait vide. Les favoris, la TNT et les catégories de l'appli sont maintenant toujours envoyés.
- **Rappel à chaque diffusion** : dans la fiche d'un programme, ou depuis la recherche de l'espace client, une alerte au début de chaque épisode d'une série (sans l'enregistrer).

## 3.89 – 2026-12-02

- **Toutes les diffusions** : dans la fiche d'un programme (guide), « Toutes les diffusions » programme chaque nouvelle diffusion trouvée dans le guide. Aussi depuis l'espace client, avec la recherche (« Columbo », « Koh-Lanta »…). Liste des séries suivies dans Plus › Enregistrements.
- **Conflits d'enregistrement** : une alerte quand deux enregistrements se chevauchent sur le même abonnement (souvent une seule connexion autorisée). Aussi signalés dans l'espace client.
- **Enregistrement terminé** : notification « Columbo est enregistré », sur l'appareil qui enregistre et sur tes autres appareils (le téléphone quand c'est la box qui enregistre).
- **Espace client** : recherche d'une émission dans le guide de toutes les chaînes favorites.

## 3.88 – 2026-12-02

- **Enregistrements à distance** : sur muvixa.app, la liste des enregistrements de chaque appareil (programmés, en cours, terminés), à annuler ou supprimer d'un clic.
- **Rappels à distance** : 🔔 depuis le guide des favoris sur le site, l'appareil te prévient au début de l'émission.
- **GitHub** : présentation mise à jour avec toutes les nouveautés (espace client, mode simplifié, langue du contenu, taille du texte…).

## 3.87 – 2026-12-02

- **Enregistrer depuis l'espace client** : sur muvixa.app, Mon compte › Réglages de mes appareils › Enregistrer une émission. Choisis la box, une chaîne favorite et l'émission dans le guide : la box la programme à sa synchronisation suivante, même si tu n'es pas à la maison.
- **Annonces** : les messages importants (maintenance, nouveautés) s'affichent en bandeau sur l'accueil, et se ferment d'un geste.

## 3.86 – 2026-12-02

- **Profils depuis l'espace client** : prénom, avatar ou photo, profil enfant (heures autorisées, minutes par jour). Le code du profil est demandé s'il en a un.
- **Compteur anonyme** : une fois par jour, l'appli signale sa version, le type et le modèle d'appareil et sa langue, pour compter les appareils actifs. Aucun identifiant, rien sur ce que tu regardes. Détails dans la politique de confidentialité.

## 3.85 – 2026-12-02

- **Mode grand écran simplifié** (Sources & réglages › Apparence) : l'accueil ne montre plus que les chaînes favorites (ou la TNT) en très grandes tuiles, avec l'heure et deux gros boutons. Ni films ni séries. Idéal pour les personnes âgées.
- **Langue du contenu** (Plus › Catégories) : « Seulement ma langue » marche maintenant pour l'anglais, l'espagnol, l'allemand, l'italien, le portugais, le néerlandais et le polonais, plus seulement le français. La langue suit celle de l'appli, ou se choisit à part.
- **Films et séries par source** : dans la fiche d'une source, « Charger les films » et « Charger les séries » peuvent être désactivés. Bien plus léger pour les petites box.
- **Source en panne** : quand une source ne répond plus depuis 3 jours (alors que les autres répondent), un bandeau le signale sur l'accueil.
- Correction : deux abonnements qui expiraient en même temps pouvaient faire planter l'accueil.

## 3.84 – 2026-12-02

- **Taille du texte** : Sources & réglages › Apparence, de Petite à Très grande, pour toute l'appli (guide TV compris). Réglable aussi depuis l'espace client. Merci yaoun pour l'idée.
- **Envoyer le rapport à MUVIXA** : en un clic, sans copier-coller, même sur TV. L'appli affiche un code (R-XXXXX) à donner sur le forum ou à l'assistance. Le rapport masque toujours tes identifiants.

## 3.83 – 2026-12-01

- **Chaînes du direct depuis l'espace client** : la TNT (dans l'ordre des numéros), les thèmes et les bouquets de l'appli apparaissent en tête des catégories, avant celles du fournisseur.
- **Masquer les doublons** se règle aussi depuis l'espace client, appareil par appareil.

## 3.82 – 2026-12-01

- **Langue de l'appli** : le changement s'applique tout de suite, sans redémarrer l'appli, et on revient sur Sources & réglages. Sur certains téléphones (Android 17), le redémarrage fermait l'appli sans la rouvrir.

## 3.81 – 2026-12-01

- **Langue de l'appli** : changer de langue ne ferme plus l'appli (Android 16 et 17). Elle redémarre d'elle-même dans la nouvelle langue.
- **Pays chargés depuis l'espace client** : sur muvixa.app, Mon compte › Réglages de mes appareils, coche les pays et langues à charger en plus du français (Royaume-Uni, Espagne…), appareil par appareil. Moins de chaînes chargées, c'est une appli plus légère sur les petites box.
- **Chaînes du direct depuis l'espace client** : favoris, ordre (glisser-déposer), noms et chaînes masquées, pour chaque profil. La liste des chaînes chargées est envoyée chiffrée, à part, seulement quand elle change.

## 3.80 – 2026-12-01

- **Catégories depuis l'espace client** : sur muvixa.app, Mon compte › Réglages de mes appareils › Catégories. Masque ou épingle les catégories du direct, des films et des séries pour chaque profil, ou d'un coup par pays et langue (ex. tout le Royaume-Uni). Le changement suit le profil sur tous tes appareils.
- La liste des catégories est envoyée chiffrée avec ton code de synchronisation, seulement quand elle change : notre serveur ne peut pas la lire.

## 3.79 – 2026-12-01

- **Réglages à distance** : sur muvixa.app, Mon compte › Réglages de mes appareils. Moteur vidéo, qualité des chaînes, mémoire tampon, langues, sous-titres et habitudes se règlent depuis un ordinateur ou un téléphone, pour un appareil ou tous d'un coup. Chaque appareil les applique à sa prochaine ouverture ; ils restent modifiables dans l'appli.
- **Nom de l'appareil** : dans Sources & réglages › Synchronisation, donne un nom à chaque appareil (« Box salon »…) pour le reconnaître dans ton espace client.

## 3.78 – 2026-12-01

- **Replay** : une barre de progression couvre toute l'émission, même quand le fournisseur ne donne pas sa durée. On s'y déplace au doigt ou avec ◀ ▶ (de plus en plus vite si on maintient). Les boutons avancer/reculer vont aussi plus loin quand on appuie plusieurs fois d'affilée (10 s, 30 s, 1 min, 2 min).
- **Synchronisation au démarrage** : elle attend maintenant la fin du chargement. Avant, sur box, la licence était réactivée et toutes les sources réimportées à chaque ouverture (lent, et beaucoup de mémoire utilisée).
- **Forfait** : un appareil passé à Premium libère les abonnements qu'il réservait au temps du forfait gratuit, pour qu'un autre appareil puisse les utiliser.
- **Listes M3U** : films et séries reconnus même sans extension de fichier (type annoncé par la liste, catégorie VOD, titre avec année ou S01E01).
- **VPN** : l'indicateur ne dit plus « VPN actif » quand le VPN est coupé (NordVPN laissait une connexion en veille).
- **Catégories** : dans « Catégories du fournisseur », l'œil barré masque une catégorie (ex. chaînes, films ou séries UK) ; bouton « Gérer les catégories » pour tout régler par pays et langue.

## 3.77 – 2026-12-01

- **Portails Stalker (codes MAC)** : comme la lecture depuis la 3.74, la mosaïque, les enregistrements et les téléchargements se présentent maintenant comme une box MAG. Certains serveurs les refusaient.

## 3.76 – 2026-12-01

- **Android 16** : MUVIXA cible maintenant Android 16, comme l'exige Google Play pour toute nouvelle version.
- **Lecteur** : le bouton Retour (télécommande, geste ou bouton à l'écran) passe par le système de retour officiel d'Android. Il ferme toujours d'abord le panneau ouvert, puis la petite fenêtre, puis le lecteur.

## 3.75 – 2026-12-01

- **Mon compte MUVIXA** : dans À propos, un lien ouvre ton espace sur muvixa.app (licence, appareils reliés, factures). Sur TV, un QR code à scanner avec le téléphone.

## 3.74 – 2026-12-01

- **Portails Stalker (codes MAC)** : la lecture utilise maintenant l'identité d'une box MAG, comme pour la connexion au portail. Beaucoup de serveurs de flux refusaient les chaînes sans elle (« Lecture impossible », et « aucune des 3 chaînes testées ne démarre » dans le diagnostic).

## 3.73 – 2026-12-01

- **Trakt en production** : MUVIXA n'est plus limitée à 16 comptes Trakt. Les comptes reliés avec l'ancienne version doivent être reliés une fois de plus (Sources & réglages › Trakt).
- **Synchronisation** : le texte explique maintenant que tes sources sont aussi synchronisées, chiffrées avec ton code.
- **À propos** : mention Trakt ajoutée.

## 3.72 – 2026-12-01

- **Favoris à la télécommande** : appui long sur une chaîne › « Ajouter aux favoris » (ou « Retirer des favoris »), sans viser le petit cœur.
- **Recherche** : bouton « Effacer » pour vider les recherches récentes.
- **Portails Stalker** : options avancées facultatives pour saisir le numéro de série (SN), le Device ID et le Device ID 2 donnés par certains fournisseurs.
- **Format d'image** : le format choisi (Adapter, Remplir, Étirer) est gardé d'une chaîne ou d'un épisode à l'autre, y compris avec le lecteur VLC, qui le perdait au changement de vidéo.

## 3.71 – 2026-12-01

- Synchronisation : ton code n'est plus jamais envoyé, seulement son empreinte. Le code sert de clé de chiffrement à tes sources : nos serveurs ne peuvent donc plus les lire, même en théorie.
- Une source renommée depuis ton espace client sur muvixa.app prend son nouveau nom sur tous tes appareils à la synchronisation suivante.

## 3.70 – 2026-12-01

- Moteur VLC mis à jour (3.6.5) : compatible avec les téléphones et TV récents qui utilisent des pages mémoire de 16 Ko (exigence Google).
- Les échanges avec les services MUVIXA (licences, synchronisation, mises à jour, fiches) se font uniquement en HTTPS ; tes sources IPTV en HTTP restent bien sûr acceptées.

## 3.69 – 2026-12-01

- Synchronisation : une source ajoutée depuis l'espace client sur muvixa.app (ou depuis un autre appareil) n'est plus jamais perdue, même si cet appareil a modifié ses sources entre-temps.

## 3.68 – 2026-12-01

- Accueil, Films, Séries : les affiches du haut se font défiler à la main, en glissant au doigt, avec les flèches ‹ › à la télécommande ou en touchant les petits points. Le défilement automatique repart ensuite depuis l'affiche choisie.

## 3.67 – 2026-12-01

- Direct : appui long sur une chaîne › « Renommer » ou « Masquer cette chaîne » (toutes ses versions SD, HD, 4K ensemble). Les chaînes masquées ou renommées se retrouvent dans Plus › Catégories, avec « Afficher » et « Nom d'origine ».
- Enregistrements : nouveau choix « Partage réseau (NAS) » (SMB 2 et 3) avec adresse, utilisateur et mot de passe, testé avant d'être enregistré. Le mot de passe reste chiffré sur l'appareil. Si le NAS ne répond pas, l'enregistrement se fait quand même sur l'appareil.
- Les enregistrements sur le NAS se relisent dans MUVIXA (avec VLC) et peuvent être copiés ou supprimés comme les autres.

## 3.66 – 2026-12-01

- Direct : appui long sur une chaîne › « Déplacer dans la liste » pour la monter, la descendre, ou la mettre tout en haut / tout en bas. Fonctionne dans chaque catégorie et dans les favoris, à la télécommande comme au doigt.
- L'ordre choisi est suivi par le zapping et synchronisé avec tes autres appareils ; « Ordre d'origine » le remet comme avant.

## 3.65 – 2026-12-01

- Fin d'épisode : l'épisode en cours n'est plus coupé avant la fin. La carte « Épisode suivant » s'affiche pendant le générique, l'épisode suivant démarre à la vraie fin (ou tout de suite si tu appuies sur Lire).
- Lecteur : boutons Épisode précédent et Épisode suivant à côté des boutons 10 s.
- Rapport de diagnostic : état des sources et de la licence noté à chaque lancement.

## 3.64 – 2026-12-01

- Les sources récupérées par la synchronisation sont importées une par une et jamais pendant que tu regardes (sur une petite box, l'import figeait l'image).
- L'actualisation d'une source passe en priorité basse : la lecture reste fluide si tu lances une chaîne pendant ce temps.

## 3.63 – 2026-11-30

- Sur TV et box, la nouvelle version est proposée dès l'ouverture de l'appli (elle n'arrivait qu'après le chargement du guide).
- Mention TMDB mise à jour dans À propos.

## 3.62 – 2026-11-30

- Fiches films et séries, affiches HD et bandes-annonces disponibles pour tous, sans clé TMDB personnelle (fournies par MUVIXA ; une clé perso reste utilisée en priorité).

## 3.61 – 2026-11-30

- **Lecture impossible** : le message s'utilise à la télécommande, avec **Réessayer** sélectionné d'office (Retour le ferme).
- **Synchronisation** : quand plusieurs sources arrivent d'un autre appareil, le guide TV n'est chargé qu'une fois à la fin, au lieu d'une fois par source (bien plus léger sur les box comme la Freebox Pop).

## 3.60 – 2026-11-30

- **Profils** : un profil supprimé ne revient plus au redémarrage ni par la synchronisation entre appareils (la suppression est maintenant transmise aux autres appareils).

## 3.59 – 2026-11-30

- **Trakt** : dans Sources & réglages › Trakt, relie ton compte avec un code (QR code vers trakt.tv). Ce que tu regardes jusqu'au bout, ou marques « vu », est envoyé sur Trakt ; ton historique Trakt affiche la pastille « vu » sur les films et épisodes déjà regardés ailleurs.
- **Replay plus fluide** : les replays en .ts sont lus avec les mêmes réglages que le direct (fin des gels d'image et de son sur certains flux). Si un replay saccade encore avec ExoPlayer, MUVIXA passe tout seul sur VLC, au même endroit.

## 3.58 – 2026-11-30

- **Télécommande** : en ouvrant une tuile de Plus (Sources & réglages, Ma liste…) ou en revenant en arrière, la sélection arrive directement dans l'écran, plus besoin de la flèche droite.
- **Licence synchronisée** : avec le même code de synchronisation, ta clé Premium ou le code forum msieurlolo s'active tout seul sur tes autres appareils (chiffrée, jamais lisible par le serveur). Fonctionne même depuis un appareil encore en gratuit.
- **Nouvelle version** : une fenêtre l'annonce à l'ouverture de l'appli (une seule fois par version).
- Code forum : peut être remplacé depuis l'administration du site en cas de fuite.

## 3.57 – 2026-11-30

- **Mises à jour plus visibles** : quand une version est disponible, elle s'affiche tout en haut de Plus et la télécommande arrive directement sur « Installer ». Nouvelle tuile **Mises à jour** pour vérifier à tout moment (« tu as la dernière version »).
- **Fenêtre d'erreur** (après un plantage) : elle s'utilise maintenant à la télécommande (Envoyer le rapport, Fermer).
- Sur TV, la tuile « Quitter » de Plus est retirée : le bouton Quitter reste dans le menu latéral.
- Trakt : intégration prête, activée dans une prochaine version.

## 3.56 – 2026-11-30

- **Menu Plus** redessiné pour la TV : grille régulière de trois colonnes, tuiles de même hauteur, textes plus lisibles.
- **Télécommande** : OK ou flèche droite sur l'onglet Plus place directement la sélection sur ton profil (et sur « Regarder » pour Accueil, Films et Séries).
- **Bandes-annonces** : bouton « Bande-annonce » sur les fiches et le carrousel, lecture dans l'appli (sans appli YouTube), et bande-annonce muette en fond de l'affiche à la une (réglable dans Sources & réglages › TMDB). Clé TMDB nécessaire.
- **Vérifier la clé TMDB** : nouveau bouton dans Sources & réglages.
- **VPN** : indicateur « VPN actif / inactif » en haut de Plus.
- **Raccourci vers une appli** : dans Plus, choisis une appli (ton VPN par exemple) pour l'ouvrir sans quitter MUVIXA ; appui long pour la changer.
- **Suppression d'une source** : plus de blocage « Fermer ou attendre » avec beaucoup de sources.

## 3.55 – 2026-11-30

- Fenêtre « Fonction Premium » avec un bouton **Voir les forfaits** quand une fonction n'est pas incluse dans le forfait gratuit (nouvelle source, profils, synchronisation, canal Dev).
- **Mon forfait** : le forfait gratuit affiche ses limites (1 source · 1 profil · 1 appareil).
- Les ventes de Premium sont ouvertes sur [muvixa.app/tarifs](https://muvixa.app/go/github-tarifs). Membres du forum msieurlolo : Premium à vie avec le code publié sur le forum.

## 3.54 – 2026-11-30

- Menu Plus réorganisé.
- Forfait gratuit : un abonnement sur un seul appareil (dès l'ouverture des ventes).
- Portails Stalker plus tolérants, erreurs plus parlantes.

## 3.53 – 2026-11-30

- Avantages Premium appliqués (sources, profils, synchronisation, canal Dev) dès l'ouverture des ventes.

## 3.52 – 2026-11-30

- Code commun pour la licence à vie des membres du forum msieurlolo.

## 3.51 – 2026-11-30

- Écran « Mon forfait » relié à muvixa.app (clés de licence, appareils, licence à vie msieurlolo).

## 3.50 – 2026-11-30

- Correctif d'un plantage de mémoire sur certaines TV (Mi TV).
- Clavier : ne s'ouvre qu'avec OK sur la télécommande.
- Menu TV : la sélection entre directement dans l'écran choisi.
- Rapport de diagnostic récupérable sur le téléphone par QR code.
- Nouvelle tuile Android TV.
- Licence à vie pour les membres du forum msieurlolo.

## 3.49 – 2026-11-30

- Portails Stalker / MAG (adresse du portail + adresse MAC).
- Canal de mise à jour Stable ou Dev (essais).
- Sauvegarde chiffrée par mot de passe.
- Diagnostic par source.
- Moins de mémoire utilisée pendant la lecture sur les TV peu dotées.

## 3.48 – 2026-11-30

- Plusieurs grosses listes M3U tiennent sur les TV peu dotées (beaucoup moins de mémoire utilisée).
- Rubrique ⏪ Replay dans le guide, et reprise de l'émission en cours depuis le début.
- Avertissement au moment de caster un MKV vers un Chromecast.

## 3.47 – 2026-11-30

- Replay sur 24 h depuis le guide TV, pour les chaînes qui le proposent.

## 3.46 – 2026-11-30

- Clavier à la télécommande : ouverture avec OK uniquement, plus d'ouverture automatique.
- Import des gros fichiers et liens M3U (100 Mo et plus).
- Messages d'erreur plus clairs à l'ajout d'un lien M3U.

## 3.45 – 2026-11-27

- Correctif : quand le fournisseur numérote plusieurs épisodes pareil (Kaamelott, compilations…), l'épisode suivant relançait toujours le même. MUVIXA suit maintenant l'ordre réel de la liste, et saute un « suivant » qui pointe sur le même fichier.

## 3.44 – 2026-11-27

- Écran de démarrage animé aux couleurs de la bannière : le logo rebondit, « Votre TV. Vos contenus. Vos règles. », puis les icônes des appareils s'allument tour à tour pendant le chargement. Il ne rallonge jamais le chargement.
- Épisode suivant : il ne démarre plus avant la fin de l'épisode. La carte « Épisode suivant » apparaît pendant les dernières secondes (au plus 8 % de l'épisode, pratique pour les épisodes courts) et l'épisode suivant se lance à la vraie fin. Le passage anticipé ne se fait que pour une série dont tu as déjà sauté le générique avec « Lire », et avec la vraie durée du flux.
- Les génériques appris par les versions précédentes (parfois faussés) sont remis à zéro.

## 3.43 – 2026-11-27

- Logo unifié : l'en-tête, le menu latéral sur TV, l'écran de démarrage et la présentation affichent maintenant le vrai logo MUVIXA, identique à l'icône de l'appli.

## 3.42 – 2026-11-27

- Télécommande : le menu d'un épisode (OK maintenu) s'ouvre au relâchement et reste affiché (il se refermait aussitôt).
- Télécommande : les pages « À propos & soutien » et « Statistiques » défilent avec les flèches.
- Remerciements : Enzo rejoint la liste des testeurs.
- Page GitHub : fonctionnalités, questions fréquentes et captures d'écran mises à jour.

## 3.41 – 2026-11-26

- Nouvel écran « À propos & soutien » (onglet Plus) : version, soutien du projet sur Ko-fi (QR code sur TV), remerciements aux testeurs, bibliothèques utilisées.
- Épisodes à la télécommande : OK maintenu ouvre un petit menu (vu / non vu, télécharger l'épisode). Sur téléphone, l'appui long marque toujours directement vu / non vu.
- Avance rapide sur la barre de lecture plus douce en restant appuyé : un pas toutes les 0,4 s, de 10 s jusqu'à 2 min au maximum.

## 3.40 – 2026-11-26

- Barre de lecture à la télécommande : ◀ ▶ avancent de plus en plus vite (10 s, 30 s, 1 min, 2 min, 5 min) en maintenant ou en appuyant plusieurs fois. La position visée s'affiche, la lecture y saute au relâchement.
- Épisode suivant : petite carte discrète dans le coin, proposée plus tard (45 s avant la fin par défaut) pour ne plus couper la fin de l'épisode.
- Appui long sur OK à la télécommande : marque un épisode vu / non vu (et l'incrustation d'une chaîne fonctionne aussi). L'icône de téléchargement ne prend plus le focus.

## 3.39 – 2026-11-26

- Séries : les épisodes déjà vus ont une pastille verte ✓. Appui long sur un épisode pour le marquer « vu » ou « non vu ». Suit le profil sur les appareils synchronisés.
- La fiche d'une série propose le premier épisode pas encore vu.
- Historique : nouveau bouton « Effacer l'historique des chaînes » (les chaînes disparaissent aussi de « Récemment » sur l'accueil).
- Correctif : un film ou un épisode terminé pouvait réapparaître dans « Continuer » après une synchronisation.

## 3.38 – 2026-11-26

- Historique : dans Sources & réglages, deux boutons « Effacer l'historique des films » et « Effacer l'historique des séries ». Les titres en cours disparaissent aussi de « Continuer » sur l'accueil, et ne reviennent pas avec la synchronisation.

## 3.37 – 2026-11-26

- Qualité des chaînes : dans Sources & réglages › Lecture, choisis Automatique, 4K, Full HD, HD, SD ou HEVC. La TNT et toutes les chaînes en plusieurs versions suivent ce choix (HD ou SD pour l'ADSL).
- Son compatible pour VLC : nouvelle option pour les box où un film ou une série a l'image sans le son.
- Infos du flux (VLC) : chaque piste son est détaillée (nom, format, canaux), la piste en cours est marquée.

## 3.36 – 2026-11-26

- Choix du pays : sous « Source », une ligne « Pays » (Tous · 🇫🇷 France · 🇪🇸 Espagne…) dans le Direct, les Films et les Séries. Elle n'apparaît que s'il y a plusieurs pays. La France est toujours en premier.
- Noms des pays traduits dans les 8 langues.

## 3.35 – 2026-11-26

- Profils : le nom se modifie (crayon à côté de « Mon profil »).
- Bouton « Quitter MUVIXA » aussi sur téléphone, en bas de l'onglet Plus.
- Catégories : « Tout afficher » affiche aussi toutes les langues quand le filtre « Français de France » est actif (avant, rien ne changeait).
- Comptes Xtream ajoutés depuis la télécommande web : format choisi automatiquement, comme dans l'appli.
- Derniers textes non traduits (codes de profil, recherche vocale, notification de lecture…).

## 3.34 – 2026-11-26

- Avatar photo : dans Profils, touche 📷 pour choisir une photo de ta galerie. Elle est recadrée, allégée, et suit ton profil sur tes appareils synchronisés (TV comprise).

## 3.33 – 2026-11-26

- Pays et langues en plus du français : dans Plus › Catégories, toucher un pays (Espagne, Italie…) l'ajoute au français, chaînes, films et séries compris. Avant, il restait vide quand « Français de France uniquement » était actif.
- Validité de l'abonnement affichée en couleur dans Sources & réglages : date de fin et jours restants (vert, orange sous 30 jours, rouge sous 7 jours).
- Correctif : avec l'interface en espagnol, allemand, italien, portugais, néerlandais ou polonais, un compte Xtream actif pouvait être refusé à l'ajout.
- Correctif : erreurs « accès refusé » et « trop de connexions » reconnues quelle que soit la langue.

## 3.32 – 2026-11-26

- Télécommande : la présentation du premier lancement répond enfin aux flèches (le menu caché dessous gardait le focus). Le premier choix est sélectionné d'office.
- Champs de saisie : haut et bas en sortent, et le champ actif est entouré (on n'y reste plus bloqué sur les box).
- Plusieurs fournisseurs : choix de la source (Toutes, ou une seule) en haut du direct, des films et des séries.
- Bouton Quitter dans le menu, sur TV et box.
- Ajout des liens depuis un ordinateur : l'adresse du clavier distant s'affiche à côté du QR code.
- Guide TV plus rapide : sources lues en même temps, dates lues bien plus vite, chaînes inutiles ignorées.
- Page de téléchargement : sur TV et box, toujours la version armeabi-v7a.

## 3.31 – 2026-11-26

- Interface disponible en espagnol, allemand, italien, portugais, néerlandais et polonais (en plus du français et de l'anglais). La langue suit celle de l'appareil, réglable dans Sources & réglages.
- Jours et mois affichés dans la langue choisie (guide TV, statistiques, rappels).
- Widget traduit dans les 8 langues.

## 3.30 – 2026-11-26

### Ajouté
- « À regarder plus tard » : bouton sur les fiches films et séries, rangée sur l'accueil et dans Films/Séries, retrait automatique une fois vu ; synchronisé entre appareils.
- Rangées « Parce que tu as regardé… » propres à chaque profil.
- Widget pour l'écran d'accueil du téléphone : reprendre la lecture et 4 chaînes favorites.

## 3.29 – 2026-11-26

### Ajouté
- Qualité automatique du direct : bascule vers une version plus légère de la même chaîne en cas de saccades, gardée 30 minutes.
- Recherche dans le guide TV : programmes en cours et des 7 prochains jours, avec rappel ou enregistrement.
- Lecteur sur téléphone : glisser horizontalement pour avancer ou reculer, ou pour changer de chaîne en direct.

## 3.28 – 2026-11-26

### Modifié
- « Passer le générique » affiché 12 secondes seulement au début de l'épisode.
- Épisode suivant proposé dès le début du générique de fin, y compris quand la vidéo n'annonce pas sa durée ; lancement automatique après 10 s.
- Début du générique de fin appris pour chaque série quand on passe à l'épisode suivant.

## 3.27 – 2026-11-26

### Ajouté
- Interface en anglais : suit la langue de l'appareil, réglable dans Sources & réglages (Langue · Language).
- En anglais, tout le catalogue est affiché par défaut au premier lancement.

## 3.26 – 2026-11-26

### Ajouté
- Hors ligne : téléchargement de films, d'épisodes ou de saisons entières, lecture sans connexion (Plus › Hors ligne).
- Reprise des téléchargements interrompus ; pause automatique pendant une lecture en ligne pour ne pas occuper la connexion de l'abonnement.

## 3.25 – 2026-11-26

### Modifié
- Films et séries rangés sur le stockage (base SQLite) au lieu de la mémoire : listes lues page par page, recherche, tris et catégories calculés par la base. La mémoire ne dépend plus de la taille des abonnements.
- Première ouverture : rangement en arrière-plan, signalé par une pastille.

## 3.24 – 2026-11-26

### Ajouté
- Sur TV, téléchargement automatique des mises à jour en arrière-plan (jamais pendant une lecture), puis installation en un clic.
- Accueil Android TV : rangées « MUVIXA · TNT » et « MUVIXA · À l'affiche », en plus des favoris et de « Continuer à regarder ».

## 3.23 – 2026-11-26

### Corrigé
- La 3.22 se fermait dès l'ouverture : une règle de tri des titres était refusée par Android.

### Ajouté
- Présentation guidée au premier lancement : langue, abonnement, appareils reliés.
- Télécommande : taper 1 à 26 ouvre la chaîne de la TNT portant ce numéro, avec aperçu du nom pendant la saisie.
- Sur TV, après un plantage, le rapport s'affiche en QR code à scanner avec le téléphone.

## 3.22 – 2026-11-26

### Ajouté
- Films et séries façon plateforme : affiche qui défile, tuiles par plateforme, rangées Box-office, Nouveautés, genres.
- Direct rangé comme une box : TNT en premier avec la numérotation officielle, puis thèmes, bouquets des opérateurs et plateformes.
- Une seule version par chaîne (la meilleure qualité, les autres en secours) et une seule fiche par film ou série, avec bascule automatique vers une autre source.
- Durée des films et des épisodes, heure de fin pendant la lecture.
- Ajout d'une source en collant simplement le lien ou le message du fournisseur.
- Son AC3, E-AC3 et DTS décodé directement (FFmpeg).

### Modifié
- Français de France seulement par défaut (réglable) : beaucoup moins de mémoire utilisée.
- Catégories d'origine du fournisseur rangées à part.

### Corrigé
- Plantages sur les TV avec plusieurs gros abonnements (manque de mémoire).
- Message clair quand une adresse est bloquée par un DNS privé ou un bloqueur de publicités.

## 3.21 – 2026-11-25

### Ajouté
- Format du direct automatique : MUVIXA mesure la fluidité et garde le meilleur entre MPEG-TS et HLS, source par source.

## 3.20 – 2026-11-25

### Modifié
- Retrait du passage automatique en HLS, qui provoquait des refus « trop de connexions » chez les abonnements à une seule connexion.
- Diagnostic plus détaillé du découpage du direct par le serveur.

## 3.19 – 2026-11-25

### Corrigé
- Chromecast : le son revient sur le direct ; la lecture sur le téléphone est vraiment coupée pendant la diffusion, puis reprend au même endroit.
- Erreur HTTP 509 : attente que le fournisseur libère la connexion au lieu de réessayer en boucle.

## 3.18 – 2026-11-25

### Corrigé
- Chromecast : première correction du son absent sur le direct.

## 3.17 – 2026-11-25

### Modifié
- Un morceau de direct renvoyé à l'identique n'est plus retéléchargé.
- Le message « le flux saccade » ne s'affiche plus qu'une fois par séance.

## 3.16 – 2026-11-25

### Corrigé
- Direct sans passages répétés quand le serveur renvoie un morceau déjà vu (recalage sur l'horloge du flux).

## 3.15 – 2026-11-25

### Corrigé
- Direct : réouverture continue quand le serveur coupe la connexion toutes les 20 secondes environ.

### Modifié
- Vérification automatique des chaînes désactivée par défaut.
- Rapport de diagnostic plus court, événements récents en premier.

## 3.14 – 2026-11-25

### Corrigé
- Reconnexion automatique quand le fournisseur coupe le flux, avec reprise au même endroit pour un film ou un épisode.

## 3.13 – 2026-11-25

### Corrigé
- Épisode suivant après une reprise depuis « Continuer ».
- Catalogues environ 25 % plus légers en mémoire.

### Ajouté
- Détail du plantage affiché au lancement suivant, et mode sans échec après plusieurs plantages.

## 3.12 – 2026-11-25

### Ajouté
- Mémoire tampon adaptative, mémorisée pour chaque chaîne.

### Modifié
- Ouverture environ 4 fois plus rapide avec les gros catalogues.

## 3.11 – 2026-11-25

### Ajouté
- « Qui regarde ? » à l'ouverture, « Sur la TV », statistiques de visionnage, enregistrements sur clé USB ou disque.

### Corrigé
- Gels toutes les 10 secondes et fermetures pendant les mises à jour, petits sauts de l'écran.

## 3.10 – 2026-11-25

### Ajouté
- Épisode suivant automatique, enchaînement des saisons, « Passer le générique ».
- Suggestions du même genre à la fin d'un film.
- Incrustation d'une deuxième chaîne, aperçu en direct, reprise d'un appareil à l'autre, « Tu regardes toujours ? ».

### Corrigé
- Plantage du bouton Chromecast, sources en double après synchronisation.

## 3.9 – 2026-11-25

### Ajouté
- Télécommande par téléphone refaite (temps réel, reste reliée).
- Liste des chaînes façon box et bandeau d'informations pendant la lecture.
- Assistant Google, suivi des séries, temps d'écran pour les profils enfants.

## 3.8 – 2026-11-25

### Ajouté
- Liste des chaînes pendant la lecture, télécommande par téléphone, différé de 30 s, enregistrements, alertes sport, code et avatar par profil.
- Chaînes hors service repérées et masquées.

## 3.7 – 2026-11-25

### Ajouté
- Catégories intelligentes (Nouveautés, Box-office, mieux notés, 4K, plateformes, genres), catégorie « Adultes » unique, catégories épinglées.
- Numéros de chaîne fixes, pause du direct, démarrage automatique avec la TV.

## 3.6 – 2026-11-25

### Corrigé
- Message « Lecture impossible » fermable, navigation TV complète, guide aligné sur l'heure, nombreuses retouches de mise en page.

## 3.5 – 2026-11-25

### Corrigé
- Plantages par manque de mémoire avec les gros catalogues, sources en double, fluidité du défilement.

## 3.4 – 2026-11-24

### Ajouté
- Contenus adultes réglables par profil, sélection des catégories par pays et langue, doublons masqués.

