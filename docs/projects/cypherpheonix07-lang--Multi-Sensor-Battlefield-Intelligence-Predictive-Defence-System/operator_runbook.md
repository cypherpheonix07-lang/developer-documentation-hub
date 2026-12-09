# Project KALKI: Operator Runbook

## 1. Deployment Quickstart

Ensure Docker and PowerShell are available.

```powershell
# Initialize Infrastructure
docker-compose up -d db redis

# Wait for DB to be ready, then run migrations (if any)
# docker-compose run --rm migration_service alembic upgrade head

# Start Core Services
docker-compose up -d ingestion_service fusion_service ml_inference_service tactical_service gateway_service

# Start Frontend
cd frontend
pnpm install
pnpm dev
```

## 2. Service Monitoring

- **Redis Health**: `docker exec -it kalki-redis redis-cli ping`
- **PostgreSQL**: `docker exec -it kalki-db psql -U postgres -d kalki`
- **Logs**: `docker-compose logs -f fusion_service`

## 3. Performance Tuning

- **Update Frequency**: The Fusion Service loop is currently set to 0.1s (10Hz). For higher density, adjust `fusion_service/main.py`.
- **Inference Latency**: Enable `GPU_ENABLED=true` in `.env` if NVIDIA hardware is available.

## 4. Troubleshooting

- **No tracks on map**: Check if `ingestion_service` is publishing to Redis (`detections.*` channel).
- **High EKF residual**: Run `validation/monte_carlo_validation.py` to check for EKF divergence under current noise profiles.
- **Frontend disconnection**: Ensure `NEXT_PUBLIC_WS_URL` points to the correct gateway address.
