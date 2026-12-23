# Intra Cyberpunk 2077

Userscript **Tampermonkey** qui transforme l'intra de 42 (`intra.42.tech`) en interface façon **Cyberpunk 2077**. Le thème s'applique aussi à `code.42.tech`.

Il propose six clans de Night City, chacun avec sa direction artistique. Il ajoute aussi des messages de personnages du jeu, une Street Cred, un terminal de netrunner, et d'autres choses encore.

> Projet de fan, pour un usage personnel. *Cyberpunk 2077*, ses personnages, logos et images appartiennent à CD PROJEKT RED. Ce script n'est affilié ni à CD PROJEKT RED ni à 42.

---

## Installation

1. Installe l'extension **[Tampermonkey](https://www.tampermonkey.net/)** dans ton navigateur (Chrome, Firefox, Edge…).
2. Dans Tampermonkey, va dans **Tableau de bord → Utilitaires → Importer depuis un fichier**, puis choisis `Intra_Cyberpunk_2077_V5_12_0_user.js`.
   Tu peux aussi ouvrir **Créer un nouveau script** et coller tout le contenu du fichier.
3. Si une ancienne version du script est installée, désactive-la ou supprime-la : chaque version porte son propre nom, et deux versions actives en même temps se gênent.
4. Ouvre ou recharge l'intra.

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
| **Tyger Claws** | Japantown | Néon rose, rouge laqué, kanji, enseigne verticale, pétales de sakura qui tombent, et de temps en temps une brise qui emporte une nuée de pétales d'un côté à l'autre, y compris ceux qui tombent, avant qu'ils ne retombent depuis le haut | Enseigne néon |
| **Mox** | Lizzie's Bar, Kabuki | Rose et turquoise du logo, béton, gaffer gris, pochoirs, ♥, enseigne LIZZIE'S, et de temps en temps un visuel au hasard : gribouillis néon dans les marges, tag à la bombe qui coule, lettrage néon qui s'allume tube par tube, panne de néon, lumières de boîte | « Bienvenue au Lizzie's » |
| **Voodoo Boys** | Pacifica | Bleu et cyan, pluie de code, vèvè, Maman Brigitte en hologramme, lettrage « PACIFICA », **brèches du Blackwall** aléatoires | « Byenveni nan Pacifica » qui se décode |
| **Valentinos** | Heywood | Or et bordeaux, lettrage chicano, pétales de rose, bougies, Jackie, enseigne d'El Coyote Cojo, lettrage « HEYWOOD » | « Bienvenido a Heywood » |

Les mascottes (soldat Maelstrom, Brigitte, Jackie, enseignes) deviennent **transparentes au survol de la souris**, pour laisser lire ce qu'il y a derrière.

Le panneau CLAN :
- se **replie** et se déplie d'un clic sur son en-tête ;
- passe en **mode icônes** quand le menu de gauche est réduit ;
- affiche aussi ta **Street Cred**, un accès à l'**historique des messages** (✉), au **lexique** (❖) et aux **réglages** (⚙).

---

## Les messages

Des conversations façon téléphone du jeu apparaissent toutes les **6 à 14 minutes**. La fréquence se règle dans ⚙ Réglages : aucun, rares (15–30 min), normaux ou fréquents (3–6 min).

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
- **Correcteurs :** les logins lus dans ton agenda (« Tu vas corriger X », « X va te corriger ») apparaissent dans les rappels, et parfois dans les messages de ton contact.
- **Projet validé :** quand un projet ou un module est validé, un écran aux couleurs du clan s'affiche : un sceau qui se dessine, une gerbe d'étincelles et un titre qui se décode (« CONTRAT RÉUSSI », « RAID TERMINÉ », « CONTRAT HONORÉ », « MISSION ACCOMPLIE », « ACCÈS AUTORISÉ », « ¡TRABAJO HECHO! »). Ton contact te félicite ensuite.
  - Il se déclenche sur la page du module quand le projet passe à « Réussi », ou sur le Home quand un nouveau projet apparaît dans « Honneurs ». Il ne joue qu'une fois par projet, et pas pour les projets déjà validés à l'installation.
