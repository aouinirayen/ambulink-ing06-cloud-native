# AmbuLink — test PFE ING-06

Petit prototype pour montrer comment lancer une API et une base de données avec Docker Compose.

J'ai choisi **FastAPI** pour avoir une API facile à tester et **PostgreSQL** pour conserver les données. Pour rester dans le temps prévu pour le test, je me limite à une liste d'ambulances fictives et à leur disponibilité.

## Ce que fait le prototype

- `GET /health` : vérifie que l'API arrive à communiquer avec la base.
- `GET /ambulances` : affiche les ambulances enregistrées.
- `POST /ambulances` : ajoute une ambulance fictive (identifiant et statut).

Les statuts acceptés sont `available`, `on_mission` et `maintenance`.

## Pour le lancer

Il faut Docker avec Docker Compose.

1. Copier `.env.example` vers `.env`.
2. Modifier `POSTGRES_PASSWORD` dans `.env` (pour cette démo, utiliser un mot de passe sans caractères spéciaux réservés aux URL).
3. Dans un terminal, lancer :

```bash
docker compose up --build -d
docker compose ps
```

L'interface de test de l'API est disponible sur **http://localhost:8000/docs**.

## Exemple de vérification

```bash
curl http://localhost:8000/health

curl -X POST http://localhost:8000/ambulances \
  -H 'Content-Type: application/json' \
  -d '{"label":"AMB-TEST-001","status":"available"}'

curl http://localhost:8000/ambulances
```

L'identifiant `AMB-TEST-001` est fictif.

Pour arrêter : `docker compose down`.

## Quelques choix techniques

L'API se connecte à PostgreSQL avec le nom de service Docker `db`. La base n'est pas exposée directement sur mon ordinateur. J'ai ajouté un volume pour garder les données quand les conteneurs sont recréés, et un healthcheck pour attendre que PostgreSQL soit prêt.

## Ce que je ferais ensuite

C'est une démonstration locale, pas une application prête pour un service d'urgence. Avant une mise en production, il faudrait ajouter l'authentification, des tests automatisés, des migrations de base de données, HTTPS, une vraie gestion des secrets et des sauvegardes vérifiées. Le passage à 500 ambulances demanderait aussi de mesurer le trafic réel et les délais de réponse attendus.

Le document `plan-deploiement.md` présente la suite envisagée.

**À compléter avant de rendre le test :** exécuter les commandes ci-dessus sur une machine avec Docker, relever les résultats et corriger les problèmes éventuels. Aucune exécution Docker n'est revendiquée dans cette version.
