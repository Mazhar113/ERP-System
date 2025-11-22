# Futurist ERP — Demo (Minimal)

This is a minimal runnable demo scaffold for the Futurist ERP project.

## Prerequisites
- Docker & Docker Compose installed
- (Optional) Node.js & npm if you want to run frontend locally rather than via Docker

## Quick start
From repo root:
```bash
docker-compose build
docker-compose up
```

- Frontend: http://localhost:3000
- Auth API docs (if running): http://localhost:8001/docs
- Inventory API docs (if running): http://localhost:8002/docs
- AI service (stub): http://localhost:8003/docs

This demo is for development only. Rotate secrets and secure services before production.


## Added features (CI, Infra, AI wiring, Security)
- GitHub Actions CI workflow: .github/workflows/ci.yml
- Terraform scaffold for AWS: infra/terraform/aws/
- Helm chart scaffold: infra/helm/futurist-erp/
- AI integration scaffold (OpenAI support): services/ai-service/openai_client.py
- Alembic migration scaffold for inventory-service: services/inventory-service/alembic/

### How to enable OpenAI LLM in AI service
Set OPENAI_API_KEY in the environment (locally or in your container). The ai-service will call OpenAI to generate a response when the key is present.

### Security notes
- Rotate secrets before production
- Use AWS Secrets Manager / HashiCorp Vault for secrets in prod
- Use HTTPS/TLS in front of services (Ingress + cert-manager)


## Docker Hub CI & Deployment
The repository now includes a GitHub Actions workflow `.github/workflows/docker-publish.yml` that builds and pushes Docker images to Docker Hub.
### Setup steps:
1. Create a Docker Hub access token: https://hub.docker.com/settings/security
2. Add the following GitHub repository secrets:
   - `DOCKERHUB_USERNAME` = your Docker Hub username
   - `DOCKERHUB_TOKEN` = the access token
3. (Optional) Update `infra/helm/futurist-erp/values.yaml` and replace `<DOCKERHUB_USERNAME>` with your username, or keep it templated and edit during deploy.
4. Trigger the workflow by pushing to `main` or via Actions -> Workflows -> Build and Publish Docker images -> Run workflow.

**Note:** Do NOT commit your Docker Hub token or any secrets to the repository.