- **FLATLINED :** quand un projet passe en échec, un écran d'électrocardiogramme qui s'arrête s'affiche, puis ton contact te remonte le moral.
- **Contrats de fixer :** un de tes projets en cours, présenté avec une récompense en €$ et un niveau de risque.
  - Accepter un contrat rapporte de la Street Cred.
- **Résumé de la semaine :** le lundi.
  - Il liste tes rendez-vous, tes projets en cours et ta Street Cred.
- **Interruptions rares :**
  - **Johnny Silverhand** pirate l'écran (environ 4 % des messages, davantage en mode Relic) ;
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

### Mode Relic

À partir du **niveau 20** de Street Cred, le relic de Johnny se manifeste : l'interface glitche par moments, de plus en plus souvent à mesure que tu montes. Dès le niveau 35, Johnny apparaît dans le glitch. Les messages de Johnny deviennent aussi plus fréquents (jusqu'à 16 %).

---

## Ambiance jour / nuit

La lumière suit l'heure réelle : aube (6h–9h), jour (9h–17h), crépuscule (17h–20h) et nuit (20h–6h). La nuit, les néons s'intensifient ; le jour, ils se calment.

---

## Compte à rebours (Home)

Un bandeau façon JT de Night City s'affiche en bas de la TV du Home :
- la **prochaine mission** en gros, avec un compte à rebours à la seconde (`T-2J 04:12:33`) ;
- son type : **TU CORRIGES**, **ON TE CORRIGE**, **EXAMEN** ou **ÉVÉNEMENT** ;
- les deux suivantes sur un téléscripteur en dessous.

Le compteur passe à l'orange à moins de 24 h, puis au rouge clignotant à moins d'une heure. Le titre change selon le clan (« Prochain raid » chez Maelstrom, « Próximo trabajo » chez les Valentinos…). Un clic ouvre le calendrier.

> Les événements viennent de ce que le script a vu dans ton calendrier : ouvre-le de temps en temps pour qu'il reste à jour.

---

## Lexique de Night City

Un lexique de plus de 100 mots d'argot et de lore, avec pour chacun son origine, son sens et une note de lore. Il a un onglet par clan et une recherche.

| Onglet | Exemples |
|---|---|
| **Night City** (toute la ville) | choom, preem, nova, gonk, eddies, delta, flatline, chrome, netrunner, ripperdoc, fixer, ICE, Blackwall, NetWatch, MaxTac, Trauma Team, DataKrash… |
| **Maelstrom** | Totentanz, All Foods, Northside, Royce, Brick, optiques |
| **Tyger Claws** | Japantown, Jig-Jig Street, irezumi, oyabun, kobun, gaijin, kanpai, Wakako |
| **Mox** | Lizzie's, Kabuki, doll, joytoy, Judy, Rita |
| **Voodoo Boys** | loa, vèvè, Maman Brigitte, Byenveni, Pa fè konfyans, mèsi, zanmi, Bondye, houngan, Rache Bartmoss |
| **Valentinos** | la familia, Heywood, El Coyote Cojo, ofrenda, hermano, vato, órale, ánimo, jefe, bendecido |

Il s'ouvre depuis **❖ LEXIQUE** dans le panneau CLAN, avec `lexique` dans le terminal ou avec `Ctrl + Alt + Maj + L`. `lexique choom` affiche directement une définition dans le terminal.

---

## Tags des clans rivaux

De temps en temps (toutes les 12 à 30 minutes), un clan rival **tague ta page** : logo, slogan à la bombe et coulures de peinture.

Les tags **provoquent et se moquent** du clan visé, avec deux variantes par paire de clans. Ils visent les gangs (leur chrome, leur bling, leurs sabres, leur paranoïa), jamais les identités, la religion ou les origines. Avec le clan Night City, chaque clan pose un tag générique.

Quelques exemples :

