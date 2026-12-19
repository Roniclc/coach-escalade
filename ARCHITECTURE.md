# Architecture — Bloach (Coach escalade)

## Portée
État initial documenté à partir du frontend présent sur main lors de la création de cette documentation. Le serveur Google Apps Script est externe ; une synthèse de la source fournie figure ci-dessous, sans audit du déploiement réel. Le code courant prévaut sur cette synthèse.

## Carte du dépôt
| Fichier | Responsabilité |
| --- | --- |
| index.html | Interface principale HTML/CSS/JavaScript, état, rendu, appels API, synchronisation, fonctionnalités sportives |
| login.html | Connexion Google, échange avec le serveur par POST |
| sw.js | Service worker, cache des ressources, fonctionnement hors réseau |
| manifest.webmanifest | Installation PWA, nom Bloach, icônes et affichage autonome |
| README.md | Présentation générale |
| lang/ | Ressources de traduction ; vérifier les langues effectivement activées dans index.html |
| splash/, tools/ | Ressources et outils annexes ; examiner au besoin |

## Frontend et fonctionnalités
Le frontend est essentiellement regroupé dans index.html, sans supposer de framework ni de pipeline de compilation. Pour intervenir, rechercher d'abord les fonctions et symboles de la fonctionnalité.
- Accueil, planning et semaine : viewAccueil, renderPlan, refreshPlans, loadPlan, viewWeek.
- Discussion et coach : viewChat, sendQuestion, renderCoach, coachLine.
- Saisie quotidienne : viewMatin, viewAvant, viewSeance, dayState, restoreDay, wizard.
- Blocs et spray wall : viewBlocs, viewSpray, swOpen, swSave, swDel, photoUrl.
- Profil, entretien et records : viewProfil, viewEntretien, loadProfil, sendProfil, sendRecord.
- Chronomètre et entraînement : timerBlock, tmCmd, chrSeq, viewEntrain.
- Traduction : t, trNode, i18nStart, setLang ; LANGS ne contient actuellement que le français. Ne pas supposer que toutes les traductions présentes sont actives.

## Parcours Séance
- Préparation, Grimpe, Compléments, Bilan, que la séance soit planifiée ou libre. Préparation regroupe type, lieu et programme du coach si présent, avec volets indépendants de ceux de Grimpe. Grimpe reste inchangé : programme, échauffement, corps de séance, suivi et minuteur de repos. Bilan conserve durée manuelle, effort, gêne, retour du coach et captures. Le chrono de durée totale est supprimé ; les anciens horaires restent accessibles et facultatifs dans Bilan. Deux horaires saisis permettent un calcul de durée (arrondi à 5 minutes), la durée manuelle reste prioritaire ; aucune heure de départ n'est déduite automatiquement. La validation redirige vers l’étape contenant les champs manquants.
- Les deux sélecteurs d’entraînements partagent la bibliothèque locale mais ont des choix indépendants. Les enregistrements utilisent toujours `seance.chr` et le descriptif existant : le préfixe `Échauffement — ` distingue les blocs notés dans Grimpe des compléments, sans changer les champs API ni les colonnes Sheets. Les anciens enregistrements restent dans Compléments. Le statut global d’échauffement est calculé si le coach a prévu des exercices, sinon il reste un choix explicite.

