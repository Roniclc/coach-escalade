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
- Prévu (si un plan existe), Séance, Grimpe, Compléments, Bilan. Grimpe regroupe l’échauffement et les blocs, dans deux cartes repliables avec le style `capd` existant ; le minuteur de repos reste accessible. Les champs d’échauffement existants et son statut (planifié ou non) sont conservés dans Grimpe. Les exercices prévus apparaissent dans Grimpe et Compléments ; le bilan, la gêne, le retour du coach et les captures restent accessibles dans Bilan. La validation redirige vers l’étape qui contient les champs manquants.
- Les deux sélecteurs d’entraînements partagent la bibliothèque locale mais ont des choix indépendants. Les enregistrements utilisent toujours `seance.chr` et le descriptif existant : le préfixe `Échauffement — ` distingue les blocs notés dans Grimpe des compléments, sans changer les champs API ni les colonnes Sheets. Les anciens enregistrements restent dans Compléments. Le statut global d’échauffement est calculé si le coach a prévu des exercices, sinon il reste un choix explicite.

## Suivi interactif du plan du coach
- La structuration est intégralement locale, à partir de `Planning.cont` déjà reçu et conservé hors ligne. Aucun appel IA supplémentaire, nouvelle instruction obligatoire du coach, changement d’action API ni colonne Sheets. Prévu conserve le texte original. Les étapes sont réparties dans Grimpe/Échauffement ou Compléments d’après leur titre ; un sommaire cliquable respecte l’ordre numéroté dans les deux onglets. Le texte complet et les conditions/restrictions extraites restent accessibles. Le moteur ne décide pas à la place du coach ou de l'utilisateur.
- Le lecteur reconnaît les puces et certaines formulations libres : activités d’échauffement, objectifs de blocs et de passages, plafonds explicites d’essais, repos, séries/répétitions/durées, charges explicites, alternance de deux exercices et variantes « seulement si… sinon… » correspondant à ce schéma. Les durées de blocs de grimpe ne deviennent jamais des chronos d’effort. La variante de progression doit être sélectionnée explicitement ; une alternative ambiguë reste manuelle, avec note. Les textes ou doses non reconnus restent à valider manuellement. La convention textuelle explicite `- Tractions | séries=2 | répétitions=4 | repos=30s | charge=0kg | facultatif=non` reste facultative.
- `seance.planExec` conserve le texte source, un instantané des sous-exercices, les variantes et les valeurs réellement saisies. Les anciens enregistrements conservent leur découpage ; les programmes révisés restent dans le compte rendu. Les écarts aux quantités ou plafonds explicites donnent Modifié après validation. Les facultatifs ne bloquent pas Fait. Les compteurs de grimpe sont manuels ; toucher Fait confirme les quantités prévues non renseignées. Le minuteur de repos est indépendant du statut des essais. Aucune réussite n’est déduite d’un chrono de grimpe.
- Le chrono d’entraînement réutilise le moteur existant, confirme chaque série (répétitions au clic), enregistre la durée et les paramètres par série et respecte l’alternance reconnue. Adapter ferme le chrono pour modifier l’exercice en cours ; les séries confirmées restent notées, et relancer reprend les séries restantes. Les repos interrompus ne sont pas supposés terminés. Les consignes de sécurité et les variantes libres ne sont jamais transformées en décisions sportives automatiques.
- Le résumé prévu/réalisé est transmis dans le texte Logbook et l’état de séance existants. La lecture effective par le coach et le rendu sur téléphone restent à valider. Le serveur fourni par le propriétaire enregistre déjà l’état complet, mais sa fonction `tabText` tronque par défaut les cellules de Logbook à 500 caractères pour le contexte des invités ; corriger cette limite ciblée côté serveur est distinct de la structuration locale et ne nécessite pas de nouvel appel IA.
- Tests de régression synthétiques : `node tests/plan-parser.test.cjs` (sans dépendance, pas de données personnelles).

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
