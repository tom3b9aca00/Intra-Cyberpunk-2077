# Intra Cyberpunk 2077

Userscript **Tampermonkey** qui transforme l'intra de 42 (`intra.42.tech`) en interface façon **Cyberpunk 2077**.

Il propose six clans de Night City, chacun avec sa direction artistique. Il ajoute aussi des messages de personnages du jeu, une Street Cred, un terminal de netrunner, et d'autres choses encore.

> Projet de fan, pour un usage personnel. *Cyberpunk 2077*, ses personnages, logos et images appartiennent à CD PROJEKT RED. Ce script n'est affilié ni à CD PROJEKT RED ni à 42.

---

## Installation

1. Installe l'extension **[Tampermonkey](https://www.tampermonkey.net/)** dans ton navigateur (Chrome, Firefox, Edge…).
2. Dans Tampermonkey, va dans **Tableau de bord → Utilitaires → Importer depuis un fichier**, puis choisis `Intra_Cyberpunk_2077_V5_8_2_user.js`.
   Tu peux aussi ouvrir **Créer un nouveau script** et coller tout le contenu du fichier.
3. Ouvre ou recharge l'intra.

Le fichier est **autonome** : toutes les images sont intégrées dedans. Seule la TV du Home a besoin d'Internet, pour lire des vidéos YouTube.

### Sur un autre ordinateur (à l'école par exemple)

- Installe Tampermonkey, puis importe le même fichier `.js`.
- Tes données (clan choisi, historique des messages, Street Cred…) restent dans le Tampermonkey de chaque ordinateur.
  - Pour les transférer, va dans **Utilitaires → Exporter** sur le premier ordinateur, en incluant les données du script, puis **Importer** sur le second.
- Sur les postes partagés qui effacent la session, active la **synchronisation du navigateur** (extensions comprises).
- Le lettrage gothique des Valentinos utilise la police *Old English Text MT* (Windows / Office). Sans elle, les titres s'affichent dans une police classique à empattements, toujours en doré.

---

## Les clans

Le clan se choisit dans le **panneau CLAN** du menu de gauche, sous **Campus**. On peut aussi taper `clan <nom>` dans le terminal.

Chaque clan change la DA de **toutes les pages** : Home, profil, examens, calendrier (Week, Month et Year), absences, programme, modules et compétences. Chaque clan joue aussi une **intro animée**, une fois par session ou au moment où on le choisit.

| Clan | Quartier | Univers visuel | Intro |
|---|---|---|---|
| **Night City** (par défaut) | Indépendant | Jaune-vert et cyan, néons, TV, station orbitale, lettrage LED « NIGHT CITY » | Samurai, le groupe de Johnny Silverhand : masque oni, « WAKE THE F*** UP, SAMURAI » |
| **Maelstrom** | Northside, Watson | Rouge, chrome, glitch, soldat animé à droite | Logo et strobe |
| **Tyger Claws** | Japantown | Néon rose, rouge laqué, kanji, enseigne verticale | Enseigne néon |
| **Mox** | Lizzie's Bar, Kabuki | Rose et turquoise du logo, béton, gaffer gris, pochoirs, ♥, enseigne LIZZIE'S | « Bienvenue au Lizzie's » |
| **Voodoo Boys** | Pacifica | Bleu et cyan, pluie de code, vèvè, Maman Brigitte en hologramme, lettrage « PACIFICA », **brèches du Blackwall** aléatoires | « Byenveni nan Pacifica » qui se décode |
| **Valentinos** | Heywood | Or et bordeaux, lettrage chicano, pétales de rose, bougies, Jackie, enseigne d'El Coyote Cojo, lettrage « HEYWOOD » | « Bienvenido a Heywood » |

Les mascottes (soldat Maelstrom, Brigitte, Jackie, enseignes) deviennent **transparentes au survol de la souris**, pour laisser lire ce qu'il y a derrière.

Le panneau CLAN :
- se **replie** et se déplie d'un clic sur son en-tête ;
- passe en **mode icônes** quand le menu de gauche est réduit ;
- affiche aussi ta **Street Cred** et un accès à l'**historique des messages** (✉).

---

## Les messages