| Tagueur → ta page | Tag |
|---|---|
| Maelstrom → Tyger Claws | MOTOS DE KARAOKÉ · Vos sabres coupent du tofu |
| Maelstrom → Voodoo Boys | ERREUR 404 : LOA · Essayez de redémarrer |
| Tyger Claws → Valentinos | 虎 TROP D'OR, ZÉRO GOÛT · Heywood, la friperie dorée |
| Tyger Claws → Maelstrom | 虎 RECYCLAGE GRATUIT · Déposez votre ferraille ici |
| Mox → Maelstrom | GROS GRILLE-PAIN · Même ton cœur est en option ♥ |
| Mox → Tyger Claws | GRRR ? MIAOU. · Les tigres, on les dompte ♥ |
| Voodoo Boys → Maelstrom | TON CHROME = PORTE · Merci pour l'accès root |
| Voodoo Boys → Valentinos | VOS VOITURES NOUS OBÉISSENT · Prenez le bus |
| Valentinos → Maelstrom | ¿Y TU CARA, ESE? ✝ · Même ta mère ne te reconnaît plus |
| Valentinos → Voodoo Boys | FANTASMAS DEL WIFI ✝ · Sortez de votre piscine |

Un **clic** le recouvre d'un coup de rouleau gris. Sinon, il disparaît tout seul au bout de 15 minutes. Ton propre clan ne te tague jamais, et les tags ne rapportent pas de Street Cred.

Désactivable dans ⚙ Réglages. Pour en voir un tout de suite : `tag` (ou `tag maelstrom`, `tag voodoo`…) dans le terminal.

---

## Réglages

Le panneau s'ouvre depuis **⚙ RÉGLAGES** dans le panneau CLAN, avec la commande `reglages` du terminal ou avec `Ctrl + Alt + Maj + S`.

- **Messages :** fréquence (aucun, rares, normaux, fréquents), rappels d'agenda, noms des correcteurs, résumé de la semaine, contrats, alertes NCPD / NetWatch, Johnny.
- **Effets :** animations complètes ou réduites, jour / nuit, mode Relic, écran FLATLINED, animation de projet validé, brèches du Blackwall, curseur du clan.
- **Home :** compte à rebours sur la TV.
- Les **tags des clans rivaux** sont dans la section Effets.
- Boutons pour revenir aux réglages par défaut et pour effacer l'historique des messages.

---

## Terminal de netrunner : `Ctrl + K`

| Commande | Action |
|---|---|
| `accueil` `profil` `exam` `cal` `abs` `prog` `skills` | Aller à la page |
| `clan <nom>` | Changer de clan : `nc`, `maelstrom`, `tyger`, `mox`, `voodoo`, `valentinos` |
| `msg` | Historique des messages |
| `cred` | Détail de la Street Cred |
| `semaine` | Résumé de la semaine |
| `reglages` | Panneau de réglages |
| `lexique [mot]` | Lexique complet, ou la définition d'un mot |
| `tag [clan]` | Un clan rival tague ta page |
| `aide` / `clear` | Liste des commandes / effacer |

Raccourcis dans le terminal :
- **Tab** complète la commande ;
- **↑ ↓** reprennent les commandes précédentes ;
- **Échap** ferme le terminal.

---

## Autres éléments

- **Fond animé** (grille, pluie de code) et **bordures animées**.
- **Curseur cyberpunk** aux couleurs du clan : logo « Cyber » en curseur normal, main « PUNK » sur les liens (Night City : flèche SAMURAI et masque oni ; Tyger Claws : katana, au tranchant allumé sur les liens ; Mox : crâne néon et visage de Judy), et réticules pour le reste (sablier, barre de texte, crayon dans les zones de saisie, flèches de redimensionnement…). Sources dans `images/cursors/`. La croix « indisponible » reste rouge. Chez les Tyger Claws, la lame s'allume de la garde à la pointe quand on passe sur un lien, sa pointe tremble tant qu'on y reste, et chaque clic donne un coup de sabre ; en maintenant le clic, une grande entaille suit la souris. Chez les Mox, Judy « glitche » sur les liens, chaque clic allume un cœur néon et, en maintenant le clic, une batte cloutée s'arme puis fissure l'écran au relâchement (en bougeant, la fissure suit la souris). Ces effets sont désactivés avec « Animations : Réduites ».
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
| `Ctrl + Alt + Maj + S` | Réglages |
| `Ctrl + Alt + Maj + F` | Tester l'écran FLATLINED |
| `Ctrl + Alt + Maj + V` | Tester l'animation de projet validé et le message de félicitations |
| `Ctrl + Alt + Maj + B` | Lancer une brise de pétales (Tyger Claws) |
| `Ctrl + Alt + Maj + M` | Visuels Mox : un appui par visuel, dans l'ordre (gribouillis, tag, néon, panne, lumières) |
| `Ctrl + Alt + Maj + R` | Tester le glitch du mode Relic |
| `Ctrl + Alt + Maj + L` | Lexique |
| `Ctrl + Alt + Maj + G` | Tag d'un clan rival |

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
| `ryb-logins` | Logins des correcteurs vus dans l'agenda |
| `ryb-settings` | Réglages |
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
| 14y | Correcteurs, FLATLINED, jour / nuit, mode Relic, réglages |
| 14z | Compte à rebours sur la TV du Home |
| 14aa | Lexique de l'argot (`LEXICON`) |
| 14ab | Tags des clans rivaux |
| fin | `onRoute()` : appelée à chaque changement de page, elle applique tout |

