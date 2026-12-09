# Project KALKI: Full-Scale Architecture & Data Flow

## 1. ASCII Architecture (Distributed Multi-Region)

```text
[ REGION-01: EDGE (Forward Nodes) ]           [ REGION-02: CENTRAL (Fusion & Analytics) ]
+---------------------------------+           +------------------------------------------+
|  +--------+     +------------+  |           |  +-------------+      +--------------+   |
|  | Sensor | ->  | Edge Agent |  |  WAN/5G   |  | Kafka Fabric | <->  | Fusion Svcs  |   |
|  +--------+     +------------+  |  <----->  |  +-------------+      +--------------+   |
|                     |           |           |         |                    |           |
|               [Local Cache]     |           |  +-------------+      +--------------+   |
+---------------------------------+           |  | Redis Layer |      | ML Inference |   |
                                              |  +-------------+      +--------------+   |
                                              |         |                    |           |
[ REGION-03: COMMAND & INTEL ]                |  +-------------+      +--------------+   |
+---------------------------------+           |  | PostGIS DB  |      | Explain XAI  |   |
|  +---------+     +------------+ |           |  +-------------+      +--------------+   |
|  | Dashboard | <-> | Briefing | |           +------------------------------------------+
|  +---------+     |   Service  | |                      ^
|  +---------+     +------------+ |                      |
|  | OPA ABAC| <-> | STIX/Feder. | |          +-------------------------+
|  +---------+     +------------+ |          | [ PROMETHEUS / GRAFANA ] |
+---------------------------------+          +-------------------------+
```

## 2. Mermaid.js: 10-Stage Pipeline DAG

```mermaid
graph TD
    S1[Stage 1: Synthetic Data Gen] --> S2[Stage 2: Kafka Ingestion]
    S2 --> S3[Stage 3: Edge Dist/Cache]
    S3 --> S4[Stage 4: Multi-Model Fusion]
    S4 --> S5[Stage 5: Threat Scoring + SHAP]
    S5 --> S6[Stage 6: EMS/Cyber Chaos]
    S6 --> S7[Stage 7: Federation/Redaction]
    S7 --> S8[Stage 8: LLM Briefing/HITL]
    S8 --> S9[Stage 9: Metric Aggregation]
    S9 --> S10[Stage 10: Unified Health Gate]

    subgraph "Phase: Ingest & Edge"
    S1
    S2
    S3
    end

    subgraph "Phase: Advanced AI"
    S4
    S5
    end

    subgraph "Phase: Governance & Resilience"
    S6
    S7
    S8
    end

    subgraph "Phase: Decision"
    S9
    S10
    end
```

## 3. Global Interaction Map
- **Kafka**: Backplane for all inter-service communication.
- **Neo4j**: Persistent Tactical Knowledge Graph (not in pipeline logic directly, but updated in Phase 5).
- **Redis**: Low-latency cache for active track hypotheses (MHT).
- **OPA**: Sidecar policy engine for Stage 7 egress checks.