Des conversations façon téléphone du jeu apparaissent toutes les **6 à 14 minutes**.

### Contacts par clan

| Clan | Contacts | Fixer (contrats) |
|---|---|---|
| Night City | Goro Takemura, Viktor Vektor, Misty Olszewski | Rogue |
| Maelstrom | Dum Dum, Royce | Dum Dum |
| Tyger Claws | Wakako Okada | Wakako Okada |
| Mox | Judy Alvarez, Rita Wheeler | Rita Wheeler |
| Voodoo Boys | Placide, Brigitte | Placide |
| Valentinos | Jackie Welles, Mama Welles | Padre |

### Types de messages

- **Conversations libres.** Certaines proposent des **réponses au choix**, comme dans le jeu.
- **Contexte :**
  - réactions sur les pages Examens et Absences ;
  - messages de nuit (23h–5h) et du matin (6h–10h).
- **Rappels d'agenda :** 30 minutes avant un événement de ton calendrier.
- **Félicitations :** quand un projet passe à « Réussi ».
- **Contrats de fixer :** un de tes projets en cours, présenté avec une récompense en €$ et un niveau de risque.
  - Accepter un contrat rapporte de la Street Cred.
- **Résumé de la semaine :** le lundi.
  - Il liste tes rendez-vous, tes projets en cours et ta Street Cred.
- **Interruptions rares :**
  - **Johnny Silverhand** pirate l'écran (environ 4 % des messages) ;
  - alertes **NCPD** et **NetWatch** qui défilent en haut de l'écran.

L'**historique** garde tes 40 dernières conversations.

> Les rappels d'agenda et la progression se basent sur ce que le script a **vu**. Ouvre ton calendrier et tes modules de temps en temps pour qu'il les mémorise.

---

## Street Cred

Un niveau de **1 à 50**, comme dans le jeu, calculé ainsi :

| Source | XP |
|---|---|
| Projet réussi | 100 |
| Contrat accepté | 25 |
| Événement du calendrier passé | 15 |
| Jour de présence sur l'intra | 5 |

Les rangs vont d'**Inconnu·e** à **Légende de Night City**.

Le niveau s'affiche dans le panneau CLAN et au-dessus de ta carte de profil. Une annonce apparaît à chaque montée de niveau.

---

## Terminal de netrunner : `Ctrl + K`

| Commande | Action |
|---|---|
| `accueil` `profil` `exam` `cal` `abs` `prog` `skills` | Aller à la page |
| `clan <nom>` | Changer de clan : `nc`, `maelstrom`, `tyger`, `mox`, `voodoo`, `valentinos` |
| `msg` | Historique des messages |
| `cred` | Détail de la Street Cred |
| `semaine` | Résumé de la semaine |
| `aide` / `clear` | Liste des commandes / effacer |

Raccourcis dans le terminal :
- **Tab** complète la commande ;
- **↑ ↓** reprennent les commandes précédentes ;
- **Échap** ferme le terminal.

---

## Autres éléments

- **Fond animé** (grille, pluie de code) et **bordures animées**.
- **Night City TV** sur le Home.
- **Salutation et devise** du Home adaptées au clan.
- **Station orbitale** (« Crystal Palace ») à la place de la sphère du Home.
- **Affiche** sur la page Programme et **bâtiment** sur les pages de module.
- **Cyberware** à la place des badges de compétence, avec un écran **Ripperdoc** dédié.

---

## Raccourcis clavier

| Raccourci | Action |
|---|---|
| `Ctrl + K` | Terminal |
| `Ctrl + Alt + Maj + T` | Message d'un contact du clan |
| `Ctrl + Alt + Maj + K` | Contrat de fixer |
| `Ctrl + Alt + Maj + J` | Johnny Silverhand |
| `Ctrl + Alt + Maj + N` | Alerte NCPD / NetWatch |
| `Ctrl + Alt + Maj + H` | Historique des messages |

---

## Données enregistrées

Tout est stocké localement par Tampermonkey (`GM_setValue`). Rien n'est envoyé ailleurs.