## Suivi interactif du plan du coach
- La structuration est intégralement locale, à partir de `Planning.cont` déjà reçu et conservé hors ligne. Aucun appel IA supplémentaire, nouvelle instruction obligatoire du coach, changement d’action API ni colonne Sheets. Préparation conserve le texte original. Les compléments chronométrés restent structurés ; les conditions et restrictions d'origine restent accessibles. Le moteur ne décide pas à la place du coach ou de l'utilisateur.
- Grimpe affiche le programme repliable (chaque étape se replie indépendamment, reste ouverte par défaut et conserve son état lors des rerendus de la journée ; un saut vers une étape la rouvre), deux sections Échauffement et Corps de séance utilisant la liste chronologique unique `seance.blocs` et le même formulaire, avec libellés Ajouter un bloc / une voie / une ascension selon le type de séance ou le profil, puis le suivi repliable et le minuteur. Le bouton d'ajout renseigne `warmup: true/false` dans l'état existant, sans nouveau champ visible ni nouvelle colonne. Les blocs anciens sans phase restent affichés dans Corps de séance et comparés globalement. Les anciens champs d'échauffement ne sont plus affichés ; les valeurs historiques sont conservées et envoyées comme avant. Sans programme d'échauffement, le statut manuel reste facultatif dans Bilan. Le chrono personnel d'échauffement reste accessible dans Compléments, replié par défaut ; la bibliothèque et les champs du formulaire ne changent pas. En séance de voie, Salle est le support proposé par défaut plutôt que Moonboard. La terminologie n'implémente pas encore les cotations, longueurs et comparaisons spécifiques de la voie ; les objectifs reconnus restent ceux du bloc.
- La comparaison est recalculée à partir de l'ensemble des blocs : les blocs avec phase explicite ne correspondent qu'aux objectifs de cette phase, et sont prioritaires sur les anciens blocs sans phase, qui restent éligibles aux deux. Aucun rattachement à une étape à saisir, nouvelle case à cocher ni blocage de l'enregistrement. Le lecteur extrait les quantités explicites et compare les niveaux/cotations, styles disponibles, support et plafonds d'essais par bloc lorsqu'ils sont identifiables. L'échauffement compte les blocs enchaînés ; une activité de grimpe dure peut compter un problème essayé sans réussite. « Facile » et les consignes techniques, historiques ou de sécurité restent en texte. Les styles non disponibles dans le formulaire et les alternatives non interprétables ne sont pas déclarés automatiquement conformes. Un appariement global privilégie les critères précis et évite de compter plusieurs fois le même bloc nommé ou référencé. Les blocs libres restent permis ; leur présence n'est pas une pénalité. Fait signifie correspondance des critères mesurables, non preuve de l'ordre ou du respect de toutes les consignes.
- `seance.planExec` conserve le texte source, un instantané des sous-exercices, les variantes et les valeurs réellement saisies. Les anciens enregistrements conservent leur découpage et leur trace ; les programmes révisés restent dans le compte rendu. Les écarts aux quantités des compléments donnent Modifié après validation. Les facultatifs ne bloquent pas Fait.
- Le chrono d’entraînement réutilise le moteur existant, confirme chaque série (répétitions au clic), enregistre la durée et les paramètres par série et respecte l’alternance reconnue. Adapter ferme le chrono pour modifier l’exercice en cours ; les séries confirmées restent notées, et relancer reprend les séries restantes. Les repos interrompus ne sont pas supposés terminés. Les consignes de sécurité et les variantes libres ne sont jamais transformées en décisions sportives automatiques.
- Le résumé prévu/réalisé est transmis dans le texte Logbook et l’état de séance existants. La comparaison de grimpe mentionne les critères mesurables et les correspondances sans affirmer une attribution réelle à une étape ; les détails des blocs restent dans le Logbook et Chutes, avec la phase indiquée dans le texte Logbook lorsque connue. Les anciens compteurs déclarés sont distingués de la comparaison actuelle. Aucun changement de contrat serveur.
- Tests de régression synthétiques : `node tests/plan-parser.test.cjs` (sans dépendance, pas de données personnelles). Rendu téléphone, mode avion réel et lecture effective par le coach restent à valider.

## Blocs d’entraînement réutilisables
- Les blocs nommés, leurs étapes et leurs tours restent dans `coach:chronos` (localStorage) et sont sélectionnables dans Séance → Grimpe (Échauffement) et Séance → Compléments. Chaque effort a un nom libre et une catégorie, avec catégorie personnalisée pour Autre.
- Chaque étape, y compris les repos, peut être automatique (durée positive, clic anticipé possible) ou manuelle (durée facultative, aucun avancement à expiration). Le repos entre les tours peut également être manuel ; en automatique, 0 désactive ce repos. Le rattrapage après veille ne saute jamais une étape manuelle. Les anciennes étapes de durée restent automatiques, les anciennes répétitions restent manuelles sans décompte ; aucune suppression du stockage local.
- Les catégories et modes apparaissent dans le descriptif existant du bloc noté ; aucun nouveau champ API ni nouvelle colonne Sheets. Les blocs restent locaux à l’appareil, comme auparavant.

## Contrat frontend / serveur
api(body) envoie une requête POST JSON à srv(), URL issue de la configuration locale ou d'une valeur par défaut. Le frontend ajoute les informations d'authentification et la langue. La configuration peut utiliser une session ou un secret. Ne pas documenter leurs valeurs.
Actions littérales relevées : jour, plans, wallget, profil, retours, loginpoll. Cette liste n'est pas exhaustive : certains payloads sont construits dynamiquement.
Types de tâches relevés dans la file : question, wallput, spray, spraymaj, setprofil, addtest, blocmaj, matin, capture, seance. Un type de tâche n'est pas nécessairement une action API homonyme. Vérifier enqueue, flush, applyResult et le serveur avant tout changement.
Les réponses du coach peuvent arriver après l'envoi initial ; coachLine prévoit un suivi différé. Respecter les comportements asynchrones existants.