### Principes à respecter

- **Ne jamais insérer ni retirer d'éléments à l'intérieur du DOM géré par React.** L'intra plante sinon. On se limite :
  - au CSS ;
  - aux attributs (`data-ryb-*`) ;
  - au texte (`nodeValue`) ;
  - à des éléments ajoutés directement dans `<body>`.
- **N'écrire dans la page que si la valeur change.** Le script observe les modifications de la page : une écriture inutile relance `onRoute()` et peut créer une boucle infinie.
- **`onRoute()` est regroupée** : quelle que soit la rafale de modifications, elle ne s'exécute qu'une fois par image affichée (`requestAnimationFrame`). Elle doit rester rapide.
- **Respecter les réglages** : tout nouvel effet ou message vérifie l'objet `rybSet` (ex. `rybSet.effects === 'reduced'`) et, si besoin, ajoute son option dans `SET_DEFAULT` et `SET_FIELDS`.
- **Utiliser `translate:` et `rotate:`** plutôt que `transform:` sur les éléments de l'intra, pour ne pas casser leur positionnement.
- **Garder les textes d'origine réversibles** : `RYB_TEXTS` mémorise le texte d'origine, ce qui permet de changer de clan sans recharger.

### Ajouter un clan

1. Ajouter son identifiant dans `CLANS` et sa fiche dans `CLAN_INFO` (nom, quartier, couleur).
2. Ajouter son icône dans `clanIcon()`.
3. Créer sa section (palette, décor, intro, `ensure<Clan>()`), puis l'appeler dans `onRoute()`.
4. Ajouter ses textes dans `RYB_TEXTS`, `CLAN_GREETINGS` et `CLAN_MOTTOS`, et les titres du Home dans 14r.
5. Pour le calendrier : ajouter ses jours dans `CAL_DAY_TAGS` et ses couleurs dans `CAL_VIEWS`.
6. Pour le lexique : ajouter ses mots dans `LEXICON` avec `c: '<clan>'`, et ses tags dans `TAG_STYLES` (des variantes par clan visé, et des génériques `nightcity`), et ajouter une ligne pour lui chez chaque autre clan.
7. Pour les messages : ajouter ses contacts dans `CLAN_CONTACTS`, son fixer dans `CLAN_FIXER`, son ton dans `CLAN_CONTEXT`, ses répliques sur les correcteurs dans `CLAN_EVAL` et son réconfort après un échec dans `CLAN_FAIL`.

---

## Dépannage

| Problème | Solution |
|---|---|
| Les messages ne viennent plus | Vérifie la fréquence dans ⚙ Réglages (« Aucun » les coupe). |
| La page ne charge plus | Ouvre la console (F12), relève l'erreur en rouge et désactive le script dans Tampermonkey. C'est le plus souvent une boucle d'écriture (voir les principes ci-dessus). |
| Le panneau CLAN n'est pas sous Campus | Le script cherche l'entrée « Campus » par son texte. S'il ne la trouve pas, le panneau se met en bas à gauche. |
| Compte à rebours vide (« Aucune mission en vue ») | Ouvre ton calendrier pour que les événements soient mémorisés. |
| Pas de rappels d'agenda | Ouvre ton calendrier (vue Week ou Month) pour que les événements soient mémorisés. |
| `Ctrl + K` ouvre la recherche du navigateur | Clique d'abord dans la page de l'intra, pour qu'elle ait le focus. |
| Trop d'animations | Dans ⚙ Réglages, passe les animations en « Réduites ». Le script respecte aussi l'option « réduire les animations » de ton système. |
