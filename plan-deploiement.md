# ING-06 — Mon plan de déploiement

**Point de départ :** mon prototype Docker Compose comprend une API FastAPI et une base PostgreSQL. Cela permet de valider le fonctionnement local. Pour une plateforme utilisée par plus de 500 ambulances, je proposerais les étapes suivantes.

**Environnements.** Je garderais Docker Compose pour le développement. Je prévoirais ensuite une préproduction pour tester les nouvelles versions, puis une production séparée. Un pipeline CI/CD pourrait exécuter les tests, construire l'image Docker et la publier dans un registre avant le déploiement. Les mots de passe et autres secrets seraient gérés séparément du code.

**Mise à l'échelle.** En production, je déploierais l'API sur Kubernetes avec un Deployment, plusieurs Pods et un Service. Un Ingress HTTPS permettrait l'accès à l'API. Je configurerais les ressources CPU/mémoire et un HPA pour augmenter le nombre de Pods selon la charge. Si le cluster manque de capacité, l'autoscaling des nœuds pourrait ajouter des machines. Pour PostgreSQL, je privilégierais une base managée avec stockage persistant plutôt qu'une base simplement répliquée comme l'API. Le bon dimensionnement dépendra des mesures de charge : 500 ambulances ne signifient pas forcément 500 connexions simultanées.

**Supervision.** Je suivrais la disponibilité de l'API, les temps de réponse, les erreurs HTTP et l'utilisation CPU/mémoire. Prometheus collecterait les métriques et Grafana afficherait des tableaux de bord et des alertes. Les logs seraient centralisés sans informations sensibles.

**Sauvegardes.** Je prévoirais des sauvegardes automatiques chiffrées de PostgreSQL, stockées hors du cluster. Je vérifierais aussi qu'une restauration fonctionne réellement. La fréquence des sauvegardes et les objectifs de reprise seraient définis selon les besoins métier.

**Limite de ce travail :** le fichier Compose démontre uniquement le fonctionnement local. Kubernetes, le HPA, les alertes et les sauvegardes font partie du plan proposé ; ils ne sont pas implémentés dans ce prototype.
