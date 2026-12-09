# Project KALKI - Autonomous Battlefield Intelligence System

## System Architecture
Project KALKI is a distributed microservice system for multi-sensor data fusion and threat assessment.

### Services:
- **Ingestion Service**: Simulates Radar, UAV, and Satellite sensors.
- **Fusion Service**: Performs state estimation using Extended Kalman Filter (EKF) and data association.
- **ML Inference Service**: PyTorch CNN for target classification.
- **Tactical Service**: Threat scoring and response recommendation engine.
- **API Gateway**: FastAPI app with WebSockets for real-time visualization.

## Quickstart

### Native Development Mode (Recommended)
If Docker resources are contested, run the full stack natively:
1. **Install Dependencies**: `npm run install:python`
2. **Run All Services**: `npm run dev:native`

### Docker Mode
```bash
docker-compose build
docker-compose up
```

### Access:
- **Command Dashboard**: `http://localhost:3000`
- **API Docs**: `http://localhost:8000/docs`
- **WebSocket Feed**: `ws://localhost:8000/ws/threats`

## Configuration
Services use shared config in `shared/config.py`. Key environment variables:
- `REDIS_HOST`: Redis server address (default: localhost)
- `POSTGRES_SERVER`: PostgreSQL address (default: localhost)
- `NEXT_PUBLIC_MAPBOX_TOKEN`: Required for 3D COP visualization.

## Unified Commands
Manage the monorepo from the root:
- `npm run services:up`: Launch essential infra (Redis/DB).
- `npm run dev:all`: Launch full stack (Infra + Services + UI).
- `npm run serve:static`: High-speed static asset server for logs and map data.

## Methodology
- **Tracking**: EKF constant velocity model with `[x, y, z, vx, vy, vz]` state space.
- **Messaging**: Redis Pub/Sub for low-latency inter-service communication.
- **Persistence**: PostGIS-enabled PostgreSQL for spatial-temporal events.