## Backend Google Apps Script
Synthèse établie le 19 décembre 2026 à partir du code serveur et du manifeste fournis par le propriétaire. Le code source serveur reste hors du dépôt public ; demander sa version actuelle pour les interventions qui en dépendent. Le déploiement effectif et les données réelles n'ont pas été vérifiés.

- Web app GAS, runtime V8, fuseau Europe/Paris. Services Google Sheets et Drive ; service avancé Drive v3 pour les captures et l'OCR. Les autorisations nécessaires doivent être vérifiées lors de toute évolution du manifeste.
- doPost distribue les actions JSON ; réponses avec ok et, en cas d'échec, error. La connexion Google et les sessions sont gérées côté serveur ; les utilisateurs disposent de leur propre classeur et dossier de captures.
- Lecture : plans (from, to : dates ISO ; renvoie plans, matin, msgs, chat, blocs, spray, walls), jour (day ; restauration des saisies), retours, profil.
- Écriture : save (items), seance (items, appli, captures et état facultatif), capture, question, setprofil, addtest. Les écritures dans Sheets utilisent notamment save, firstEmpty, isoOf et LockService. Les numéros de lignes retournés sont utilisés par le frontend ; préserver leur signification.
- Spray wall : wallput et wallget ; stockage Drive des photos et onglet Spray wall pour les blocs. Les coordonnées des prises sont normalisées sur la photo.
- Authentification : config, login, loginpoll ; préserver la compatibilité avec login.html. Ne jamais enregistrer de valeurs d'authentification dans le dépôt.
- Onglets métier principaux : Planning, Appli, Logbook, Chutes, Exercices, Blocs en cours, Profil, Assessment, Discussion, Messages du coach, Journal du coach, Spray wall, Tests, Projets. Vérifier les colonnes exactes dans la source avant de modifier des écritures.
- Coach : deux parcours distincts, automatisation externe pour le compte propriétaire et API Claude pour les comptes invités. Les invités utilisent une file de traitements différés (coachQueue, coachRun), avec daily pour le quotidien et planStep pour le programme, les bilans et la révision du planning. Les sorties IA structurées sont réinjectées dans Sheets ; préserver leurs schémas et les règles sportives existantes. Des quotas de discussion et un mécanisme de déduplication limitent les appels. Ne pas modifier les modèles, quotas ou prompts sans demande.
- Déclencheurs définis par installer : bilan hebdomadaire le dimanche vers 18 h 30 et révisions du planning vers 6 h et 14 h (heure de Paris) pour les invités. Leur installation effective n'est pas vérifiée. Le traitement différé utilise également un déclencheur ponctuel.
- Aucune modification du serveur ni aucun redéploiement n'est effectué par une PR de documentation. Pour les changements GAS, fournir un fichier ou un patch à appliquer dans l'éditeur et préciser les éventuelles étapes de déploiement, autorisations et tests.
- La source complète, les identifiants, les données personnelles et les valeurs des secrets doivent rester hors du dépôt public.

## Stockage et fonctionnement hors ligne
- localStorage : configuration, état journalier, préférences, brouillons et caches applicatifs (préfixe coach: pour de nombreuses clés).
- IndexedDB coach, version 1 : object store jobs, clé id auto-incrémentée. enqueue et flush gèrent les envois différés ; applyResult réconcilie les résultats.
- IndexedDB coach-walls, version 1 : object store photos, utilisé pour les photos de murs.
- sw.js : précache du shell, stratégie réseau d'abord pour les GET de même origine avec repli cache ; mise en cache de Google Fonts. Les POST ne sont pas gérés par ce service worker.
- Le cache du service worker n'est pas la file d'attente métier. Ne pas confondre les deux ni vider le stockage utilisateur lors d'une mise à jour.

## Déploiement et vérification
Le code du service worker mentionne GitHub Pages ; vérifier la configuration effective avant de changer le déploiement. Le backend GAS est déployé séparément ; aucune modification serveur n'est implicite dans une PR frontend.
Checklist selon le périmètre : syntaxe, rendu mobile, ouverture PWA, connexion, saisie hors ligne, reprise réseau, absence de doublons/perte de données, mise à jour du cache, compatibilité API.
Les tests automatisés disponibles et la procédure effective de déploiement GAS restent à inventorier.
