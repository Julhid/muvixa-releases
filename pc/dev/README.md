# MUVIXA pour Windows — préversion 1.10.7

La version PC de MUVIXA, **en préversion** : elle reprend peu à peu toutes les fonctions de l'appli Android, avec une ergonomie pensée pour la souris et le clavier. Elle peut encore avoir des défauts : tes retours sur le forum sont les bienvenus.

> [!IMPORTANT]
> MUVIXA est **uniquement un lecteur**. Il ne fournit, n'héberge et ne vend **aucune chaîne ni aucun contenu** : tu l'utilises avec tes propres abonnements (lien M3U, accès Xtream Codes ou portail).

## Télécharger

| Fichier | Taille | SHA-256 |
|---|---|---|
| **[MUVIXA-PC-dev-installation.zip](https://github.com/Julhid/muvixa-releases/releases/download/pc-dev/MUVIXA-PC-dev-installation.zip)** (conseillé : passe partout) | 114 Mo | `eee7f8068548d1ff8dd663802913dc1d3b0eadeb5ee8d97f3dd1f9e34546de82` |
| [MUVIXA-PC-1.10.7-installation.exe](https://github.com/Julhid/muvixa-releases/releases/download/pc-dev/MUVIXA-PC-1.10.7-installation.exe) (l'installeur seul) | 115 Mo | `58b395e7febbc249af114df967eada21c044c57fe5c8e4f92e81fb6b23c03b74` |

Windows 10 ou 11, 64 bits. Le lecteur vidéo (moteur VLC) est inclus : rien d'autre à installer.

## Installer

1. Ouvre le `.zip` et lance `MUVIXA-PC-1.10.7-installation.exe`.
2. Windows peut afficher « Windows a protégé votre ordinateur » (l'installeur n'est pas encore signé) : clique sur **Informations complémentaires**, puis **Exécuter quand même**.
3. Suis l'assistant. Pas besoin de droits d'administrateur si tu choisis l'installation pour toi seul.

Déjà installée ? Installe simplement par-dessus : tes sources, favoris, enregistrements et réglages sont gardés. Ensuite, MUVIXA se met à jour toute seule, quand rien n'est en lecture ni en enregistrement.

**Licence** : la même clé que sur Android (ou ton accès membre du forum) se saisit dans Réglages › Compte.

## Ce que fait déjà la version PC

- Direct avec guide TV complet (7 jours, replay quand ta source le permet), pause du direct, versions d'une chaîne (HD, Full HD, 4K) au choix.
- Films et séries, reprise là où tu t'es arrêté, Trakt.
- Enregistrements programmés (« Toutes les diffusions » d'une émission), sur le PC, un disque externe ou un NAS.
- Mosaïque, Hub Sport et pronostics, vidéos du PC et du NAS, profils, synchronisation avec tes autres écrans.
- Raccourcis clavier : Espace (pause), F (plein écran), ← → (±10 s), ↑ ↓ (chaînes), chiffres (numéro de chaîne).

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

Construite depuis le commit `c33aaa5` de la branche PC, vérifiée automatiquement sur Windows (installation, mise à jour, démarrage, 100 tests réussis).
