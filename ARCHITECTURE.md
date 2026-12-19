# Architecture — Bloach (Coach escalade)

## Portée
État initial documenté à partir du frontend présent sur main lors de la création de cette documentation. Le serveur Google Apps Script est externe ; ses implémentations, son stockage, ses autorisations et son déploiement ne sont pas audités ici. Le code courant prévaut sur cette synthèse.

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

## Contrat frontend / serveur
api(body) envoie une requête POST JSON à srv(), URL issue de la configuration locale ou d'une valeur par défaut. Le frontend ajoute les informations d'authentification et la langue. La configuration peut utiliser une session ou un secret. Ne pas documenter leurs valeurs.
Actions littérales relevées : jour, plans, wallget, profil, retours, loginpoll. Cette liste n'est pas exhaustive : certains payloads sont construits dynamiquement.
Types de tâches relevés dans la file : question, wallput, spray, spraymaj, setprofil, addtest, blocmaj, matin, capture, seance. Un type de tâche n'est pas nécessairement une action API homonyme. Vérifier enqueue, flush, applyResult et le serveur avant tout changement.
Les réponses du coach peuvent arriver après l'envoi initial ; coachLine prévoit un suivi différé. Respecter les comportements asynchrones existants.

## Stockage et fonctionnement hors ligne
- localStorage : configuration, état journalier, préférences, brouillons et caches applicatifs (préfixe coach: pour de nombreuses clés).
- IndexedDB coach, version 1 : object store jobs, clé id auto-incrémentée. enqueue et flush gèrent les envois différés ; applyResult réconcilie les résultats.
- IndexedDB coach-walls, version 1 : object store photos, utilisé pour les photos de murs.
- sw.js : précache du shell, stratégie réseau d'abord pour les GET de même origine avec repli cache ; mise en cache de Google Fonts. Les POST ne sont pas gérés par ce service worker.
- Le cache du service worker n'est pas la file d'attente métier. Ne pas confondre les deux ni vider le stockage utilisateur lors d'une mise à jour.

## Déploiement et vérification
Le code du service worker mentionne GitHub Pages ; vérifier la configuration effective avant de changer le déploiement. Le backend GAS est déployé séparément ; aucune modification serveur n'est implicite dans une PR frontend.
Checklist selon le périmètre : syntaxe, rendu mobile, ouverture PWA, connexion, saisie hors ligne, reprise réseau, absence de doublons/perte de données, mise à jour du cache, compatibilité API.
Les tests automatisés disponibles et la procédure de déploiement GAS restent à inventorier.
