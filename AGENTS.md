# Instructions pour les assistants de développement — Bloach / Coach escalade

## Contexte et ordre de lecture
Le dépôt est la source de vérité du frontend. Lire ce fichier au début de chaque tâche, puis ARCHITECTURE.md pour les zones concernées. Consulter ROADMAP.md pour les propositions et CHANGELOG.md pour les évolutions documentées. Ne pas relire tout le dépôt ni toute une conversation si une recherche ciblée suffit. Vérifier les fichiers actuels et la branche avant de modifier.

## Règles de travail
- Répondre en français sauf demande contraire. Préserver les fonctionnalités existantes et limiter le diff au besoin exprimé.
- Ne pas refondre, ajouter de dépendances ou changer les contrats API sans justification et accord si le changement dépasse la demande.
- Travailler sur une branche dédiée à partir de main ; préparer une PR. Ne pas fusionner dans main sans validation explicite.
- Respecter les données locales existantes, les files d'attente hors ligne, l'authentification, les dates et les formats échangés avec Google Apps Script. Prévoir une migration compatible si nécessaire.
- Avant de modifier une action ou un payload API, vérifier le code serveur correspondant. Si indisponible, signaler le blocage et ne pas inventer le contrat.
- Ne jamais publier de clés, secrets, jetons, données personnelles ou exports réels ; utiliser des exemples fictifs. Le dépôt est public.
- Vérifier les impacts sur index.html, login.html, sw.js, le manifeste et les traductions selon la tâche. Examiner la stratégie de cache lors d'un changement d'assets ; ne jamais supprimer les données utilisateur pour forcer une mise à jour.
- Exécuter les vérifications disponibles : syntaxe JavaScript, diff, tests pertinents ; vérifier en particulier les régressions mobile, hors ligne, synchronisation et connexion lorsque concernés. Ne pas prétendre avoir exécuté des tests non réalisés.
- Rapporter les fichiers modifiés, le résultat, les tests réellement faits et les limites. Mettre à jour la documentation seulement si des faits ou décisions changent.
- Pour économiser le contexte : rechercher les symboles concernés, lire les sections utiles, produire un résumé bref ; ne pas recopier le code complet dans les chats.
- Les demandes explicites du propriétaire priment sur les préférences de workflow, sous réserve de sécurité et d'intégrité des données.

## Fin de tâche
Mettre à jour CHANGELOG.md pour les changements significatifs et ARCHITECTURE.md si le fonctionnement évolue. Reporter dans ROADMAP.md uniquement les décisions ou propositions clairement identifiées ; ne pas transformer une suggestion en engagement.
