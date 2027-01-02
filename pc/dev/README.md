# MUVIXA pour Windows — préversion 1.10.42

La version PC de MUVIXA, **en préversion** : elle reprend peu à peu toutes les fonctions de l'appli Android, avec une ergonomie pensée pour la souris et le clavier. Elle peut encore avoir des défauts : tes retours sur le forum sont les bienvenus.

> [!IMPORTANT]
> MUVIXA est **uniquement un lecteur**. Il ne fournit, n'héberge et ne vend **aucune chaîne ni aucun contenu** : tu l'utilises avec tes propres abonnements (lien M3U, accès Xtream Codes ou portail).

## Télécharger

| Fichier | Taille | SHA-256 |
|---|---|---|
| **[MUVIXA-PC-dev-installation.zip](https://github.com/Julhid/muvixa-releases/releases/download/pc-dev/MUVIXA-PC-dev-installation.zip)** (conseillé : passe partout) | 116 Mo | `72da9bd63b49b7bc3e50148c6f7c0b55b9418ebc2efef8ddf292b438a9fc0247` |
| [MUVIXA-PC-1.10.42-installation.exe](https://github.com/Julhid/muvixa-releases/releases/download/pc-dev/MUVIXA-PC-1.10.42-installation.exe) (l'installeur seul) | 116 Mo | `eb555e6f0ea0662e77300d5442ecb76d7c6f9052e1e811a977c8b0d23fe499cb` |

Windows 10 ou 11, 64 bits. Le lecteur vidéo (moteur VLC) est inclus : rien d'autre à installer.

## Installer

1. Ouvre le `.zip` et lance `MUVIXA-PC-1.10.42-installation.exe`.
2. Windows peut afficher « Windows a protégé votre ordinateur » (l'installeur n'est pas encore signé) : clique sur **Informations complémentaires**, puis **Exécuter quand même**.
3. Suis l'assistant. Pas besoin de droits d'administrateur si tu choisis l'installation pour toi seul.

Déjà installée ? Installe simplement par-dessus : tes sources, favoris, enregistrements et réglages sont gardés. Ensuite, MUVIXA se met à jour toute seule, quand rien n'est en lecture ni en enregistrement.

**Licence** : la même clé que sur Android (ou ton accès membre du forum) se saisit dans Réglages › Compte.

## Ce que fait déjà la version PC

- Direct avec guide TV complet (7 jours, replay quand ta source le permet), pause du direct, versions d'une chaîne (HD, Full HD, 4K) au choix.
- Films et séries, reprise là où tu t'es arrêté, Trakt.
- Enregistrements programmés (« Toutes les diffusions » d'une émission), sur le PC, un disque externe ou un NAS.
- Sport Center (chaque match avec sa meilleure chaîne, scores, fiches de compétition, multi-matchs), « Mes chaînes » à thème, mosaïque, pronostics, vidéos du PC et du NAS, profils, synchronisation avec tes autres écrans.
- Raccourcis clavier : Espace (pause), F (plein écran), ← → (±10 s), ↑ ↓ (chaînes), chiffres (numéro de chaîne).

## Nouveautés de la 1.10.42

- **Correction** : plus de message « Erreur inattendue » en affichant « Mes chaînes ».
- **Premier lancement guidé**, comme sur Android : choix de l'accueil, ajout de ton abonnement (ou essai avec la démo), puis les pays.
- **Ma langue** : choisis la langue des chaînes, films et séries gardés par « Seulement ma langue ».
- **Films et séries sans ta langue audio** masqués si tu le demandes, une fois leur langue vérifiée (fiche ouverte ou lecture).
- **Aperçu en direct** de la chaîne survolée dans la liste (réglage, demande 2 connexions sur ton abonnement).
- **Vérifier toutes les chaînes** chaque semaine ou tout de suite, une par une, jamais pendant que tu regardes.

## Nouveautés de la 1.10.39

- **Accueil comme sur Android** : « Votre espace » avec l'heure, l'affiche qui défile, les tuiles Direct / Films / Séries, « Reprendre là où tu t'es arrêté » et les rangées dans le même ordre (réglable, avec « Remettre l'accueil dans l'ordre d'origine »).
- **Mêmes couleurs et mêmes noms** que l'appli Android (Guide, Ma liste, Enregistrements), réglages repris avec les mêmes textes.
- **Une seule entrée par chaîne** : les versions d'une même chaîne sont regroupées dans le Direct et le Guide (désactivable).
- **Mode d'utilisation** : Sport, TNT, Info, Jeunesse, Musique, Cinéma ou Séries uniquement, proposé une fois sur l'accueil et modifiable dans Réglages › Contenu.
- **Pays masqués** d'un coup dans « Catégories masquées », **profils masqués** sur ce PC ou sur tous tes appareils.
- **Lecteur externe** : ouvre tes vidéos dans VLC, MPC-HC, MPC-BE, PotPlayer ou mpv si tu préfères (le lecteur de MUVIXA reste conseillé : reprise, pause du direct et enregistrements n'existent qu'avec lui).
- **Son Dolby et DTS** : envoyé tel quel à ton ampli ou décodé par l'appli.
- Rappels des matchs réglables (2, 5, 15 ou 60 minutes avant), confirmation avant de quitter, synchronisation automatique des sources (désactivable), ta propre clé TMDB pour les fiches.

## Corrections de la 1.10.35

- Les catégories que tu réaffiches restent affichées sur tous tes appareils (le PC ne les oublie plus à la synchronisation).

## Nouveautés de la 1.10.34

- Sport Center comme sur Android : chaque match une seule fois avec la meilleure chaîne et les autres, scores et reports, recherche (« Quand joue Marseille ? »), fiches de compétition, multi-matchs en mosaïque, résumé de tes matchs en notification.
- « Mes chaînes » : jusqu'à six chaînes à thème faites avec tes films, avec un vrai programme.
- Favoris d'une autre appli (import), favoris « en attente » retrouvés dès qu'une source les propose.
- Choix des pays au premier chargement d'une liste, heure à l'écran pendant la lecture.
- Boutons ◀ ▶ pour faire défiler la rangée des sources (Maj + molette marche toujours).

## Corrections de la 1.10.33

- Petites corrections.

## Corrections de la 1.10.32

- Les rangées qui dépassent (sources du Direct, saisons, sports, profils…) défilent à la molette, en glissant à la souris ou avec les flèches au bord ; avec beaucoup de sources, un bouton ouvre leur liste complète.
- Les anciens installeurs de mise à jour sont effacés après une mise à jour réussie.
- Le forfait Premium est revérifié régulièrement : plus de refus d'une source alors que l'écran affiche Premium.

## Nouveautés de la 1.10.31

- **Trakt complet** : favoris, « à regarder », vus et reprises de lecture se suivent entre Trakt et MUVIXA, comme sur Android.
- **Choisir ce qui se synchronise** : un bouton dans le réglage Trakt (aussi réglable depuis Mon compte).
- Un titre retiré exprès reste retiré sur tous tes appareils ; « Les remettre » le fait revenir partout.

## Nouveautés de la 1.10.30

- **Mes vidéos** : plus de plantage en ouvrant un dossier juste après une vidéo.
- **Envoyer un rapport** : le numéro est copié tout seul, il n'y a plus qu'à le coller (bouton Copier en plus).

## Nouveautés de la 1.10.29

- **Regarder sur la TV** : la chaîne envoyée s'ouvre directement dans le Direct et démarre.

## Nouveautés de la 1.10.28

- **Regarder sur la TV** : la chaîne envoyée est retrouvée même si ce PC cache cette version-là (doublons, filtre de langue).

## Nouveautés de la 1.10.27

- **Regarder sur la TV** : une chaîne, un film ou un replay envoyé depuis ton espace client ou ton téléphone s'ouvre maintenant sur le PC. Avant, le PC ne faisait rien.
- **Synchroniser Trakt** depuis la fiche du PC dans ton espace client lance bien la synchro sur le PC.

## Nouveautés de la 1.10.26

- **Fiabilité des sources** : la note tient compte de tous tes appareils reliés (téléphone, box…), comme sur Android et dans l'espace client. Elle s'affiche donc tout de suite sur un PC tout neuf, et le PC partage aussi ses propres mesures.
- Quand tu fermes un épisode, tu reviens sur la **fiche de la série** (épisode suivant à portée de clic), même si tu l'avais lancé depuis les favoris.
- **Mes vidéos** : quand tu coupes une vidéo, tu reviens dans le dossier où tu étais.

## Nouveautés de la 1.10.25

- **Regarder ensemble** : regarde le même film ou le même épisode en même temps qu'un ami, chacun avec son propre abonnement. Compatible avec l'appli Android : même code à 6 caractères.
  - Pour lancer une séance : pendant la lecture, bouton « Regarder ensemble » (icône groupe), puis donne le code ou copie le lien.
  - Pour rejoindre : **Compte › Regarder ensemble**, saisis le code. Le film est cherché dans tes sources et démarre au même moment.
  - Lecture, pause et retours en arrière sont suivis par tout le monde.

## Nouveautés de la 1.10.24

- **Revoir** à l'accueil : les émissions récentes de tes chaînes favorites (ou de la TNT) en replay, comme sur Android. Masquable dans les Réglages.
- **Guide décalé chaîne par chaîne** : clic droit sur une émission du guide, +30 / −30 min, ou remise à l'heure. Réglable aussi depuis ton espace client.
- **Films du réseau** (NAS, dossier partagé) : ceux qui ont des accents dans le nom s'ouvrent maintenant.
- La mise à jour est aussi proposée quand tu reviens sur la fenêtre, plus besoin de relancer MUVIXA.

## Nouveautés de la 1.10.23

- **Filtres** et **Sources** reviennent en tête du Direct, des Films et des Séries, comme sur le téléphone.
- **Fiabilité des sources** sur 30 jours, visible dans les réglages des sources.
- Catégories et chaînes masquées : listes **repliables**, avec recherche, au lieu d'une liste interminable.
- Synchronisation plus sobre : plus d'envoi quand rien n'a changé.

## Nouveautés de la 1.10.22

- **Mosaïque jusqu'à 9 chaînes** : 4, 6 ou 9 cases, comme sur Android.
- **Plus de réglages synchronisés** avec ton espace client et tes autres appareils : épisode suivant automatique, rangées de l'accueil (Reprendre, Regardées récemment), volume égalisé ou nuit, langue de l'interface, sélections MUVIXA masquées. Ils sont aussi dans les Réglages du PC.

## Nouveautés de la 1.10.21

- **Espace client instantané** : un réglage, une couleur, des chaînes de mosaïque ou un enregistrement envoyés au PC depuis muvixa.app/compte s'appliquent en quelques secondes, sans attendre la synchronisation suivante (le PC est prévenu comme une TV).

## Nouveautés de la 1.10.20

- Espace client : la couleur de l'appli, le contraste renforcé et les chaînes de la mosaïque se règlent aussi pour le PC. Nouveau réglage « Contraste renforcé » (Réglages › Apparence). La mosaïque rouvre avec les chaînes choisies.

## Nouveautés de la 1.10.19

- Espace client : démarrage avec Windows, « Ce soir » et l'agent utilisateur se règlent aussi à distance ; la fiche du PC n'affiche plus que les réglages qu'il applique vraiment. Chaque envoi reçu est détaillé dans le journal.

## Nouveautés de la 1.10.18

- **Ton espace client pilote aussi le PC** (muvixa.app/compte) : enregistrements et rappels programmés depuis le guide, annulation et suppression, séries suivies, source modifiée (nom, guide TV, format, mot de passe vérifié avant d'être gardé). La liste des enregistrements, rappels et séries du PC s'y affiche, comme pour le téléphone. Les sources masquées sur le PC et la taille du texte se règlent aussi à distance.
- **Ma chaîne** (Favoris) : tes films et séries de Ma liste et « À regarder plus tard » enchaînés comme une chaîne, programme renouvelé chaque semaine, prochain épisode pour les séries.

## Nouveautés de la 1.10.17

- La fenêtre n'attend plus la lecture du catalogue : elle s'ouvre de nouveau aussi vite qu'en 1.10.15, et le catalogue complet arrive juste après.

## Nouveautés de la 1.10.16

- **Catalogue affiché plus vite** : chaînes, films et séries de la dernière ouverture sont relus 3 à 5 fois plus vite (nouveau format de fichier).
- **Plus de long rangement après une mise à jour** : ton catalogue rangé est gardé d'une version à l'autre (avant, il fallait environ 8 s pour tout ranger de nouveau après chaque mise à jour).
- **Ordre des chaînes à ta main** : clic droit sur une chaîne › Monter, Descendre, Mettre en haut, Mettre en bas, ou Ordre d'origine de la catégorie. Le zapping suit cet ordre, et il est synchronisé avec ton téléphone dans les deux sens.
- **Synchro plus réactive** : ce que tu changes sur ton téléphone arrive dès que tu reviens sur la fenêtre de MUVIXA, sans attendre l'échange suivant (10 min au plus avant).

## Nouveautés des 1.10.11 à 1.10.15

- **Démarrage beaucoup plus rapide** : la fenêtre s'ouvre en moins d'une seconde sur un PC récent (environ 3 s quand le PC sort de veille), sans attendre tes listes. Les chaînes, films et séries de la dernière ouverture s'affichent aussitôt ; rien n'est rangé de nouveau si rien n'a changé. L'installeur prépare MUVIXA pour ton PC (démarrage de Java accéléré).
- **Mises à jour visibles** : le numéro de version, en bas du menu, signale une nouvelle version prête (clic : installer et redémarrer) ou la télécharge (pourcentage) ; sinon, un clic cherche tout de suite.
- **Synchronisation complète avec ton téléphone** : les sources ajoutées d'un côté arrivent de l'autre (celles masquées sur le téléphone arrivent masquées), tes réglages se reprennent d'un clic (langues, filtres, qualité, sous-titres…), ainsi que « À regarder plus tard », les chaînes et catégories masquées, épinglées ou renommées. Une source supprimée sur un autre appareil est seulement masquée ici : rien n'est effacé.
- **Remplacer un abonnement** (Sources) : tes favoris, reprises et derniers regardés passent sur le nouveau fournisseur, avec un aperçu avant de valider ; annulable pendant 30 jours.
- **Trakt** : les épisodes et films vus sont bien repris et cochés « Vu » ; bouton « Vérifier le compte » pour voir quel compte est relié et ce qu'il contient.
- **Photo de profil** : celle de ton téléphone s'affiche, et tu peux en choisir une sur le PC.
- **Personnalisation** (Réglages › Apparence) : 13 couleurs, 6 fonds (dont Noir pur), halos du fond réglables, taille des affiches, menu réduit aux icônes.
- Rapports envoyés depuis le PC enfin reçus (ils étaient refusés).

## Nouveautés de la 1.10.10

- Tu as Premium sur ton téléphone ou ta box mais le PC te dit le contraire ? Le message explique maintenant quoi faire : entrer ta clé (MUVX-…) dans Compte › Forfait, ou relier le PC avec ton code de synchronisation.

## Nouveautés de la 1.10.9

- Profils gérés directement depuis le PC : en créer, les modifier (nom, avatar, code, langues) ou les supprimer, depuis Compte. Ils suivent sur tes autres appareils.
- Profil enfant : heures autorisées et temps par jour, la lecture s'arrête quand c'est fini.

## Nouveautés de la 1.10.8

- Les sources qui arrivent par la synchronisation s'affichent toutes dans Sources. Si l'une d'elles ne se charge pas tout de suite, elle est marquée avec la raison et un bouton pour réessayer ; une liste M3U enregistrée en fichier sur ton téléphone est signalée (à ajouter depuis le PC).

## Nouveautés de la 1.10.7

- Barres de défilement bien visibles, à attraper à la souris, sur tous les écrans longs : Réglages, Compte, Sources, Films, Séries, guide, direct, enregistrements. La molette continue de marcher, mais tu n'en dépends plus (pavé tactile, petit écran).

## Nouveautés de la 1.10.6

- Quand ton fournisseur refuse une chaîne, MUVIXA affiche la vraie raison (accès refusé, serveur en panne, trop de connexions) au lieu de « Lecture impossible ».
- Plus d'essais en boucle sur un refus du fournisseur : ça prolongeait le blocage chez certains.
- La mosaïque ne lance plus 4 chaînes d'un coup sur le même abonnement : seulement ce que ton abonnement permet, l'une après l'autre.

## Nouveautés de la 1.10.5

- Nouvel installeur aux couleurs de MUVIXA.
- Sources : bouton **Tester** (état du compte, expiration, connexions) et **Modifier les accès** sans supprimer la source (favoris et réglages gardés).
- Enregistrements plus fiables : états clairs (programmé, en cours, terminé, partiel, échec), nouvel essai après un échec, flux HLS, reprise après fermeture, place disque vérifiée.
- Guide TV : toutes les chaînes, choix du jour, filtre Replay.
- Direct : format choisi d'après la qualité réelle de ta source, secours automatique sur une autre version de la chaîne en cas de panne ou d'image figée, avertissement avant de dépasser les connexions de ton abonnement.
- Les mises à jour n'interrompent plus jamais une lecture ou un enregistrement.

Construite depuis le commit `9fddcd9` de la branche PC, vérifiée automatiquement sur Windows (installation, mise à jour, démarrage, 169 tests réussis).