| Clé | Contenu |
|---|---|
| `ryb-clan` | Clan choisi |
| `ryb-clan-open` | Panneau CLAN ouvert ou fermé |
| `ryb-login` | Ton login (pour l'intro de profil) |
| `ryb-msg-history` | Historique des messages |
| `ryb-agenda`, `ryb-agenda-done` | Événements vus dans le calendrier, rappels déjà envoyés |
| `ryb-progress` | État des projets vus dans les modules |
| `ryb-cred` | Jours de présence, événements, contrats, niveau |
| `ryb-week-summary` | Semaine du dernier résumé |
| `ryb-tk-last`, `ryb-tk-queue` | Rythme et ordre des messages |

---

## Organisation du code

Le script est un seul fichier, découpé en sections numérotées.

| Section | Contenu |
|---|---|
| 1 – 3 | Configuration, thème de base, outils |
| 14b – 14c | Fond animé, bordures animées |
| 14d | Night City TV, salutation « Wake up samurai » |
| 14e – 14h | Station orbitale, lettrage LED, affiche Programme, bâtiment des modules |
| 14i – 14j | Cyberware et écran Ripperdoc |
| 14k | Fenêtre de messages (Takemura et moteur commun) |
| 14l, 14m, 14o | Clans Maelstrom, Tyger Claws, Mox |
| 14l-S | Intro Samurai (Night City) |
| 14l-0 | Panneau CLAN, choix du clan |
| 14p, 14v | Calendrier par clan (Week, puis Month et Year) |
| 14q, 14r | Textes et styles par page et par clan |
| 14t, 14u | Clans Voodoo Boys, Valentinos |
| 14w | Contacts, contexte, agenda, progression, Johnny, alertes, contrats, historique |
| 14x | Street Cred, résumé de la semaine, terminal |
| fin | `onRoute()` : appelée à chaque changement de page, elle applique tout |

### Principes à respecter

- **Ne jamais insérer ni retirer d'éléments à l'intérieur du DOM géré par React.** L'intra plante sinon. On se limite :
  - au CSS ;
  - aux attributs (`data-ryb-*`) ;
  - au texte (`nodeValue`) ;
  - à des éléments ajoutés directement dans `<body>`.
- **N'écrire dans la page que si la valeur change.** Le script observe les modifications de la page : une écriture inutile relance `onRoute()` et peut créer une boucle infinie.
- **Utiliser `translate:` et `rotate:`** plutôt que `transform:` sur les éléments de l'intra, pour ne pas casser leur positionnement.
- **Garder les textes d'origine réversibles** : `RYB_TEXTS` mémorise le texte d'origine, ce qui permet de changer de clan sans recharger.

### Ajouter un clan

1. Ajouter son identifiant dans `CLANS` et sa fiche dans `CLAN_INFO` (nom, quartier, couleur).
2. Ajouter son icône dans `clanIcon()`.
3. Créer sa section (palette, décor, intro, `ensure<Clan>()`), puis l'appeler dans `onRoute()`.
4. Ajouter ses textes dans `RYB_TEXTS`, `CLAN_GREETINGS` et `CLAN_MOTTOS`, et les titres du Home dans 14r.
5. Pour le calendrier : ajouter ses jours dans `CAL_DAY_TAGS` et ses couleurs dans `CAL_VIEWS`.
6. Pour les messages : ajouter ses contacts dans `CLAN_CONTACTS`, son fixer dans `CLAN_FIXER` et son ton dans `CLAN_CONTEXT`.

---

## Dépannage

| Problème | Solution |
|---|---|
| La page ne charge plus | Ouvre la console (F12), relève l'erreur en rouge et désactive le script dans Tampermonkey. C'est le plus souvent une boucle d'écriture (voir les principes ci-dessus). |
| Le panneau CLAN n'est pas sous Campus | Le script cherche l'entrée « Campus » par son texte. S'il ne la trouve pas, le panneau se met en bas à gauche. |
| Pas de rappels d'agenda | Ouvre ton calendrier (vue Week ou Month) pour que les événements soient mémorisés. |
| `Ctrl + K` ouvre la recherche du navigateur | Clique d'abord dans la page de l'intra, pour qu'elle ait le focus. |
| Trop d'animations | Active « réduire les animations » dans ton système : le script le respecte (`prefers-reduced-motion`). |
