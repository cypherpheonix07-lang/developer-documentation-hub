# Pre-Run Validation Checklist: Project KALKI Phase 8

Execute this checklist before running the 10-stage simulation (`run_full_simulation.py`).

## INFRASTRUCTURE
- [ ] **Kafka Cluster**: Node group is healthy; `kalki.tracks.v1` topic exists with 32+ partitions.
- [ ] **Redis**: Master/Slave group active; eviction policy set to `volatile-lru`.
- [ ] **Neo4j**: Knowledge Graph reachable; tactical indices created.
- [ ] **PostgreSQL**: DB migrations applied; PostGIS extension verified.

## SECURITY & FEDERATION
- [ ] **OIDC**: Keycloak realm configured; client secret available in `.env`.
- [ ] **OPA**: Sidecar responsive; `cross_domain.rego` policy loaded and active.
- [ ] **Certs**: All mTLS certificates for service-to-service communication are within validity.

## MODELS & AI
- [ ] **Model Registry**: `governance/model_registry.json` present and contains valid production hashes.
- [ ] **XAI Service**: Explainability service can load SHAP kernels without latency timeout.
- [ ] **GNN Weight**: Signed artifacts verified for the Edge Inference layer.

## SIMULATION CONFIG
- [ ] **Seed**: Simulation seed defined for reproducibility.
- [ ] **Load Multiplier**: X1 load set for baseline; X100 reserved for stress mode.
- [ ] **Chaos Engine**: Chaos injection flags verified; non-destructive logic confirmed.

## OBSERVABILITY
- [ ] **Prometheus**: All KALKI exporters are being scraped.
- [ ] **Logging**: Logstash/Fluentd forwarding to central archive.
- [ ] **OpenTelemetry**: Trace propagation active for the DAG.

## FINAL GATE
- [ ] **Risk Score Cutoff**: 0.6 assigned as the mandatory decision gate threshold.
- [ ] **Operator Notification**: Dashboard alert system linked to Stage 10 output.
