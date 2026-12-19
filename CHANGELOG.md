# Journal des modifications

Ce journal démarre avec la documentation commune aux assistants IA. Il ne reconstitue pas les anciens commits ; consulter l'historique Git pour les changements antérieurs.

## Non publié
- Parcours de séance en quatre étapes : Préparation (type, lieu, programme si présent), Grimpe, Compléments, Bilan. Suppression du chrono de durée totale, saisie de la durée dans Bilan et horaires facultatifs conservés ; minuteurs de repos et d'entraînement inchangés. Cache PWA v62.
- Programme du coach dans Grimpe : chaque étape est repliable indépendamment, sans modifier les consignes ni la comparaison. Cache PWA v61.
### Grimpe simplifiée
- Liste unique des blocs saisis affichée dans deux sections Échauffement et Corps de séance, mêmes champs de saisie dans chacune et libellés adaptés au type de séance (bloc, voie ou ascension pour les profils mixtes), programme et comparaison repliables. La phase est utilisée automatiquement pour la comparaison ; anciens blocs sans phase conservés. Suppression des anciennes cases et compteurs de grimpe affichés ; les valeurs historiques restent conservées.
- Comparaison locale globale des quantités, styles, cotations, supports et limites explicites d’essais, sans double comptage ni blocage des blocs libres. Chronos personnels préservés, accès échauffement déplacé dans Compléments. Cache v60, aucun appel IA supplémentaire.
### Séances interactives du coach
- Suivi par exercice, paramètres modifiables, statut calculé, chrono et compte rendu détaillé dans le Logbook existant. Prévu reste une vue du texte d’origine. Lecture locale renforcée des programmes libres : échauffement, compteurs de grimpe, alternance, choix de variante, consignes originales et reprise des séries confirmées. Aucun appel IA ni format imposé au coach.
- Espacement du bouton chrono, emoji supprimé, section de validation de l’échauffement dédiée ; cache v59.
### Séance
- Grimpe regroupe Échauffement et Blocs dans deux cartes repliables ; Autre devient Compléments. Bilan inclut la gêne, le retour du coach et les captures. Les données existantes sont conservées.
- Blocs d’entraînement lançables dans Échauffement ou Compléments, avec enregistrement distinct dans le descriptif existant ; validation adaptée, format API inchangé et cache PWA v57.
### Entraînements
- Noms d’exercices libres, catégories avec Autre personnalisable, passage automatique ou manuel par étape et pour les repos inter-tours ; durée facultative en manuel.
- Conservation des blocs locaux réutilisables dans Séance → Autre et des comportements historiques ; format API inchangé, cache PWA v56.
### Documentation
- 2026-12-19 : synthèse du backend GAS et du manifeste fournis, des contrats API et du fonctionnement du coach ; aucun code serveur publié.
- Ajout des instructions de développement AGENTS.md et du point d'entrée Claude CLAUDE.md.
- Ajout d'une carte de l'architecture frontend, des limites connues et d'une feuille de route.
- Aucun changement fonctionnel de l'application dans cette initialisation.

Pour les prochaines évolutions, indiquer le changement, les impacts éventuels sur les données/API et les vérifications significatives. Distinguer une proposition en PR d'une version effectivement publiée.
