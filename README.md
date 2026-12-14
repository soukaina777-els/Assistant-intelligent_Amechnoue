# Assistant de premiers secours (prototype non validé)

## Démarrage
1. Télécharger les modèles (une fois) :

       docker compose -f docker-compose.yml -f docker-compose.pull.yml up -d ollama
       docker compose exec ollama ollama pull qwen2.5:7b
       docker compose exec ollama ollama pull bge-m3

2. Lancer : `docker compose up -d --build`
3. Vérifier : `curl -k https://localhost/health`
